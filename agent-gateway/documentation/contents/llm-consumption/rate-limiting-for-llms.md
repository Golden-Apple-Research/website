# Rate limiting for LLMs

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Control LLM costs with token-based rate limiting and request-based limits.

Control LLM costs with token-based rate limiting and request-based limits.

## About

Rate limiting for LLM traffic helps you control costs and prevent runaway token consumption. Agentgateway supports both traditional request-based limits and LLM-specific token-based budgets. Token limits let you cap spending on expensive prompts and prevent unexpected bills from prompt injection or misconfigured applications.

Agentgateway offers two modes of rate limiting:

* **Local rate limiting**: Runs in-process on each agentgateway proxy replica. Each replica maintains its own independent rate limit counters. This is simpler to configure and requires no external services, but limits are per-replica rather than shared across the entire gateway fleet.
* **Global rate limiting**: Uses an external rate limit service to coordinate limits across multiple proxy replicas. All replicas share the same counters, ensuring consistent enforcement regardless of which replica receives the request. This requires deploying and configuring an external rate limit service.

Both local and global rate limiting support both request-based and token-based limits.

### How token counting works

Agentgateway reads the `usage` field from every LLM response to accumulate token counts against the configured budget. Before applying limits, keep in mind the following:

**Streaming responses:** Token counts are only known after the full stream completes. For streamed Chat Completions requests, agentgateway sets `stream_options.include_usage: true` so that the LLM ends the stream with a usage chunk. Agentgateway sets this value even if the client sets it to `false`. The client receives the usage chunk too. The gateway cannot interrupt a response mid-stream. Token-based limits apply to _future_ requests — the request that pushes you over the budget completes successfully, and the _next_ request gets a 429.

**Counting happens after the fact:** This means token budgets are approximate. With a 1000-token-per-minute limit and a single request that returns 1200 tokens, that request succeeds, you’re 200 tokens over budget, and subsequent requests are blocked until the window resets.

**Cached tokens count against the budget:** A request debits the input count _including_ the tokens that the provider read from or wrote to its prompt cache, plus the output count. Providers disagree about whether their own input count includes cached tokens, so agentgateway normalizes the number first. For providers that exclude cached tokens, such as Anthropic and Amazon Bedrock, a cache-heavy request therefore debits more than the provider’s reported input count. For more information, see [Token usage fields](metrics-and-logs.md#token-usage-fields).

Token budgets degrade gracefully: requests that exceed the budget fail fast with a 429 and are not forwarded to the backend. After the window resets, the token budget is restored and requests succeed again. No manual intervention is required.

This behavior is intentional and matches how real LLM providers implement soft quotas.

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

### Common use cases

Review the following table for example use cases and configuration guidance.

| What you want                          | How to configure it                                                                                                         |
| -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Cap token spend on an LLM route        | AgentgatewayPolicy targeting `HTTPRoute`, `local[].tokens`.                                                                 |
| Limit requests independently of tokens | Add a second `local[]` entry with `requests`.                                                                               |
| Streaming-safe token limits            | No special config — token limits are always applied post-stream.                                                            |
| Hard token ceiling across the gateway  | AgentgatewayPolicy targeting `Gateway`, `local[].tokens`.                                                                   |
| Per-minute vs per-hour budget          | Change `unit` — use `Minutes` for tighter windows, `Hours` for daily-style quotas.                                          |
| Give each user or team its own budget  | Add `local[].key`, such as `jwt.sub` or `jwt.team`. See [Claim-level budget limits](rate-limiting-for-llms.md#claim-level). |
| Separate budget per model              | Add `local[].key` with `llm.requestModel` on a `tokens` limit.                                                              |

Also, check out the rate limiting guides for other use cases:

* [Request-based rate limiting on HTTP routes](/broken/pages/e0cc4530661bd4627e23bc343484d53bea3748f3).
* [MCP tool call limiting](../mcp-connectivity/rate-limiting-for-mcp.md).

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

## Local token rate limiting

Local token rate limiting runs in-process on each agentgateway proxy replica. The following steps show how to apply a per-route token budget and test it with streaming and non-streaming requests.

1.  Apply a token budget to your LLM HTTPRoute. The following example limits total token consumption to 100 tokens per minute across all requests hitting this route.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: llm-token-budget
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: httpbun-llm
      traffic:
        rateLimit:
          local:
          - tokens: 100
            unit: Minutes
    EOF
    ```

    Review the following table to understand this configuration.

    | Field    | Required            | Description                          |
    | -------- | ------------------- | ------------------------------------ |
    | `tokens` | Yes (or `requests`) | Number of tokens allowed per `unit`. |
    | `unit`   | Yes                 | `Seconds`, `Minutes`, or `Hours`.    |
2.  Verify the policy attached.

    ```sh
    kubectl get AgentgatewayPolicy llm-token-budget -n agentgateway-system \
      -o jsonpath='{.status.ancestors[0].conditions}' | jq .
    ```

    Example output:

    ```json
    [
      { "type": "Accepted", "status": "True", "message": "Policy accepted" },
      { "type": "Attached", "status": "True", "message": "Attached to all targets" }
    ]
    ```
3.  Send repeated requests and watch the budget drain.

    Example output:

    ```
    Request 1:  HTTP 200 — tokens: 39
    Request 2:  HTTP 200 — tokens: 39
    Request 3:  HTTP 200 — tokens: 39
    Request 4:  HTTP 429 — tokens: blocked
    ...
    ```

    After the token budget is exhausted, subsequent requests return a 429 HTTP response until the minute window resets.
4.  Test with streaming to verify that token limits work the same way with streaming responses.

    Notice the SSE chunks arrive in full:

    ```
    data: {"id":"chatcmpl-...","object":"chat.completion.chunk","choices":[{"delta":{"content":"1"},...}]}
    data: {"id":"chatcmpl-...","object":"chat.completion.chunk","choices":[{"delta":{"content":", 2"},...}]}
    ...
    data: {"id":"chatcmpl-...","object":"chat.completion.chunk","choices":[],"usage":{"prompt_tokens":...,"completion_tokens":...,"total_tokens":...}}
    data: [DONE]
    ```

    After the stream ends, agentgateway reads the token count from the `usage` field of the final chunk and updates the budget. The request does not set `stream_options`, but the stream still ends with this usage chunk.

    Repeat the request a couple times. The request is rejected if the budget is exhausted.

    ```
    rate limit exceeded
    ```

## Other configurations

The following examples show additional configuration patterns for LLM rate limiting.

### Combine request and token limits

You can apply both request-based and token-based limits to the same route. Both limits are evaluated independently. A request must pass both checks to succeed.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: llm-combined-limit
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: openai
  traffic:
    rateLimit:
      local:
      - requests: 10
        unit: Minutes
        burst: 5
      - tokens: 1000
        unit: Minutes
EOF
```

This configuration enforces:

* Maximum 10 requests per minute (with up to 5 burst)
* Maximum 1000 tokens per minute

Both limits apply to the same traffic. If either limit is exceeded, the request is rejected with a 429 response.

## Gateway-level budget limits

Apply a token budget across all LLM routes by targeting the Gateway resource.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: gateway-token-limit
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: Gateway
    name: agentgateway-proxy
  traffic:
    rateLimit:
      local:
      - tokens: 10000
        unit: Hours
EOF
```

This policy acts as a hard ceiling on total token consumption across the entire gateway, regardless of which route is hit.

## Claim-level budget limits

Create claim-level budget limits with JWT authentication and CEL expressions.

A token budget without a `key` field is shared by every request on the target, so a single caller can spend the budget for everyone. Set `key` to a CEL expression to give each distinct value its own token bucket with the limits of that rule. The CEL expression checks against claims in a JWT. This way, per-user, per-team, and per-model budgets do not require an external rate limit service.

Before you begin, create a [JWT authentication policy](/broken/pages/bdb5453b2949f00e0cb146aa9c407f708b4b4c6e) that targets the same backend that you want to rate limit, such as an OpenAI HTTPRoute in the following example. To key on a virtual key instead, use `apiKey.user_id`, as described in the [virtual keys guide](cost-controls/virtual-keys.md).

The following policy sets up these budgets:

* Each authenticated user 60 requests per minute.
* Each team 100,000 tokens per hour.
* Each user a separate allowance of 20,000 tokens per hour for each model that they call.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: llm-claim-level-budget
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: openai
  traffic:
    rateLimit:
      local:
      - requests: 60
        unit: Minutes
        key: jwt.sub
      - tokens: 100000
        unit: Hours
        key: jwt.team
      - tokens: 20000
        unit: Hours
        key: jwt.sub + "/" + llm.requestModel
EOF
```

Review the following behavior before you rely on claim-level budget limits.

* **What a key can read**: Both `requests` and `tokens` keys can read `llm.requestModel` and `llmRequest` (the parsed request body). To count requests per model, set a `requests` limit’s key to `llm.requestModel`.
* **How usage is settled**: A `tokens` limit charges an estimate when the request is admitted. After the response, the limit settles the real input and output counts against the same per-key bucket, exactly as it does for a single shared bucket.
* **Requests without a value**: Requests whose key is empty, or whose expression cannot be evaluated, such as an unauthenticated request, all share one bucket. An empty key does not exempt a request from the limit. To apply a budget to only some requests, use [conditional policies](../about/policies/conditional-policies.md).
* **How many buckets are kept, and where they live**: Each rule keeps up to 65,536 buckets and drops the least used ones, which for that key is the same as never having been seen. Buckets are held in memory by a single proxy replica, so each replica enforces the limit separately. For a budget that is shared across replicas, use [global rate limiting](rate-limiting-for-llms.md#global).

## Global rate limiting for LLMs

Local rate limiting runs independently on each proxy replica. For shared token budgets across multiple agentgateway replicas, use global rate limiting with an external rate limit service.

For detailed instructions on setting up global rate limiting with descriptors and an external rate limit service, see the [Global rate limiting guide](/broken/pages/852edc15157fab4f75cba702b006df3ff204b196).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy llm-token-budget -n agentgateway-system
```

[Request transformations](request-transformations.md)[CEL-based RBAC](cel-based-rbac.md)
