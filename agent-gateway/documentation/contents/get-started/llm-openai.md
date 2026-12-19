# LLM (OpenAI)

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Expose OpenAI models through agentgateway on Kubernetes and send a chat completion request.

Expose <a href="https://openai.com/" target="_blank">OpenAI</a> models through agentgateway and send a chat completion request.

{% hint style="info" %}
To try this without a provider API key, follow the [httpbun guide](/broken/pages/1719e7c8f1ff58b0b274fba5536960832c1c5df4). Httpbun provides a mock API compatible with OpenAI chat completions.
{% endhint %}

## Before you begin

Complete the [Install agentgateway](install-agentgateway.md) quick start to create the `agentgateway-proxy` Gateway.

## Steps

### Step 1: Store your API key

1.  <a href="https://platform.openai.com/api-keys" target="_blank">Create an API key to access the OpenAI API</a>, and save it in an environment variable.

    ```sh
    export OPENAI_API_KEY='<your-api-key>'
    ```
2.  Create a Kubernetes Secret that stores the API key. By default, agentgateway reads the key from the `Authorization` field and sends it to the provider as a bearer token.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: Secret
    metadata:
      name: openai-secret
      namespace: agentgateway-system
    type: Opaque
    stringData:
      Authorization: $OPENAI_API_KEY
    EOF
    ```

### Step 2: Allow models on the Gateway

Allow the `AgentgatewayModel` route kind on the Gateway’s `http` listener. The listener accepts only the kinds you list in `allowedRoutes.kinds`, so keep `HTTPRoute` for the other quick starts.

```yaml
kubectl apply -f- <<EOF
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: agentgateway-proxy
  namespace: agentgateway-system
spec:
  gatewayClassName: agentgateway
  listeners:
  - protocol: HTTP
    port: 80
    name: http
    allowedRoutes:
      namespaces:
        from: All
      kinds:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
      - group: agentgateway.dev
        kind: AgentgatewayModel
EOF
```

### Step 3: Expose the OpenAI models

Create an `AgentgatewayModel` resource that matches `openai/*` model names. Clients request names such as `openai/gpt-5.4-nano`. A `model` transformation strips the prefix, so OpenAI receives `gpt-5.4-nano`.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayModel
metadata:
  name: openai
  namespace: agentgateway-system
spec:
  parentRefs:
  - group: gateway.networking.k8s.io
    kind: Gateway
    name: agentgateway-proxy
    sectionName: http
  match:
    model: "openai/*"
  provider: OpenAI
  policies:
    auth:
      secretRef:
        name: openai-secret
    transformations:
    - field: model
      expression: 'llmRequest.model.stripPrefix("openai/")'
EOF
```

Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#agentgatewaymodelspec).

| Field                           | Description                                                                    |
| ------------------------------- | ------------------------------------------------------------------------------ |
| `spec.parentRefs`               | Attaches the model to the `http` listener of the `agentgateway-proxy` Gateway. |
| `spec.match.model`              | Matches model names that start with `openai/`.                                 |
| `spec.provider`                 | The provider that serves the requests.                                         |
| `spec.policies.auth`            | References the Secret that stores the provider API key.                        |
| `spec.policies.transformations` | Removes the `openai/` prefix before forwarding the request.                    |

{% hint style="success" %}
Compare provider prefixes, exact names, wildcards, and custom names in [Choose how to expose models](../llm-consumption/about.md#choose-how-to-expose-models).
{% endhint %}

### Step 4: Send a request

1. Get the address of the agentgateway proxy.
2.  Send a chat completion request for an OpenAI model. Prefix the model name with `openai/`.

    ```sh
    curl -s "http://$INGRESS_GW_ADDRESS/v1/chat/completions" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "openai/gpt-5.4-nano",
        "messages": [{"role": "user", "content": "Say hello in one sentence."}]
      }' | jq
    ```

    The response uses the provider’s model name without the `openai/` prefix.

    Example output (abbreviated):

    ```json
    {
      "model": "gpt-5.4-nano-2026-03-17",
      "object": "chat.completion",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "Hello! How can I help you today?"
          },
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 13,
        "completion_tokens": 18,
        "total_tokens": 31
      }
    }
    ```
3.  Optional: List the models that clients can request. Agentgateway expands `openai/*` into the OpenAI models from its built-in model catalog.

    ```sh
    curl -s "http://$INGRESS_GW_ADDRESS/v1/models" | jq -r '.data[].id'
    ```

    Example output (abbreviated):

    ```
    openai/gpt-4.1
    openai/gpt-4o
    openai/gpt-5.4
    openai/gpt-5.4-nano
    ...
    ```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Choose how to expose models</strong></td><td>Compare provider prefixes, exact names, wildcards, and custom model names.</td><td><a href="../llm-consumption/about.md#choose-how-to-expose-models">#choose-how-to-expose-models</a></td></tr><tr><td><strong>Virtual models</strong></td><td>Split traffic, fail over, or route by request context behind one model name.</td><td><a href="../llm-consumption/models/virtual-models.md">virtual-models.md</a></td></tr><tr><td><strong>Providers</strong></td><td>Configure Anthropic, Gemini, Bedrock, and other LLM providers.</td><td><a href="../llm/providers/">providers</a></td></tr></tbody></table>

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayModel openai -n agentgateway-system
kubectl delete secret openai-secret -n agentgateway-system
```

[Install agentgateway](install-agentgateway.md)[MCP servers](mcp-servers.md)
