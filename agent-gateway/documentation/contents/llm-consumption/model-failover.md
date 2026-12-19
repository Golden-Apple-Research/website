# Model failover

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Priority-based failover across LLM providers (automatic fallback when models fail or are rate-limited).

Prioritize the failover of requests across different models from an LLM provider. Include outlier detection of unhealthy LLM backends to automatically fail over when getting throttled by an unperformant model.

{% hint style="info" %}
**Model-centric alternative**: You can also configure failover with the `AgentgatewayModel` API, by using a virtual model with `virtualModel.failover` instead of an AgentgatewayBackend with priority groups. For more information, see [Virtual models](models/virtual-models.md).
{% endhint %}

## About failover

Use failover (automatic fallback) to keep services running by switching to a backup when the main system fails or becomes unavailable.

For agentgateway, you can set up failover across models and LLM providers. When a provider becomes unhealthy (such as returning errors or getting rate-limited), the system automatically switches to a backup provider. This configuration keeps the service running without interruptions.

Failover in agentgateway has two parts:

* **Priority groups** in the AgentgatewayBackend define the failover order. Each group is a tier. Models within the same group are load balanced equally. When all models in a group are evicted, requests fail over to the next group.
* **A health policy** in an AgentgatewayPolicy defines what counts as an unhealthy response (such as 5xx errors or 429 rate limits) and how to evict unhealthy backends. Without a health policy, an AgentgatewayBackend with more than one priority group uses default eviction, as described after this list.

When no health policy targets an AgentgatewayBackend that has more than one priority group, default eviction applies. A single 5xx response or connection failure evicts the backend for 3 seconds, and each repeated eviction lasts longer. To classify more responses as unhealthy, such as 429, or to tune eviction, add a health policy. A health policy replaces the default eviction instead of adding to it. If the health policy has no `eviction` block, a backend is evicted only when a retry policy’s `backoff`, or a `Retry-After` header on a response that the policy classifies as unhealthy, supplies an eviction duration. To keep the default eviction settings in your health policy, set `eviction: {}`.

This approach increases the resiliency of your network environment by ensuring that apps that call LLMs can keep working without problems, even if one model has issues.

To watch eviction and failover happen against a mock LLM rather than wait for a real provider outage, see [See failover happen](model-failover.md#see-failover).

### Example flow

Failover works through backend eviction, as described in the following diagram.

```
    flowchart LR
  A[Response arrives from provider] --> B{Unhealthy backends?}
  B -->|"Yes (e.g. 5xx, 429)"| C[Evict backend from priority group]
  B -->|No| H[Complete request]
  C --> D{All backends in group evicted?}
  D -->|Yes| F[Fail over to next priority group]
  D -->|No| G[Route to remaining backends in group]
  C --> J["Restore backend after eviction duration"]
  
```

1. A response arrives from a provider.
2. The `unhealthyCondition` CEL expression is evaluated. If `true`, the response is marked unhealthy.
3. If eviction thresholds are met (such as `consecutiveFailures`), the backend is evicted from its priority group for the configured `duration`.
4. When all backends in a priority group are evicted, the load balancer automatically routes to the next available group.
5. Evicted backends are restored after their eviction duration expires. The eviction duration uses multiplicative backoff on repeated evictions.

**Rate-limit handling:** When a 429 response includes a `Retry-After` header, agentgateway uses that duration as the eviction time (overriding the configured `duration`). However, 429 responses only trigger eviction if your `unhealthyCondition` includes them (for example, `response.code >= 500 || response.code == 429`).

**Trigger behavior:** Both server errors (5xx) and connection-level failures, such as connection refused or DNS resolution failure, are classified as unhealthy and count toward eviction. This classification is true whether you use the built-in default or an explicit `unhealthyCondition` classification, as long as your CEL expression covers the response codes you care about.

### Failover vs. traffic splitting

Failover uses priority groups to automatically switch between backends when failures occur.

For weight-based traffic distribution (A/B testing, traffic splitting, or canary deployments), see [Traffic splitting](../traffic-management/traffic-splitting.md).

For locality-aware routing (zones and regions), see [Locality-aware routing](../traffic-management/locality-aware-routing.md).

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. Set up [API access to each LLM provider](provider-api-keys.md) that you want to use. The examples in this guide use OpenAI and Anthropic.

## Fail over to other models

You can configure failover across multiple models and providers by using priority groups. Each priority group represents a set of providers that share the same priority level. Failover priority is determined by the order in which the priority groups are listed in the AgentgatewayBackend. The priority group that is listed first is assigned the highest priority.

Models within the same priority group are [load balanced](load-balancing.md) using the Power of Two Choices (P2C) algorithm, which intelligently routes requests based on health, latency, and current load, not just simple round-robin. This pattern of P2C load balancing within a tier with failover across tiers provides superior performance compared to named strategies.

For weight-based traffic distribution within a priority group (such as 80/20 splits for A/B testing or canary rollouts), see [Traffic splitting](../traffic-management/traffic-splitting.md).

1. Create or update the AgentgatewayBackend for your LLM providers.
2.  Create an HTTPRoute resource that routes incoming traffic on the `/model` path to the AgentgatewayBackend that you created in the previous step. In this example, the URLRewrite filter rewrites the path from `/model` to the path of the API in the LLM provider that you want to use, such as `/v1/chat/completions` for OpenAI.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: model-failover
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /model
        backendRefs:
        - name: model-failover
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
    EOF
    ```
3.  Create an AgentgatewayPolicy with a health policy that targets the AgentgatewayBackend. The health policy defines which responses are considered unhealthy and how to evict backends. Without this policy, default eviction still fails over on 5xx responses and connection failures. The policy replaces the default eviction, so each of the following examples sets its own `eviction` settings. The first example also evicts on 429 rate-limit responses.

    The `unhealthyCondition` field is an optional <a href="https://github.com/cel-expr/cel-spec" target="_blank">CEL expression</a> that classifies each response. When you set it, `true` means the response counts as unhealthy toward eviction. The `eviction` settings control how many failures and how long an unhealthy backend stays out of its priority group.

    Review the following table to understand this configuration.

    | Setting                        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
    | ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `unhealthyCondition`           | Optional CEL expression that classifies each response as healthy or unhealthy. When you set this field, `true` means the response counts as unhealthy toward eviction (together with `eviction`). When you omit this field, 5xx responses and connection failures (such as connection refused or DNS resolution failure) are still classified as unhealthy by a built-in default, and count toward eviction in the same way as an explicit `unhealthyCondition` would. |
    | `eviction.duration`            | Base time to remove an unhealthy backend from its priority group. Increases with multiplicative backoff on repeated evictions. When a 429 response includes `Retry-After`, that value is used instead. You might try `10s`–`60s` depending on how quickly you want failover versus avoiding flapping on brief errors. Shorter durations fail over faster. If you omit this field, the default is `3s`.                                                                 |
    | `eviction.consecutiveFailures` | Number of consecutive unhealthy responses required before evicting. You might start with `3` so that a single transient error does not evict the backend. For tests, use `1` for immediate eviction.                                                                                                                                                                                                                                                                   |

    Two more eviction settings control when a backend leaves its priority group, and the health that it returns with. Both settings are optional.

    | Setting                    | Description                                                                                                                                                                                                                                                                                                                                                                                                           |
    | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `eviction.healthThreshold` | Exponentially weighted moving average (EWMA) health score, from `0` to `100`, below which the backend is evicted. Unlike `consecutiveFailures`, this score is a sliding-window average, so a single success delays eviction instead of resetting a counter. When you set both fields, either condition evicts the backend. When you omit both, a single unhealthy response evicts it.                                 |
    | `eviction.restoreHealth`   | Health score, from `0` to `100`, that the backend is given when its eviction expires. For gradual recovery, set a low value. To restore the backend at full health, set `100`. If you omit this field, the backend resumes with the health score that it had when it was evicted. The score weights load balancing within a priority group, so the score makes no difference when each group holds a single provider. |
4.  Send a request to confirm that the configuration works and that your highest-priority model answers.

    The `model` field names the model that served the request. With the OpenAI model priority example, the first priority group answers.

    ```
    "gpt-4.1-2025-04-14"
    ```

This request confirms your priority order. It does not exercise failover, because a healthy provider is never evicted. To watch failover happen, continue to [See failover happen](model-failover.md#see-failover).

## See failover happen

A real provider outage is hard to arrange on purpose, so the preceding steps cannot show failover as it happens. To see the sequence on demand, point the highest-priority group at an endpoint that always fails, and the fallback group at an endpoint that always succeeds. Eviction and failover then happen on the first request, with no live provider and no token spend.

This example uses [httpbun](/broken/pages/1719e7c8f1ff58b0b274fba5536960832c1c5df4), a mock LLM that accepts requests without an API key. Two httpbun endpoints matter here.

| httpbun endpoint        | Response                                           |
| ----------------------- | -------------------------------------------------- |
| `/status/500`           | HTTP 500, which stands in for a model that is down |
| `/llm/chat/completions` | A valid OpenAI chat completion, HTTP 200           |

One httpbun deployment serves both endpoints, so a single mock LLM acts as both the failing model and the healthy one.

1.  Deploy the httpbun mock LLM.

    ```bash
    kubectl apply -f- <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: httpbun
      namespace: default
      labels:
        app: httpbun
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: httpbun
      template:
        metadata:
          labels:
            app: httpbun
        spec:
          containers:
            - name: httpbun
              image: sharat87/httpbun
              env:
                - name: HTTPBUN_BIND
                  value: "0.0.0.0:3090"
              ports:
                - containerPort: 3090
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: httpbun
      namespace: default
      labels:
        app: httpbun
    spec:
      selector:
        app: httpbun
      ports:
        - protocol: TCP
          port: 3090
          targetPort: 3090
      type: ClusterIP
    EOF
    ```
2.  Create an AgentgatewayBackend with a failing primary group and a healthy fallback group. Each group names a different model, so the response tells you which group served the request.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: failover-demo
      namespace: agentgateway-system
    spec:
      ai:
        groups:
          - providers:
              - name: failing-primary
                openai:
                  model: gpt-4
                host: httpbun.default.svc.cluster.local
                port: 3090
                path: "/status/500"
          - providers:
              - name: healthy-fallback
                openai:
                  model: gpt-4o-mini
                host: httpbun.default.svc.cluster.local
                port: 3090
                path: "/llm/chat/completions"
    EOF
    ```
3.  Create an HTTPRoute that sends the `/failover-demo` path to the AgentgatewayBackend. Each provider sets its own upstream path, so this route needs no URLRewrite filter.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: failover-demo
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /failover-demo
        backendRefs:
        - name: failover-demo
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
    EOF
    ```
4.  Create an AgentgatewayPolicy with a health policy that evicts a backend on the first server error. To keep the sequence short, this example sets `consecutiveFailures` to `1` and a `duration` of `10s`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: failover-demo-health
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: agentgateway.dev
        kind: AgentgatewayBackend
        name: failover-demo
      backend:
        health:
          unhealthyCondition: "response.code >= 500"
          eviction:
            duration: 10s
            consecutiveFailures: 1
    EOF
    ```
5. Save the gateway address in an environment variable.
6.  Send five requests in sequence. The command prints the status code and the model that answered each request.

    ```bash
    for i in 1 2 3 4 5; do
      RESPONSE=$(curl -s -w '\n%{http_code}' "$INGRESS_GW_ADDRESS/failover-demo" \
        -H content-type:application/json \
        -d '{"messages": [{"role": "user", "content": "Say hello."}]}')
      echo "request $i: HTTP $(echo "$RESPONSE" | tail -n1), model $(echo "$RESPONSE" | sed '$d' | jq -r '.model // "none"')"
    done
    ```

    The first request fails, and every request after it succeeds on the fallback model.

    ```
    request 1: HTTP 500, model none
    request 2: HTTP 200, model gpt-4o-mini
    request 3: HTTP 200, model gpt-4o-mini
    request 4: HTTP 200, model gpt-4o-mini
    request 5: HTTP 200, model gpt-4o-mini
    ```

    Each part of the failover path appears in this output.

    * Request 1 reaches `failing-primary` in the highest-priority group and receives a 500 from httpbun. The `unhealthyCondition` expression classifies that response as unhealthy, and `consecutiveFailures: 1` evicts the backend immediately. The client still receives the 500, because the response is returned before the eviction takes effect.
    * `failing-primary` is the only provider in its group, so evicting that provider empties the group and requests fail over to the next group.
    * Requests 2 through 5 return `gpt-4o-mini`, which is the model that `healthy-fallback` is configured with. The model name confirms that the fallback group served these requests.
7.  Send requests for about a minute to watch the evicted backend rejoin its group and leave again.

    ```bash
    for i in $(seq 16); do
      curl -s -o /dev/null -w "%{http_code} " "$INGRESS_GW_ADDRESS/failover-demo" \
        -H content-type:application/json \
        -d '{"messages": [{"role": "user", "content": "Say hello."}]}'
      sleep 3
    done
    ```

    A 500 reappears each time an eviction expires, and the gap between the failures grows.

    ```
    200 200 200 200 500 200 200 200 200 200 200 500 200 200 200 200
    ```

    When an eviction expires, `failing-primary` rejoins its priority group. Because that group has the highest priority, the next request goes back to it, fails again, and evicts it again. Eviction duration uses multiplicative backoff, so each eviction lasts longer than the one before it. A model that stays broken therefore costs one failed request per eviction window, and the windows grow further apart. The run starts with successes because the eviction from the previous step is still in effect.

### Fail over without returning an error

In the preceding sequence the client receives the 500 from request 1. To fail over without passing that error back to the client, add a [retry policy](../resiliency/retries/) alongside the health policy.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: failover-demo-retry
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: failover-demo
  traffic:
    retry:
      attempts: 2
      backoff: 1s
      codes:
      - 500
EOF
```

Send the requests from the previous step again. This time the first request also succeeds.

```
request 1: HTTP 200, model gpt-4o-mini
request 2: HTTP 200, model gpt-4o-mini
request 3: HTTP 200, model gpt-4o-mini
```

Retries and eviction do different jobs here, and transparent failover needs both.

* Eviction removes the failing backend from its priority group, which is what sends the next attempt to a different group.
* The retry supplies that next attempt inside the same client request, so the client never sees the 500.

{% hint style="warning" %}
A retry fails over only when the failing backend is evicted first. Without a health policy, default eviction covers 5xx responses and connection failures, so a retry policy on its own fails over on those errors. To retry on other responses, such as 429, add a health policy that classifies them as unhealthy. If that health policy has no `eviction` block, set `backoff` on the retry policy. Otherwise, the backend is not evicted, every retry returns to the same highest-priority group, and the client still receives the error.
{% endhint %}

## Cleanup

You can remove the resources that you created in this guide.

Remove the failover configuration.

```shell
kubectl delete AgentgatewayBackend model-failover -n agentgateway-system
kubectl delete AgentgatewayPolicy model-failover-health -n agentgateway-system
kubectl delete httproute model-failover -n agentgateway-system
```

If you followed [See failover happen](model-failover.md#see-failover), remove the mock LLM resources too.

```shell
kubectl delete AgentgatewayPolicy failover-demo-health -n agentgateway-system --ignore-not-found
kubectl delete AgentgatewayPolicy failover-demo-retry -n agentgateway-system --ignore-not-found
kubectl delete httproute failover-demo -n agentgateway-system --ignore-not-found
kubectl delete AgentgatewayBackend failover-demo -n agentgateway-system --ignore-not-found
kubectl delete deployment httpbun -n default --ignore-not-found
kubectl delete service httpbun -n default --ignore-not-found
```

## Next

Explore other agentgateway features.

* Learn more about [load balancing strategies](load-balancing.md) and the P2C algorithm.
* Pass in [functions](function-calling.md) to an LLM to request as a step towards agentic AI.
* Set up [prompt guards](guardrails/about-guardrails.md) to block unwanted requests and mask sensitive data.
* [Enrich your prompts](prompt-enrichment.md) with system prompts to improve LLM outputs.

[Share connection settings](share-connection-settings.md)[Content-based routing](content-based-routing.md)
