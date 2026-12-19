# xAI

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Configure kagent to use xAI Grok models through xAI’s OpenAI-compatible API.

xAI’s Grok models are served through an OpenAI-compatible API, so a ModelConfig**ModelConfig**A Kubernetes custom resource naming one model at one provider, along with the credentials to reach it. An AgentTemplate references one by name, and every agent compiled from that template calls the model that it names.[Learn more](about-model-providers.md#how-a-modelconfig-reaches-an-agent) for xAI sets `provider: OpenAI` and points `openAI.baseUrl` at xAI. There is no separate xAI provider value.

## Create the ModelConfig

1.  Save your <a href="https://console.x.ai/" target="_blank">xAI API key</a> as an environment variable.

    ```bash
    export XAI_API_KEY=<your_api_key>
    ```
2.  Create a Kubernetes Secret that stores the API key. Create the Secret in the same namespace as the ModelConfig, such as `kagent`.

    ```bash
    kubectl create secret generic kagent-xai -n kagent --from-literal XAI_API_KEY=$XAI_API_KEY
    ```
3.  Create a `ModelConfig` that references the Secret and sets the xAI base URL.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: grok-model-config
      namespace: kagent
    spec:
      apiKeySecret: kagent-xai
      apiKeySecretKey: XAI_API_KEY
      model: grok-3
      provider: OpenAI
      openAI:
        baseUrl: https://api.x.ai/v1
    EOF
    ```

    | Field             | Description                                                                                                                                    |
    | ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
    | `apiKeySecret`    | The name of the Kubernetes Secret that stores the API key, in the same namespace as this ModelConfig.                                          |
    | `apiKeySecretKey` | The key within that Secret that holds the API key.                                                                                             |
    | `model`           | The Grok model to use. For the available models, see the <a href="https://docs.grok.com/developers/models" target="_blank">xAI model docs</a>. |
    | `provider`        | The provider to use, `OpenAI`. xAI is reached through the OpenAI provider.                                                                     |
    | `openAI.baseUrl`  | The xAI API endpoint, `https://api.x.ai/v1`.                                                                                                   |

For the rest of the settings that the `openAI` block accepts, see [OpenAI](openai.md#openai-provider-settings). For every `openAI` field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#openaiconfig).

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: grok-model-config
```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>BYO OpenAI-compatible endpoint</strong></td><td>Point the OpenAI provider at any other compatible service.</td><td><a href="byo-openai-compatible-endpoint.md">byo-openai-compatible-endpoint.md</a></td></tr></tbody></table>

[SAP AI Core](sap-ai-core.md)[BYO OpenAI-compatible endpoint](byo-openai-compatible-endpoint.md)
