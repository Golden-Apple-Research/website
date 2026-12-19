# Virtual keys

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Protect provider credentials with virtual keys, then add optional token budgets and usage tracking.

Keep provider API keys on the gateway and give each client a revocable virtual key. Add token budgets and usage tracking as needed.

## About

Clients use virtual keys to authenticate to agentgateway. The proxy replaces each virtual key with the provider key stored in a Kubernetes Secret before forwarding the request. Clients never receive the provider key, and the provider never receives the virtual key.

Each client has its own key, so you can revoke one client’s access without rotating the provider key or reconfiguring other clients. Provider-key rotation happens in the cluster.

### How virtual keys work

```
    sequenceDiagram
    participant C as Client<br/>(holds a virtual key)
    participant AGW as Agentgateway<br/>(holds the provider key)
    participant P as LLM provider
    C->>AGW: Request with the virtual key
    AGW->>AGW: Validate the key and check model access
    AGW->>AGW: Replace the virtual key with the provider key
    AGW->>P: Request with the provider key
    P-->>AGW: Response
    AGW-->>C: Response
  
```

### Security considerations

All clients depend on the provider key in the Secret. Protect it as you would any other production credential.

* **Restrict who can read the Secret.** Limit the Kubernetes RBAC permissions to read Secrets in the namespace of the AgentgatewayBackend.
* **Encrypt client traffic.** Virtual keys are bearer credentials. Serve clients over [HTTPS](../../gateway-setup/listeners/https.md), or keep the Gateway on a private network.
* **Keep agentgateway up to date** with security patches.
* **Multiple policies:** Keep authentication, model authorization, and rate limits in the same policy when they target the same Gateway. Separate policies can overwrite one another even when both report `ACCEPTED/ATTACHED`.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

The OpenAI provider guide stores the provider key in `openai-secret`. For other ways to provide it, see [Provider API keys](../provider-api-keys.md).

## Set up virtual keys

Create virtual keys for Alice and Bob, configure authentication, and verify their access. This setup does not require a rate limit server. Complete the following steps in order.

### Create API keys for users

Store a SHA-256 hash of each virtual key in a ConfigMap. The proxy hashes each incoming key and compares it to the stored hash. You do not need to store raw virtual keys in the cluster.

1.  Generate a hash for each virtual key. This example creates keys for Alice and Bob. Do not include a trailing newline.

    ```sh
    printf '%s' 'vk-alice-4f9c2a' | sha256sum | awk '{print "sha256:"$1}'   # alice
    printf '%s' 'vk-bob-8d1e7b' | sha256sum | awk '{print "sha256:"$1}'     # bob
    ```
2.  Create a ConfigMap with the hash and metadata of each key. The label lets the authentication policy in the next step select the ConfigMap.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: llm-api-keys
      namespace: agentgateway-system
      labels:
        agentgateway.dev/apikey: "true"
    data:
      alice: |
        {
          "keyHash": "sha256:84d589f2439e4d9ff4438aa840e63ffcbf231a87e7fef929f975d2bde03dc78c",
          "metadata": {
            "user_id": "alice"
          }
        }
      bob: |
        {
          "keyHash": "sha256:8373319fb10e2e023343d98ade630529f49c53f567cbc6626d09aaf650b2e58c",
          "metadata": {
            "user_id": "bob"
          }
        }
    EOF
    ```

Review the following table to understand this configuration.

| Setting            | Description                                                                                                    |
| ------------------ | -------------------------------------------------------------------------------------------------------------- |
| `metadata.labels`  | The label that the authentication policy uses to select the ConfigMap.                                         |
| `data.<name>`      | One JSON entry per user, with a `keyHash` and optional `metadata`.                                             |
| `keyHash`          | A SHA-256 hash in `sha256:<hex>` format. Clients send the raw key in the `Authorization: Bearer <key>` header. |
| `metadata.user_id` | The user identifier that budget and metrics policies read as `apiKey.user_id`.                                 |

{% hint style="success" %}
ConfigMaps with hashed keys are the recommended storage format. If you already store keys in Secrets, use [`agctl migrate`](/broken/pages/85a087de7ebcc2675758fbdaa93da85fb58cffaf) to convert them, or see [API key authentication](/broken/pages/9457e6dcafdc40896ac60a0394fa2d79cd180a1f) for Secret-based configuration.
{% endhint %}

### Configure API key authentication

Create an AgentgatewayPolicy that requires API key authentication for all requests to the gateway. Unlike Secrets, which you can reference directly by name, ConfigMaps can be selected only by label. Use `configMapSelector` to match every ConfigMap that carries the label you added in the previous step, whether that is a single ConfigMap or several.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: api-key-auth
  namespace: agentgateway-system
spec:
  targetRefs:
    - group: gateway.networking.k8s.io
      kind: Gateway
      name: agentgateway-proxy
  traffic:
    apiKeyAuthentication:
      mode: Strict
      configMapSelector:
        matchLabels:
          agentgateway.dev/apikey: "true"
EOF
```

Review the following table to understand this configuration.

| Setting                         | Description                                                                                                                                                                                              |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `targetRefs`                    | Apply the policy to the entire Gateway so all routes require API keys.                                                                                                                                   |
| `apiKeyAuthentication.mode`     | Set to `Strict` to require a valid API key for all requests.                                                                                                                                             |
| `configMapSelector.matchLabels` | Selects all ConfigMaps that carry the given labels, combining their keys. Every entry in a selected ConfigMap must use `keyHash`; a raw `key` value is rejected because ConfigMaps are not confidential. |

### Set up an LLM backend

Create an AgentgatewayBackend that connects to your LLM provider.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
metadata:
  name: openai
  namespace: agentgateway-system
spec:
  ai:
    provider:
      openai: {}
        # Optional: specify a default  model
        #model: gpt-5.4-nano
     # Optional: custom host and port, if needed
     # host: api.openai.com  
     # port: 443
  policies:
    auth:
      secretRef:
        name: openai-secret
    ai:
      routes:
        "/v1/responses": "Responses"
        "/v1/chat/completions": "Completions"
        "/v1/models": "Models"          # also silences Codex's model-metadata probe
        "*": "Passthrough"
EOF
```

For detailed instructions on creating backends and storing provider API keys, see the [API keys guide](../provider-api-keys.md).

### Create a route to the backend

Create an HTTPRoute that forwards all paths to the OpenAI AgentgatewayBackend. Clients can use the standard `/v1/chat/completions` path.

```yaml
kubectl apply -f- <<EOF
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: openai
  namespace: agentgateway-system
spec:
  parentRefs:
    - name: agentgateway-proxy
      namespace: agentgateway-system
  rules:
    - backendRefs:
        - name: openai
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
EOF
```

### Test the virtual keys

Verify that a valid key succeeds and an unknown key gets a `401` response. No token budget is configured yet.

1.  Send a request with Alice’s API key. Verify that the request succeeds.

    Example successful response:

    ```json
    {
      "id": "chatcmpl-abc123",
      "object": "chat.completion",
      "created": 1234567890,
      "model": "gpt-5.4-nano",
      "choices": [{
        "index": 0,
        "message": {
          "role": "assistant",
          "content": "Hello! How can I help you today?"
        },
        "finish_reason": "stop"
      }],
      "usage": {
        "prompt_tokens": 10,
        "completion_tokens": 9,
        "total_tokens": 19
      }
    }
    ```
2.  Send a request with an unknown key. Verify that the proxy returns `401`.

    ```sh
    curl -s -o /dev/null -w "%{http_code}\n" "$INGRESS_GW_ADDRESS/v1/chat/completions" \
      -H "Authorization: Bearer vk-unknown" \
      -H "Content-Type: application/json" \
      -d '{"model": "gpt-5.4-nano", "messages": [{"role": "user", "content": "Hello!"}]}'
    ```

    Expected response:

    ```
    401
    ```

Configure other clients with the Gateway base URL, such as `http://$INGRESS_GW_ADDRESS/v1`, and their virtual key. See [LLM clients](/broken/pages/dc7a88cc2f6af477f4c47f6a144ed2de2c5e694f) for client-specific settings.

## Manage client access

Choose a task to restrict model access, revoke a client key, or rotate provider credentials.

### Restrict model access

By default, a key can request any model the provider offers.

1.  Add an authorization rule to the existing `api-key-auth` policy. Include the model used by this guide.

    ```sh
    kubectl patch AgentgatewayPolicy api-key-auth -n agentgateway-system \
      --type=merge --patch-file=/dev/stdin <<'EOF'
    spec:
      traffic:
        authorization:
          action: Require
          policy:
            matchExpressions:
              - 'request.method != "POST" || json(request.body).model in ["gpt-5.4-nano", "gpt-4o-mini", "gpt-4o"]'
    EOF
    ```

    The rule allows `POST` requests only for listed models. Other methods, such as `GET` to list models, are allowed. To set access per user, combine the model expression with a metadata check such as `apiKey.user_id == "bob"`.
2.  Request an unlisted model, such as `o3`. Verify that the proxy returns `403`.

    ```sh
    curl -s -w "\n%{http_code}\n" "$INGRESS_GW_ADDRESS/v1/chat/completions" \
      -H "Authorization: Bearer vk-alice-4f9c2a" \
      -H "Content-Type: application/json" \
      -d '{"model": "o3", "messages": [{"role": "user", "content": "Hello!"}]}'
    ```

    Example output:

    ```
    authorization failed
    403
    ```

### Revoke a virtual key

Revoke one client’s access without restarting the proxy or changing other keys.

1.  Remove Bob’s entry from the ConfigMap.

    ```sh
    kubectl patch configmap llm-api-keys -n agentgateway-system \
      --type=json -p='[{"op": "remove", "path": "/data/bob"}]'
    ```
2.  Send a request with Bob’s key. Verify that the proxy returns `401`.

    ```sh
    curl -s -o /dev/null -w "%{http_code}\n" "$INGRESS_GW_ADDRESS/v1/chat/completions" \
      -H "Authorization: Bearer vk-bob-8d1e7b" \
      -H "Content-Type: application/json" \
      -d '{"model": "gpt-5.4-nano", "messages": [{"role": "user", "content": "Hello!"}]}'
    ```
3. To continue with the budget examples, restore Bob’s key by reapplying the ConfigMap from [Create API keys for users](virtual-keys.md#create-api-keys-for-users).

### Rotate a provider key

Replace the provider credential in the cluster. Clients keep their virtual keys.

1. Follow [Rotate a provider key](../provider-api-keys.md#rotate) to replace the credential and revoke the old provider key.
2. Send a request with an existing virtual key. Verify that it still succeeds.

## Configure token budgets

Token budgets are optional. Continue here to give Alice and Bob independent daily budgets, shared across proxy replicas. This example uses only 100 tokens per day so that you can test enforcement quickly.

Rate limiting runs before prompt guards, so requests rejected by those guards can still consume quota. Requests rejected during authentication do not consume a token budget.

### Configure per-key token budgets

Update the `api-key-auth` AgentgatewayPolicy from the previous step to also enforce a per-user token budget.

The policy sends a per-user token cost to the rate limit server. It extracts the `user_id` from each API key and reports the token usage of each response under that descriptor. The rate limit server holds the actual budget (100 tokens per day per user), which you deploy in the next step.

{% hint style="info" %}
This guide uses global rate limiting so that every proxy replica draws from the same budget. If you do not need the budget to be shared across replicas, you can skip the rate limit server and set `traffic.rateLimit.local[].key` to `apiKey.user_id` instead, which gives each virtual key its own in-memory budget. For more information, see [Claim-level budget limits](../rate-limiting-for-llms.md#claim-level).
{% endhint %}

```yaml
kubectl patch AgentgatewayPolicy api-key-auth -n agentgateway-system \
  --type=merge --patch-file=/dev/stdin <<'EOF'
spec:
  traffic:
    rateLimit:
      global:
        domain: agentgateway
        backendRef:
          kind: Service
          name: ratelimit
          namespace: ratelimit
          port: 8081
        descriptors:
          - entries:
              - name: user_id
                expression: 'apiKey.user_id'
            unit: Tokens
EOF
```

The merge patch adds the rate limit and keeps the authentication, model restrictions, and metrics settings that the policy already has.

Review the following table to understand this configuration.

| Setting                              | Description                                                                                                                                                                                                   |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `rateLimit.global`                   | Use global rate limiting to enforce limits across all agentgateway instances.                                                                                                                                 |
| `domain`                             | The rate limit domain. Must match the `domain` in the rate limit server configuration (`agentgateway`).                                                                                                       |
| `backendRef`                         | References the rate limit server Service. Must include `kind`, `name`, `namespace`, and `port`. This example points at the `ratelimit` Service in the `ratelimit` namespace that you deploy in the next step. |
| `descriptors[].entries[].name`       | The name of the descriptor entry. Must match a `key` in the rate limit server config. Set to `user_id` to rate limit per user.                                                                                |
| `descriptors[].entries[].expression` | CEL expression to extract the user ID from the API key’s metadata.                                                                                                                                            |
| `descriptors[].unit`                 | Set to `Tokens` so the gateway reports each response’s token count as the cost. The rate limit server subtracts that cost from the user’s budget.                                                             |

### Deploy the rate limit server

Global rate limiting requires an external rate limit server that stores the budgets and maintains the counters. Deploy Redis and the rate limit service as described in [Deploy the rate limit service](/broken/pages/852edc15157fab4f75cba702b006df3ff204b196#deploy-service) in the global rate limiting guide. That example deploys a `ratelimit` Service in the `ratelimit` namespace (the target of the `backendRef` in the previous step) and configures it with the `user_id` token-budget descriptor that this guide relies on:

```yaml
# Excerpt from the rate limit server ConfigMap
domain: agentgateway
descriptors:
  - key: user_id
    rate_limit:
      unit: day
      requests_per_unit: 100   # 100 tokens per day per user
```

The `key` (`user_id`) matches the descriptor `name` in your token budget policy, and the `domain` (`agentgateway`) matches the policy’s `domain`. The `requests_per_unit` value is the per-user token budget, because the policy reports token usage with `unit: Tokens`. To change the budget, edit `requests_per_unit` in the server config; to change the window, edit `unit` (`second`, `minute`, `hour`, or `day`).

### Verify budget enforcement

1.  Send requests with Alice’s API key until her 100-token daily budget is exhausted. Because the LLM provider returns roughly 20-30 tokens per response, a handful of requests pushes Alice over the budget. The request that crosses the budget still completes; subsequent requests are rejected with a 429 status code.

    ```sh
    for i in $(seq 1 10); do
      STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
        "$INGRESS_GW_ADDRESS/v1/chat/completions" \
        -H "Authorization: Bearer vk-alice-4f9c2a" \
        -H "Content-Type: application/json" \
        -d '{"model": "gpt-5.4-nano", "messages": [{"role": "user", "content": "Hello!"}]}')
      echo "Request $i: HTTP $STATUS"
    done
    ```

    Example 429 response:

    ```
    HTTP/1.1 429 Too Many Requests
    x-ratelimit-limit: 100
    x-ratelimit-remaining: 0
    x-ratelimit-reset: 43200

    rate limit exceeded
    ```
2.  Verify that Bob can still send requests with his own budget, independent of Alice’s usage.

    Bob’s requests succeed because he has his own independent budget.

## Monitor per-key spending

Usage tracking is optional and does not require a token budget. Add per-user labels to Prometheus metrics to attribute token usage and estimate spending.

By default, the agentgateway token usage metric (`agentgateway_gen_ai_client_token_usage`) is broken down by dimensions such as the model and token type, but _not_ by user. To attribute usage to each virtual key, add a `user_id` label to the metrics with a metrics policy, then query Prometheus.

{% hint style="info" %}
The token usage metric only appears after a request _succeeds_ and the LLM returns a usage count. Requests that are rejected (for example, a `401` from an invalid key or a `429` from the rate limit) never reach the LLM, so they do not produce token usage metrics.
{% endhint %}

### Before you begin

Set up a Prometheus instance to scrape agentgateway metrics, such as by completing the [OpenTelemetry stack guide](/broken/pages/4bfa603e198bb67c587591b81598e7ee96dcd499). The following steps assume the `kube-prometheus-stack` release exists in the `telemetry` namespace, as deployed by that guide.

### Add a per-key metric label

You can add a per-key metric label such as to track metrics by user ID. Note that the `user_id` label is high cardinality: every unique value creates a new metric series, which increases Prometheus memory and storage. This is acceptable for tens or hundreds of keys, but avoid attaching unbounded identifiers at large scale. Prefer lower-cardinality dimensions like tier or team when possible.

1.  Update the existing `api-key-auth` policy to add the key’s `user_id` as a Prometheus label. The merge patch keeps authentication, model restrictions, and any budgets already configured on the Gateway.

    ```yaml
    kubectl patch AgentgatewayPolicy api-key-auth -n agentgateway-system \
      --type=merge --patch-file=/dev/stdin <<'EOF'
    spec:
      frontend:
        metrics:
          attributes:
            add:
              - name: user_id
                expression: 'apiKey.user_id'
    EOF
    ```

    Review the following table to understand this configuration.

    | Setting                                        | Description                                                                                                                                                                                                                                       |
    | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `frontend.metrics.attributes.add[].name`       | The name of the Prometheus label to add (`user_id`).                                                                                                                                                                                              |
    | `frontend.metrics.attributes.add[].expression` | A CEL expression that is evaluated per request. Use `apiKey.user_id` to read the `user_id` from the authenticated API key. If the expression fails to evaluate (for example, on an unauthenticated request), the label value is set to `unknown`. |
2. Send a few requests with each virtual key so that the metrics have per-user data to report. You can reuse the requests from [Test the virtual keys](virtual-keys.md#test-the-virtual-keys).

### Query per-key usage

1.  Port-forward the Prometheus server from the OpenTelemetry stack.

    ```sh
    kubectl port-forward -n telemetry svc/kube-prometheus-stack-prometheus 9090:9090
    ```

    Then open the Prometheus UI at `http://localhost:9090/graph` and run the following queries, or send them to the HTTP API with `curl`. For example:

    ```sh
    curl -s http://localhost:9090/api/v1/query \
      --data-urlencode 'query=sum by (user_id) (agentgateway_gen_ai_client_token_usage_sum)'
    ```

    Example output:

    ```json
    {"status":"success","data":{"resultType":"vector","result":[{"metric":{},"value":[1782410561.391,"720"]},{"metric":{"user_id":"bob"},"value":[1782410561.391,"448"]},{"metric":{"user_id":"alice"},"value":[1782410561.391,"448"]}]}}
    ```
2.  Query token usage broken down by user ID. The token usage metric carries a separate series per token type (`input`, `output`, `input_cache_read`), so match both the input and output types in a single selector and sum them, rather than adding two selectors together.

    Each result series is labeled with a `user_id`, such as `alice` and `bob`. If a key is missing the `user_id` field, or the request is not attributed to a key, its usage appears under `user_id="unknown"`.

    Example output:

    ```json
    {"status":"success","data":{"resultType":"vector","result":[{"metric":{},"value":[1782411002.488,"0"]},{"metric":{"user_id":"bob"},"value":[1782411002.488,"372.2787929364588"]},{"metric":{"user_id":"alice"},"value":[1782411002.488,"309.56920815395927"]}]}}

    {"status":"success","data":{"resultType":"vector","result":[{"metric":{},"value":[1782411059.867,"0"]},{"metric":{"user_id":"bob"},"value":[1782411059.867,"370.95800165527817"]},{"metric":{"user_id":"alice"},"value":[1782411059.867,"307.9427844448483"]}]}}
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><code>increase()</code> and <code>rate()</code> need at least two samples within the time range to report a value, so a brand-new <code>user_id</code> series shows no result until it has been scraped a few times under continuous traffic. For a quick instant check, query the cumulative counter directly: <code>sum by (user_id) (agentgateway_gen_ai_client_token_usage_sum)</code>.</p></div>
3.  Calculate costs per user by multiplying token counts by your provider’s pricing. Input and output tokens are usually priced differently, so reduce each token type to a per-user series with `sum by (user_id)` before adding them, which keeps the two sides matchable.

    Example output:

    ```json
    {"status":"success","data":{"resultType":"vector","result":[{"metric":{},"value":[1782410758.432,"0"]},{"metric":{"user_id":"bob"},"value":[1782410758.432,"6.101636101191084e-09"]},{"metric":{"user_id":"alice"},"value":[1782410758.432,"5.106526900820178e-09"]}]}}
    ```

For more information on cost tracking, see the [cost tracking guide](llm-cost-tracking.md).

## Advanced configuration

For tiered, hourly, and multi-tenant token budgets, see [Advanced per-key budgets](budget-and-spend-limits.md#advanced-per-key-budgets).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy api-key-auth -n agentgateway-system --ignore-not-found
kubectl delete configmap llm-api-keys -n agentgateway-system --ignore-not-found
kubectl delete secret llm-api-keys -n agentgateway-system --ignore-not-found
kubectl delete httproute openai -n agentgateway-system
kubectl delete AgentgatewayBackend openai -n agentgateway-system
```

To remove the rate limit server, follow the [cleanup steps](/broken/pages/852edc15157fab4f75cba702b006df3ff204b196#cleanup) in the global rate limiting guide.

[Invoice-grade attribution](invoice-grade-attribution.md)
