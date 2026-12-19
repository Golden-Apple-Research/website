# OpenAI-compatible providers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure OpenAI-compatible providers with AgentgatewayModel presets or AgentgatewayBackend resources.

Configure OpenAI-compatible LLM providers with an AgentgatewayModel or AgentgatewayBackend resource.

## Overview

Choose the resource that matches how you want to route requests. Both approaches use the provider credentials that you create on this page.

| Resource                                  | When to use it                                                                                                                                                              |
| ----------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AgentgatewayModel`                       | Route by the model name in the request and serve standard LLM paths, such as `/v1/chat/completions`. Provider presets supply the default URL and supported request formats. |
| `AgentgatewayBackend` with an `HTTPRoute` | Configure routing by path, header, or other HTTPRoute matches. For the providers on this page, set `spec.ai.provider.openai` and configure the upstream host and path.      |

The AgentgatewayModel API is enabled by default in agentgateway 1.6. For more information about the two approaches, see [About models](../../llm-consumption/models/about-models.md#model-centric-vs-route-centric-configuration).

### Built-in OpenAI-compatible providers

For an AgentgatewayModel, use the case-sensitive `spec.provider` value in the table. You can omit `spec.baseURL` to use the preset’s default URL. For an AgentgatewayBackend, use the host and path columns with `port: 443`.

| Provider                                                                                 | Model `spec.provider` | Backend `host`                | Backend `path`                       |
| ---------------------------------------------------------------------------------------- | --------------------- | ----------------------------- | ------------------------------------ |
| Baseten                                                                                  | `Baseten`             | `inference.baseten.co`        | `/v1/chat/completions`               |
| Cerebras                                                                                 | `Cerebras`            | `api.cerebras.ai`             | `/v1/chat/completions`               |
| Cohere                                                                                   | `Cohere`              | `api.cohere.ai`               | `/compatibility/v1/chat/completions` |
| [CoreWeave Serverless Inference](/broken/pages/cd9642b9c8f9ae0c2daf43c6d1343d04cbd7ac42) | `CoreWeave`           | `api.inference.wandb.ai`      | `/v1/chat/completions`               |
| DeepInfra                                                                                | `Deepinfra`           | `api.deepinfra.com`           | `/v1/openai/chat/completions`        |
| DeepSeek                                                                                 | `Deepseek`            | `api.deepseek.com`            | `/v1/chat/completions`               |
| Fireworks AI                                                                             | `Fireworks`           | `api.fireworks.ai`            | `/inference/v1/chat/completions`     |
| Groq                                                                                     | `Groq`                | `api.groq.com`                | `/openai/v1/chat/completions`        |
| Hugging Face                                                                             | `Huggingface`         | `router.huggingface.co`       | `/v1/chat/completions`               |
| Meta                                                                                     | `Meta`                | `api.meta.ai`                 | `/v1/chat/completions`               |
| Mistral AI                                                                               | `Mistral`             | `api.mistral.ai`              | `/v1/chat/completions`               |
| [Nebius Token Factory](/broken/pages/65fc4a2fd0f9778e6c69bd03408b5a46f584888e)           | `Nebius`              | `api.tokenfactory.nebius.com` | `/v1/chat/completions`               |
| OpenRouter                                                                               | `Openrouter`          | `openrouter.ai`               | `/api/v1/chat/completions`           |
| [Perplexity](/broken/pages/3d52ed8bf7902a7dd704dcb8843bfef8cc13b4e8)                     | `Perplexity`          | `api.perplexity.ai`           | `/chat/completions`                  |
| Together AI                                                                              | `TogetherAI`          | `api.together.xyz`            | `/v1/chat/completions`               |
| xAI                                                                                      | `XAI`                 | `api.x.ai`                    | `/v1/chat/completions`               |

If your provider is not in this list but still exposes the OpenAI Chat Completions API, use the [generic endpoint](openai-compatible-providers.md#generic-openai-compatible-endpoint) template. If the upstream does not match the OpenAI API format, use [custom providers](/broken/pages/b44e2f083582b622b47a8f6a3f4a581ef2a8e84d) instead.

## Before you begin

[Install and set up an agentgateway proxy](../../get-started/install-agentgateway.md).

## Set up provider credentials

Create a Secret with an API key for the provider that you want to use. The model and backend examples both reference this Secret. Complete one configuration path after you create the credentials.

1. Get an API key for your provider. For Meta, create a key in the <a href="https://dev.meta.ai/" target="_blank">Meta Model API dashboard</a>.
2.  Save the API key in an environment variable.

    ```sh
    export MY_API_KEY='<your-api-key>'
    ```
3.  Create a Kubernetes secret to store your API key.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: Secret
    metadata:
      name: llm-provider-secret
      namespace: agentgateway-system
    type: Opaque
    stringData:
      Authorization: $MY_API_KEY
    EOF
    ```

## Configure an AgentgatewayModel

Use a provider preset to serve standard LLM APIs through the gateway. Each example uses the provider’s default URL and the Secret from the previous section. The model names in the tabs are examples. Use a model that your provider supports.

1. [Enable LLM serving on a listener](../../llm-consumption/models/serve-a-model.md#enable-llm-serving-on-a-listener). The listener must allow the `AgentgatewayModel` route kind. The examples below attach to the `http` listener of the `agentgateway-proxy` Gateway.
2.  Create the model. Select the tab for your provider and use that provider’s API key in the Secret. Set `spec.match.model` to the model that you want to serve.

    | Setting                             | Description                                                                                                                                                      |
    | ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `spec.parentRefs`                   | Attaches the model to the `http` listener of `agentgateway-proxy` in the same namespace. This listener serves the model without a separate backend or HTTPRoute. |
    | `spec.match.model`                  | The model name that clients send in requests. Each example forwards the same name to the provider.                                                               |
    | `spec.provider`                     | The provider preset, such as `Meta` or `Groq`. The preset supplies the URL and request formats.                                                                  |
    | `spec.policies.auth.secretRef.name` | The Secret that contains the provider API key in its `Authorization` entry. The Secret must be in the model’s namespace.                                         |

    To override a preset’s URL, set `spec.baseURL`. For the URL format and examples, see [Providers](../../llm-consumption/models/about-models.md#providers).
3. Send a request through the gateway. The model endpoint is `/v1/chat/completions`. Replace `<your-model>` with the `spec.match.model` value from your model configuration.

## Configure an AgentgatewayBackend

Use this approach to select the backend with an HTTPRoute. The examples configure Chat Completions through `spec.ai.provider.openai` and expose the backend on `/llm`. The model names in the tabs are examples. Use a model that your provider supports.

1.  Create an AgentgatewayBackend resource that points the `openai` provider at your provider’s host and path. Select the tab for your provider.

    Review the following table to understand this configuration.

    | Setting                    | Description                                                                                                                                                                                                                                                                               |
    | -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `ai.provider.openai.model` | Optional upstream model override. Omit this parameter to pass the client-provided model through.                                                                                                                                                                                          |
    | `host` and `port`          | The provider’s API host and port. Use `443` for HTTPS endpoints.                                                                                                                                                                                                                          |
    | `path`                     | The provider’s chat completions path. Set `path` even for providers that use the standard `/v1/chat/completions` path. When you set `host` without `path` or `pathPrefix`, the provider receives the client’s request path unchanged, such as `/llm` from the HTTPRoute in the next step. |
    | `policies.auth.secretRef`  | References the secret that contains your provider API key.                                                                                                                                                                                                                                |
    | `policies.tls.sni`         | Enables TLS and sets the SNI value to the upstream hostname.                                                                                                                                                                                                                              |
2.  Create an HTTPRoute resource that routes incoming traffic to the AgentgatewayBackend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: llm-route
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /llm
        backendRefs:
        - name: llm-backend
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
    EOF
    ```
3. Send a request to verify the setup. Replace the `model` value with the model that you configured on the AgentgatewayBackend.

## Other OpenAI-compatible providers

The following providers have their own guides with AgentgatewayModel preset and AgentgatewayBackend examples.

*

    <img src="https://agentgateway.dev/integrations/providers/coreweave.svg" alt="" height="20" width="20">

    &#x20;[CoreWeave Serverless Inference](/broken/pages/cd9642b9c8f9ae0c2daf43c6d1343d04cbd7ac42)
*

    <img src="https://agentgateway.dev/integrations/providers/nebius.svg" alt="" height="20" width="20">

    &#x20;[Nebius Token Factory](/broken/pages/65fc4a2fd0f9778e6c69bd03408b5a46f584888e)
*

    <img src="https://agentgateway.dev/integrations/providers/perplexity.svg" alt="" height="20" width="20">

    &#x20;[Perplexity](/broken/pages/3d52ed8bf7902a7dd704dcb8843bfef8cc13b4e8)

### Generic OpenAI-compatible endpoint

Use this template when the provider exposes the OpenAI Chat Completions API but is not listed in the [Built-in OpenAI-compatible providers](openai-compatible-providers.md#built-in-openai-compatible-providers) table.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
metadata:
  name: generic-openai
  namespace: agentgateway-system
spec:
  ai:
    provider:
      openai:
        model: <upstream-model-name>
      host: api.example.com
      port: 443
      path: /v1/chat/completions
  policies:
    auth:
      secretRef:
        name: provider-secret
    tls:
      sni: api.example.com
```

Use the following fields to adapt the template:

| Setting                    | Description                                                                                                                                                                                                                                                                                                                                                                                                             |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ai.provider.openai.model` | Optional upstream model override. Omit this parameter to pass the client-provided model through.                                                                                                                                                                                                                                                                                                                        |
| `host` and `port`          | Required target address for the external provider endpoint.                                                                                                                                                                                                                                                                                                                                                             |
| `path`                     | The provider’s chat completions path. Set this parameter even for the standard `/v1/chat/completions` path. When you set `host` without `path` or `pathPrefix`, the provider receives the client’s request path unchanged. To send each request format to its own path, such as Chat Completions requests to `/v1/chat/completions` and Responses requests to `/v1/responses`, set `pathPrefix: /v1` instead of `path`. |
| `policies.auth`            | Attach the provider API key secret to outbound requests.                                                                                                                                                                                                                                                                                                                                                                |
| `policies.tls.sni`         | Enable TLS and set the SNI value to the upstream hostname.                                                                                                                                                                                                                                                                                                                                                              |

If the upstream needs mixed API formats or a cluster-local backend target, use [custom providers](/broken/pages/b44e2f083582b622b47a8f6a3f4a581ef2a8e84d) instead. For self-hosted targets that already have guides, prefer the dedicated [Ollama](/broken/pages/c0123625190948a2f4c1f2b32149637278690c66) and [vLLM](/broken/pages/be3ff6f6800deb6cea39e9ba533370d24e89f0fe) pages.

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Multiple endpoints</strong></td><td>Set up other API endpoints such as embeddings or models.</td><td><a href="/broken/pages/777da9a1070186c9655b5132bb93955b152aee08">Broken link</a></td></tr><tr><td><strong>Prompt guards</strong></td><td>Set up prompt guards for your LLM traffic.</td><td><a href="../../llm-consumption/guardrails/about-guardrails.md">about-guardrails.md</a></td></tr><tr><td><strong>LLM observability</strong></td><td>View metrics and logs for LLM traffic.</td><td><a href="/broken/pages/cd27ee038f812190d4b7739ef38d9db92a2164a6">Broken link</a></td></tr></tbody></table>

[OpenAI](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c)[Perplexity](/broken/pages/3d52ed8bf7902a7dd704dcb8843bfef8cc13b4e8)
