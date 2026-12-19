# Rate limiting for MCP

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Control MCP tool call rates to prevent overload and ensure fair access to expensive tools.

Control MCP tool call rates to prevent overload and ensure fair access to expensive tools.

## About

Rate limiting for MCP traffic helps you protect tool servers from abuse and control costs for expensive operations. Every MCP operation — whether it’s `tools/list`, `tools/call`, `resources/read`, or any other JSON-RPC method — is a single HTTP POST to the MCP endpoint. From the gateway’s perspective, there is no distinction between listing tools and actually running one.

### How tool calls map to HTTP requests

Before adding limits, it helps to understand what agentgateway is counting. A typical MCP client session looks like the posts in the following table.

| Client action                   | HTTP requests to `/mcp` |
| ------------------------------- | ----------------------- |
| Connect to server               | `initialize` → 1 POST   |
| List available tools            | `tools/list` → 1 POST   |
| Call a tool once                | `tools/call` → 1 POST   |
| **Total per tool call session** | **\~3–5 POSTs**         |

This means a `requests: 5` per-second limit doesn’t allow 5 tool calls per second. Instead, the limit allows roughly 1 tool call session per second (5 requests ÷ \~5 per session). Size your limits accordingly: think in sessions, not raw HTTP requests.

Each `npx @modelcontextprotocol/inspector --cli` invocation runs a full MCP session. MCP Inspector 2.16.0 sends five POST requests (`initialize`, `notifications/initialized`, `logging/setLevel`, `tools/list`, and `tools/call`), a GET request that opens the notification stream, and a DELETE request that ends the session. That’s **7 HTTP requests per tool call sequence**. With 15 total capacity (5 base + 10 burst), you get `15 ÷ 7 = 2 complete sequences` before the bucket empties.

This is the key insight for sizing MCP rate limits: **count sessions, not raw requests**. Because the MCP Inspector makes 7 HTTP requests per tool call, a limit of `requests: 5` per second with a burst of 10 effectively allows only 2 tool call sequences in the initial burst, not 15.

If you need to differentiate between tool calls and other MCP operations (such as to allow unlimited `tools/list` requests but cap `tools/call` requests), use [global rate limiting with CEL descriptors](rate-limiting-for-mcp.md#global-per-tool) to inspect the JSON-RPC method body.

Rate limit policies that target an HTTPRoute with an MCP backend can also read the parsed MCP request through the `mcp` CEL variable, so a descriptor can check `mcp.methodName` instead of parsing `request.body`, such as `mcp.methodName == "tools/call" ? "tools/call" : "other"`.

### Rate-limited responses

On MCP routes, most rate-limited requests get an HTTP `200` response with a JSON-RPC message instead of a `429`. MCP clients can then pass the error to the agent. The form of the response depends on the request type. Local and global rate limits use the same forms.

| Request                                                                         | Response                                                                                                                                      |
| ------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `tools/call`                                                                    | HTTP `200` with a tool result that has `isError: true`. The text is similar to `rate limit exceeded (retry after 20s; limit 2, remaining 0)`. |
| Other requests with a JSON-RPC `id`, such as `initialize` and `tools/list`      | HTTP `200` with a JSON-RPC error with code `-32003`. The `data` field has the `limit`, `remaining`, and `retryAfterSeconds` values.           |
| Notifications, such as `notifications/initialized`, which have no JSON-RPC `id` | HTTP `429`.                                                                                                                                   |

For more information, see [Tool-call error results](mcp-spec-compatibility.md#tool-call-error-results).

### Response headers

When rate limiting is enabled, the following headers are added to responses. These headers help clients understand their current rate limit status and adapt their behavior accordingly.

**Note:** The `x-envoy-ratelimited` header is only present when using global rate limiting with an Envoy-compatible rate limit service. It is added by the rate limit service itself, not by agentgateway. As such, this header does not appear with local rate limiting.

| Header                  | Description                                                                                                                                                                                                                                                                       | Added by                                        | Example                                                   |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | --------------------------------------------------------- |
| `x-ratelimit-limit`     | The rate limit ceiling for the given request. For local rate limiting, this is the base limit plus burst. For global rate limiting with time windows, this might include window information.                                                                                      | Agentgateway                                    | `6` (local), `10, 10;w=60` (global with 60-second window) |
| `x-ratelimit-remaining` | The number of requests (or tokens for LLM rate limiting) remaining in the current time window.                                                                                                                                                                                    | Agentgateway                                    | `5`                                                       |
| `x-ratelimit-reset`     | The time in seconds until the rate limit window resets.                                                                                                                                                                                                                           | Agentgateway                                    | `30`                                                      |
| `x-envoy-ratelimited`   | Present when the request is rate limited. Only appears in 429 responses when using global rate limiting.                                                                                                                                                                          | External rate limit service                     | (header present)                                          |
| `Retry-After`           | On a rate-limit denial, the delay in seconds before retrying. Local limits use the bucket refill delay. For global limits, agentgateway uses the longest reset among denied quotas when reset information is available, and preserves a value supplied by the rate limit service. | Agentgateway or the external rate limit service | `30`                                                      |

### Gateway-level vs Route-level policies

You can apply rate limits at different levels to implement layered protection. Gateway-level policies act as a hard backstop across all traffic, while route-level policies provide finer-grained control.

When both a gateway-level policy and a route-level policy are defined, the route-level policy takes precedence for traffic matching that route.

**Gateway-level ceiling**

Add a gateway-level policy as a hard backstop across all traffic: HTTP, MCP, and LLM routes alike.

<details>

<summary><strong>Example gateway-level policy</strong></summary>

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: gateway-ceiling
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: Gateway
    name: agentgateway-proxy
  traffic:
    rateLimit:
      local:
      - requests: 10000
        unit: Minutes
        burst: 5
EOF
```

</details>

**Route-level, MCP-specific limits**

With both policies in place, the MCP route uses its own tighter limit (5 req/s), while the gateway ceiling applies to all other routes.

### Use cases

Review the following table for example use cases and configuration guidance.

| What you want                                           | How to configure it                                                                                                                                |
| ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cap tool call sessions per second                       | AgentgatewayPolicy on `HTTPRoute`, `local[].requests`. Remember \~5 HTTP requests per session.                                                     |
| Allow burst for session initialization                  | Add `burst` because each session needs several requests before the first tool call runs.                                                           |
| Hard ceiling across all gateway traffic                 | AgentgatewayPolicy on `Gateway`, `local[].requests`.                                                                                               |
| Per-tool rate limits (e.g. tighter for expensive tools) | Global rate limit + CEL descriptors extracting `body.method` and `body.params.name`.                                                               |
| Combine auth + rate limiting                            | Apply both `traffic.jwtAuthentication` (with the `mcp` field set) and `traffic.rateLimit` in the same AgentgatewayPolicy or use separate policies. |
| Give each caller its own limit                          | Add `local[].key`, such as `jwt.sub`. See [Claim-level rate limits](rate-limiting-for-mcp.md#claim-level).                                         |

Also, check out the rate limiting guides for other use cases:

* [LLM rate limiting by token expenses](../llm-consumption/rate-limiting-for-llms.md).
* [HTTP rate limiting](/broken/pages/e0cc4530661bd4627e23bc343484d53bea3748f3).

## Before you begin

1. [Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).
2. Deploy and route to an MCP server through agentgateway. For setup instructions, see [Route to a static MCP server](static-mcp.md).

## Local rate limiting

Local rate limiting runs in-process on each agentgateway proxy replica. The following steps show how to apply a per-route rate limit and verify its behavior with rapid tool call sessions.

1.  Apply a rate limit directly to the MCP HTTPRoute. The following example allows 5 tool calls per second with a burst of up to 15 (5 base + 10 burst) before the request is rate limited and a 429 HTTP response is returned. The burst headroom is important for MCP clients: during session initialization, an agent typically fires `initialize` → `tools/list` → several `tools/call` requests back-to-back. Without burst capacity, the MCP server would hit the limit before doing any real work.

    For an MCP request that has a JSON-RPC `id`, the 429 is converted to an HTTP 200 response, as described in [Rate-limited responses](rate-limiting-for-mcp.md#rate-limited-responses).

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: mcp-rate-limit
      namespace: default
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: mcp
      traffic:
        rateLimit:
          local:
          - requests: 5
            unit: Seconds
            burst: 10
    EOF
    ```
2.  Verify that the policy is attached.

    ```sh
    kubectl get AgentgatewayPolicy mcp-rate-limit -n default \
      -o jsonpath='{.status.ancestors[0].conditions}' | jq .
    ```

    Both `Accepted` and `Attached` must be `True`:

    ```json
    [
      { "type": "Accepted", "status": "True", "message": "Policy accepted" },
      { "type": "Attached", "status": "True", "message": "Attached to all targets" }
    ]
    ```
3.  Use an MCP client to call tools in a tight loop.

    The following example uses the MCP Inspector CLI. If prompted, install the MCP Inspector package. The MCP Inspector requires Node.js 22.23.4 or a later 22.x release, 24.22.1 or a later 24.x release, or 26.12.1 or later. To check your version, run `node -v`.

    Example output:

    ```
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    {"error":{"code":"error","message":"rate limit exceeded"}}
    {"error":{"code":"error","message":"rate limit exceeded"}}
    ...
    ```

    The first 2 complete tool call sequences succeed before the rate limit is reached. After that, subsequent requests are rate limited, and each failed command exits with a non-zero code.

    Each MCP Inspector run opens a new session and sends several requests. The error that you see depends on which request runs out the bucket:

    * `initialize` or `tools/list`: The Inspector prints the `rate limit exceeded` error from the example output.
    * `notifications/initialized`: The Inspector reports `Error POSTing to endpoint: rate limit exceeded`.
    * `tools/call`: The Inspector prints a tool result with `isError: true`, similar to the following example. The text includes the retry time and the bucket size, which is the base rate plus the burst. Then, the Inspector prints an error with the `tool_is_error` code and exits with code `5`.

    ```
    {
      "content": [
        {
          "type": "text",
          "text": "rate limit exceeded (retry after 0s; limit 15, remaining 0)"
        }
      ],
      "isError": true
    }
    {"error":{"code":"tool_is_error","message":"Tool 'echo' returned isError:true."}}
    ```

## Claim-level rate limits

The limit in the previous section is shared by every client of the MCP server, so one agent that loops can lock out the rest. To limit each caller separately, set the `key` field to a CEL expression that reads a claim, such as `jwt.sub` for a limit per user or `jwt.team` for a limit per team. Each distinct value gets its own token bucket with the limits of that rule.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: mcp-claim-level-rate-limit
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: mcp
  traffic:
    rateLimit:
      local:
      - requests: 5
        unit: Seconds
        burst: 10
        key: jwt.sub
EOF
```

Size a keyed limit the same way as a shared one: the bucket counts HTTP requests, not tool calls, so each client still spends roughly 3 to 5 requests per tool call session. Reading `jwt` claims requires [MCP authentication](mcp-auth/) on the same traffic. Clients whose key cannot be evaluated, such as unauthenticated callers, share one bucket. Each rule keeps up to 65,536 buckets and drops the least used ones, which for that key is the same as never having been seen. Buckets are held in memory by a single proxy replica, so each replica enforces the limit separately. For more information about keyed limits, see [Claim-level budget limits](/broken/pages/e0cc4530661bd4627e23bc343484d53bea3748f3#claim-level).

## Per-tool rate limits with CEL descriptors

Local rate limiting treats every POST to `/mcp` identically. But some tools are more expensive than others, and so they deserve tighter limits. Global rate limiting with CEL descriptors lets you look inside the MCP request body and apply different ceilings per tool name.

{% hint style="info" %}
Global rate limiting requires an external <a href="https://github.com/envoyproxy/ratelimit" target="_blank">Envoy Rate Limit service</a> backed by Redis. For a complete guide on global rate limiting architecture and setup, see the [Global rate limiting guide](/broken/pages/852edc15157fab4f75cba702b006df3ff204b196).
{% endhint %}

The following steps show how to set up global rate limiting infrastructure and configure per-tool rate limits using CEL expressions.

1.  Deploy the rate limit service. The following example shows an MCP-specific configuration that applies different limits to different tools. The tool calls are identified by descriptors that are divided into two categories: expensive ones that are 3 calls per minute (`trigger-long-running-operation` and `sampleLLMCall`) and all other tool calls that are 10 calls per minute.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: ratelimit-config
      namespace: default
    data:
      config.yaml: |
        domain: mcp-tools
        descriptors:
          - key: mcp_method
            value: tools/call
            descriptors:
              # Expensive tools: 3 calls/min
              - key: tool_name
                value: trigger-long-running-operation
                rate_limit:
                  unit: minute
                  requests_per_unit: 3
              - key: tool_name
                value: sampleLLMCall
                rate_limit:
                  unit: minute
                  requests_per_unit: 3
              # All other tool calls: 10/min
              - key: tool_name
                rate_limit:
                  unit: minute
                  requests_per_unit: 10
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: redis
      namespace: default
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: redis
      template:
        metadata:
          labels:
            app: redis
        spec:
          containers:
            - name: redis
              image: redis:8-alpine
              ports:
                - containerPort: 6379
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: redis
      namespace: default
    spec:
      selector:
        app: redis
      ports:
        - port: 6379
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: ratelimit
      namespace: default
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: ratelimit
      template:
        metadata:
          labels:
            app: ratelimit
        spec:
          containers:
            - name: ratelimit
              image: envoyproxy/ratelimit:master
              command: ["/bin/ratelimit"]
              env:
                - name: REDIS_SOCKET_TYPE
                  value: tcp
                - name: REDIS_URL
                  value: redis:6379
                - name: RUNTIME_ROOT
                  value: /data
                - name: RUNTIME_SUBDIRECTORY
                  value: ratelimit
                - name: RUNTIME_WATCH_ROOT
                  value: "false"
                - name: USE_STATSD
                  value: "false"
              ports:
                - containerPort: 8081   # gRPC
              volumeMounts:
                - name: config
                  mountPath: /data/ratelimit/config/config.yaml
                  subPath: config.yaml
          volumes:
            - name: config
              configMap:
                name: ratelimit-config
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: ratelimit
      namespace: default
    spec:
      selector:
        app: ratelimit
      ports:
        - name: grpc
          port: 8081
          targetPort: 8081
    EOF
    ```
2.  Apply the global rate limiting policy with CEL descriptors. The following example configuration includes two CEL expressions that inspect the JSON-RPC body on every request.

    * **Identify `tools/call` traffic**. The `mcp_method` expression returns `"tools/call"` only when the JSON-RPC `method` field matches exactly. For every other MCP operation, such as `initialize`, `tools/list`, `notifications/initialized`, it returns `"other"`, which has no configured limit in the `ratelimit-config` ConfigMap. Because of that, these types of requests are never throttled.
    * **Extract the tool name so each tool gets its own counter bucket**. The `tool_name` expression checks the `params.name` field to find the tool that is invoked. Combined with `mcp_method`, the rate limit service receives a two-key descriptor like `mcp_method=tools/call, tool_name=trigger-long-running-operation` and looks up the matching rule.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: mcp-tool-ratelimit
      namespace: default
    spec:
      targetRefs:
        - group: gateway.networking.k8s.io
          kind: HTTPRoute
          name: mcp
      traffic:
        rateLimit:
          global:
            backendRef:
              kind: Service
              name: ratelimit
              port: 8081
            domain: mcp-tools
            descriptors:
              - entries:
                  # Identify tool calls vs other MCP operations (initialize, tools/list, …)
                  - name: mcp_method
                    expression: |
                      json(request.body).with(body,
                        body.method == "tools/call" ? "tools/call" : "other"
                      )
                  # Extract the tool name so each tool gets its own counter bucket
                  - name: tool_name
                    expression: |
                      json(request.body).with(body,
                        body.method == "tools/call" ? string(body.params.name) : "none"
                      )
    EOF
    ```
3.  Verify that the policy is attached. Both `Accepted` and `Attached` must be `True`.

    ```sh
    kubectl get AgentgatewayPolicy mcp-tool-ratelimit -n default \
      -o jsonpath='{.status.ancestors[0].conditions}' | jq .
    ```
4.  Send multiple requests to different tools and verify that each tool has its own independent rate limit.

    Each tool maintains an independent counter in Redis. Exhausting the budget for `trigger-long-running-operation` tool call (3 requests per minute) has no effect on the `echo` tool call (10 requests per minute) because they have separate rate limit counters.

    Example output:

    ```
    # trigger-long-running-operation calls (3/min limit)
    {
      "content": [
        {
          "type": "text",
          "text": "Long running operation completed. Duration: 1 seconds, Steps: 1."
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Long running operation completed. Duration: 1 seconds, Steps: 1."
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Long running operation completed. Duration: 1 seconds, Steps: 1."
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "rate limit exceeded (retry after <seconds>s; limit 3, remaining 0)"
        }
      ],
      "isError": true
    }
    {"error":{"code":"tool_is_error","message":"Tool 'trigger-long-running-operation' returned isError:true."}}
    ...

    # echo calls (10/min limit) - all succeed
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    {
      "content": [
        {
          "type": "text",
          "text": "Echo: Hello World!"
        }
      ]
    }
    ```

    The rate-limited `trigger-long-running-operation` calls return a tool result instead of failing the client, similar to the following. The text includes the limit and the remaining count from the rate limit service.

    ```json
    {
      "isError": true,
      "content": [
        {
          "type": "text",
          "text": "rate limit exceeded (retry after <seconds>s; limit 3, remaining 0)"
        }
      ]
    }
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy mcp-rate-limit -n default
```

[Tool access](tool-access.md)[Stateful MCP](stateful-mcp.md)
