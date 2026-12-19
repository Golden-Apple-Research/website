# Serve a model

Expose an LLM model to clients with an AgentgatewayModel resource, including wildcard matching and provider credentials.

Expose an LLM model to clients with an `AgentgatewayModel` resource.

## About

An `AgentgatewayModel` declares one client-facing model and attaches it to a Gateway listener. Agentgateway derives the LLM routing from the models that attach to a listener, so you do not create an AgentgatewayBackend or an `HTTPRoute`.

In this guide, you turn on LLM serving for a listener and expose three kinds of models: an exact match, a wildcard match, and a model that authenticates to its provider with a Kubernetes Secret.

For more information, see [About models](about-models.md).

{% hint style="success" %}
Compare provider prefixes, exact names, wildcards, and custom names in [Choose how to expose models](../about.md#choose-how-to-expose-models).
{% endhint %}

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. Deploy the [httpbun mock LLM](/broken/pages/1719e7c8f1ff58b0b274fba5536960832c1c5df4). This guide routes to httpbun so that you do not need a provider API key. To use a real provider instead, remove the `baseURL` field from each model and follow [API keys](../provider-api-keys.md).

## Enable LLM serving on a listener

A listener serves LLM traffic only when it allows the `AgentgatewayModel` route kind. In this guide, you add the route kind to the `http` listener on the `agentgateway-proxy` Gateway that you created during setup. The gateway then serves both LLM models and ordinary `HTTPRoute` traffic on the same port.

1.  Update the listener to allow both `HTTPRoute` and `AgentgatewayModel` resources.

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
      - name: http
        port: 80
        protocol: HTTP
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

    Review the following table to understand this configuration.

    | Field                 | Value                               | Description                                                                                                                                                                                                                                                                                                         |
    | --------------------- | ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `allowedRoutes.kinds` | `AgentgatewayModel` and `HTTPRoute` | Adding `AgentgatewayModel` enables the listener’s built-in LLM paths, such as `/v1/chat/completions` and `/v1/models`. Keeping `HTTPRoute` lets your existing routes continue to work. After you set `allowedRoutes.kinds`, the listener accepts only the kinds that you list, so include every kind that you need. |
    | `listeners[0].name`   | `http`                              | Models reference this name in `parentRefs.sectionName`.                                                                                                                                                                                                                                                             |
2.  Verify that the listener now supports both kinds.

    ```sh
    kubectl get gateway agentgateway-proxy -n agentgateway-system \
      -o jsonpath='{.status.listeners[0].supportedKinds}'
    ```

    Example output:

    ```json
    [{"group":"gateway.networking.k8s.io","kind":"HTTPRoute"},{"group":"agentgateway.dev","kind":"AgentgatewayModel"}]
    ```
3. Save the gateway address in an environment variable, if you have not already.

The listener now serves LLM traffic, but it has no models yet, so every LLM request returns a `model_not_found` error.

## Serve an exact model

When you omit `spec.match`, the model matches `metadata.name` exactly. Clients request this model as `gpt-4`.

1.  Create the model.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayModel
    metadata:
      name: gpt-4
      namespace: agentgateway-system
    spec:
      parentRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
        sectionName: http
      provider: OpenAI
      baseURL: http://httpbun.default.svc.cluster.local:3090/llm
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#agentgatewaymodelspec).

    | Field        | Value                                               | Description                                                                                                                                                                      |
    | ------------ | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `parentRefs` | Gateway                                             | Attaches the model to the `http` listener. Omit `sectionName` to attach to every eligible listener on the Gateway.                                                               |
    | `provider`   | `OpenAI`                                            | The provider that serves this model. httpbun implements the OpenAI-compatible API.                                                                                               |
    | `baseURL`    | `http://httpbun.default.svc.cluster.local:3090/llm` | Overrides the provider address and base path prefix, so requests go to httpbun’s `/llm/chat/completions` endpoint instead of OpenAI. Remove this field to use the real provider. |
2.  Send a request for the model.

    ```sh
    curl -X POST http://$INGRESS_GW_ADDRESS/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gpt-4",
        "messages": [{"role": "user", "content": "Hello!"}],
        "httpbun": {"content": "Hello from the mock LLM"}
      }'
    ```

    Example output:

    ```json
    {"model":"gpt-4","usage":{"prompt_tokens":3,"completion_tokens":4,"total_tokens":7},"choices":[{"message":{"content":"Hello from the mock LLM","role":"assistant"},"finish_reason":"stop","index":0}],"object":"chat.completion"}
    ```
3.  Request a model that does not exist. Agentgateway returns an OpenAI-compatible error.

    ```sh
    curl -X POST http://$INGRESS_GW_ADDRESS/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{"model": "does-not-exist", "messages": []}'
    ```

    Example output:

    ```json
    {"error":{"message":"Model not found","type":"invalid_request_error","code":"model_not_found"}}
    ```

## Serve a family of models with a wildcard

Use `spec.match.model` to match more than one model name. The provider does not recognize the client-facing prefix, so pair the wildcard with a `model` transformation that rewrites the name before the request leaves the gateway.

1.  Create a model that matches any name that starts with `openai/`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayModel
    metadata:
      name: openai-models
      namespace: agentgateway-system
    spec:
      parentRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
        sectionName: http
      match:
        model: openai/*
      provider: OpenAI
      baseURL: http://httpbun.default.svc.cluster.local:3090/llm
      policies:
        transformations:
        - field: model
          expression: 'llmRequest.model.stripPrefix("openai/")'
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#agentgatewaymodelspec).

    | Field        | Value                                     | Description                                                                                                                            |
    | ------------ | ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
    | `model`      | `openai/*`                                | Matches any model name that starts with `openai/`. Wildcards must be `*`, a suffix such as `openai/*`, or a prefix such as `*-latest`. |
    | `field`      | `model`                                   | The field in the provider request body to rewrite, as part of a transformation policy.                                                 |
    | `expression` | `llmRequest.model.stripPrefix("openai/")` | Removes the client-facing prefix, so the provider receives `gpt-5.4-nano` rather than `openai/gpt-5.4-nano`.                           |
2.  Request a model through the wildcard. The response shows the transformed model name.

    ```sh
    curl -X POST http://$INGRESS_GW_ADDRESS/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "openai/gpt-5.4-nano",
        "messages": [{"role": "user", "content": "Hello!"}],
        "httpbun": {"content": "Hello from the mock LLM"}
      }'
    ```

    Example output. Note that `model` is `gpt-5.4-nano`, not `openai/gpt-5.4-nano`.

    ```json
    {"model":"gpt-5.4-nano","usage":{"prompt_tokens":3,"completion_tokens":4,"total_tokens":7},"choices":[{"message":{"content":"Hello from the mock LLM","role":"assistant"},"finish_reason":"stop","index":0}],"object":"chat.completion"}
    ```

## Authenticate to the provider

Real providers require credentials. Use `spec.policies.auth` to read them from a Kubernetes Secret.

1.  Create a Secret that holds the provider API key. By default, agentgateway reads the `Authorization` key.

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
2.  Create a model that references the Secret.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayModel
    metadata:
      name: gpt-5.4-nano
      namespace: agentgateway-system
    spec:
      parentRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
        sectionName: http
      provider: OpenAI
      policies:
        auth:
          secretRef:
            name: openai-secret
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#agentgatewaymodelspec).

    | Field       | Value           | Description                                                                                           |
    | ----------- | --------------- | ----------------------------------------------------------------------------------------------------- |
    | `secretRef` | `openai-secret` | The Secret to read the credential from. Set `secretRef.key` to read a key other than `Authorization`. |

    Agentgateway writes the credential to the `Authorization` header with a `Bearer` prefix. Use `policies.auth.location` to write it somewhere else, such as a custom header or query parameter.

## Verify model discovery

Every public model on a listener appears in the OpenAI-compatible discovery endpoint. The endpoint requires no configuration.

Each entry includes the OpenAI model object fields `id`, `object`, `created`, and `owned_by`. When the model catalog has metadata for a model, the entry also includes the following fields, and `created` is set to the model’s release date from the catalog. Fields that the catalog does not record are left out.

* `name`: The display name.
* `context_window`, `context_length`, `max_input_tokens`, and `max_tokens`: The token limits.
* `architecture.input_modalities` and `architecture.output_modalities`: The accepted input and output types, such as `text`, `image`, and `file`.
* `capabilities`: Whether the model supports `reasoning`, `structured_outputs`, `tools`, and `temperature`.
* `supported_parameters`: The request parameters that the model accepts, derived from its limits and capabilities.

Agentgateway looks up catalog metadata by provider and model name. It uses the upstream model when the model overrides it, and otherwise the model name that the client sends. An Azure deployment name that differs from the catalog ID, such as `agw-openai`, gets no metadata. To get metadata, name the deployment after the catalog ID, such as `gpt-4o`. If the model does not override the upstream model, you can also add a `model` transformation that maps the catalog ID to the deployment name. This works only for a transformation that adds or strips a fixed prefix or suffix, such as `"prod-" + llmRequest.model` for a `prod-gpt-4o` deployment. Agentgateway cannot reverse any other expression, such as a conditional or a fixed name like `agw-openai`, so the model gets no metadata. In either case, you can instead add an `azure` entry for the deployment name, with the metadata fields that you want, such as `limits`, to your own [model catalog](../cost-controls/model-costs.md).

Each entry also lists `preferred_endpoints`. This field holds the client endpoint paths that the gateway parses for the model, such as `/chat/completions`, `/responses`, or `/embeddings`. For most providers, the list holds the chat paths that the provider supports by default. For a `custom` provider, the list also includes the other paths in its `formats`. If the model’s catalog entry sets [`endpoints`](../cost-controls/model-costs.md#catalog-endpoints), that list replaces the default, limited to the paths that the provider can serve. For Bedrock models, the chat paths are listed only if the catalog entry records output `modalities`. A wildcard that stays unexpanded lists no endpoints.

To return only the first listed models, add the `limit` query parameter. To look up one model by ID, send a request to `/v1/models/<model-id>` or `/models/<model-id>`.

```sh
curl -s http://$INGRESS_GW_ADDRESS/v1/models
```

Example output:

```json
{
  "data": [
    {"id": "gpt-4", "object": "model", "created": 1785166485, "owned_by": "openai", "preferred_endpoints": ["/chat/completions", "/responses"]},
    {
      "id": "gpt-5.4-nano",
      "object": "model",
      "created": 1754524800,
      "owned_by": "openai",
      "name": "GPT-5 Mini",
      "context_window": 400000,
      "context_length": 400000,
      "max_input_tokens": 272000,
      "max_tokens": 128000,
      "architecture": {"input_modalities": ["text", "image"], "output_modalities": ["text"]},
      "capabilities": {"reasoning": true, "structured_outputs": true, "tools": true, "temperature": false},
      "supported_parameters": ["max_tokens", "reasoning", "reasoning_effort", "response_format", "structured_outputs", "tool_choice", "tools"],
      "preferred_endpoints": ["/chat/completions", "/responses"]
    },
    {"id": "openai/gpt-4.1", "object": "model", "created": 1744588800, "owned_by": "openai", "name": "GPT-4.1", ..., "preferred_endpoints": ["/chat/completions", "/responses"]},
    {"id": "openai/text-embedding-3-small", "object": "model", "created": 1706140800, "owned_by": "openai", "name": "text-embedding-3-small", ..., "preferred_endpoints": ["/embeddings"]},
    ...
  ],
  "object": "list"
}
```

The built-in catalog has no metadata for `gpt-4`, so that entry has only the four OpenAI fields and `preferred_endpoints`, and `created` is the time that the model was configured.

Wildcard models expand to matching IDs from the [model catalog](../cost-controls/model-costs.md) for their `provider`. For example, `openai/*` expands to IDs such as `openai/gpt-4o`. The catalog combines the built-in catalog with any catalogs that you configure. The discovery response uses catalog metadata for the extra fields.

* **Model transformations**: Agentgateway reverses transformations that strip or add a fixed string, such as `stripPrefix("openai/")`. The list then uses the model names that clients send.
* **Unexpanded patterns**: Agentgateway lists the pattern itself if the provider has no catalog entries. It also keeps the pattern if the model overrides the upstream model or uses a transformation that cannot be reversed.
* **Endpoint metadata**: The `endpoints` field of a catalog entry replaces the default `preferred_endpoints` list with the paths that the model serves. It can narrow the chat paths or add other paths. For example, the built-in catalog lists only `/embeddings` for `text-embedding-3-small`.
* **Custom providers**: To expand a wildcard, set `custom.providerOverride` to a catalog provider name, such as `openai`.
* **Internal models**: Models with `visibility: Internal` do not appear in the list.

## Troubleshooting

### Requests return `model_not_found`

**What’s happening:**

Every request fails with the following error, even for a model you created.

```json
{"error":{"message":"Model not found","type":"invalid_request_error","code":"model_not_found"}}
```

**Why it’s happening:**

The model did not attach to the listener, or it is not reachable by clients. Common causes include the following.

* The listener does not allow the `AgentgatewayModel` route kind.
* The `parentRefs` field does not match the Gateway name or `sectionName`.
* The model is in a different namespace than the Gateway, and the listener restricts `allowedRoutes.namespaces`.
* The model sets `visibility: Internal`, so clients cannot request it directly.

**How to fix it:**

1.  Check whether the parent accepted the model. An unaccepted model reports `Accepted: False` in `status.parents`.

    ```sh
    kubectl get agentgatewaymodel gpt-4 -n agentgateway-system -o yaml
    ```

    If the listener does not allow the `AgentgatewayModel` route kind, the reason is `NotAllowedByListeners`. The message names the rejecting Gateway, the listener, and the allowed route kinds. For example, a listener named `http` on the `http-only` Gateway in the `default` namespace that allows only `HTTPRoute` reports the following message.

    ```
    kind AgentgatewayModel is not allowed by Gateway default/http-only listener "http" (allowed kinds: HTTPRoute)
    ```
2.  Check how many routes attached to the listener. This count includes every `AgentgatewayModel` that attached, whether public or internal.

    ```sh
    kubectl get gateway agentgateway-proxy -n agentgateway-system \
      -o jsonpath='{.status.listeners[0].attachedRoutes}'
    ```
3.  List the models that clients can reach. If a model is missing here but the `attachedRoutes` count includes it, the model is `Internal`.

    ```sh
    curl -s http://$INGRESS_GW_ADDRESS/v1/models
    ```

### Cleanup

{% hint style="info" %}
Remove the resources you created in this guide only if you do not plan to continue to [Route across models with virtual models](virtual-models.md).
{% endhint %}

```sh
kubectl delete agentgatewaymodel gpt-4 openai-models gpt-5.4-nano -n agentgateway-system
kubectl delete secret openai-secret -n agentgateway-system
```

To stop the listener from serving LLM traffic, remove the `AgentgatewayModel` entry from `allowedRoutes.kinds`. Do not delete the `agentgateway-proxy` Gateway, because other guides use it.

[About models](about-models.md)[Virtual models](virtual-models.md)
