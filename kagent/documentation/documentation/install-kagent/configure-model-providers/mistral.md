# Mistral

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Configure kagent to use Mistral models by creating a ModelConfig for the Mistral provider.

The `Mistral` provider calls the Mistral API directly. Mistral speaks the OpenAI-compatible wire protocol, but kagent exposes it as its own `provider: Mistral` value rather than routing it through the `OpenAI` provider.

{% hint style="info" %}
This provider works on the `kagent` and `byo` runtimes, but not on `codex` or `claude`. For more information, see [Agent harness](../../features/agents/agent-harness.md#model-provider-support).
{% endhint %}

## Create the ModelConfig

1.  Save your <a href="https://console.mistral.ai/api-keys" target="_blank">Mistral API key</a> as an environment variable.

    ```bash
    export MISTRAL_API_KEY=<your_api_key>
    ```
2.  Create a Kubernetes Secret that stores the API key. Create the Secret in the same namespace as the ModelConfig, such as `kagent`.

    ```bash
    kubectl create secret generic kagent-mistral -n kagent --from-literal MISTRAL_API_KEY=$MISTRAL_API_KEY
    ```
3.  Create a `ModelConfig` that references the Secret. Every field in the `mistral` block is optional, and an empty block is valid.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: mistral-model-config
      namespace: kagent
    spec:
      apiKeySecret: kagent-mistral
      apiKeySecretKey: MISTRAL_API_KEY
      model: mistral-large-latest
      provider: Mistral
      mistral: {}
    EOF
    ```

    | Field             | Description                                                                                                                          |
    | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
    | `apiKeySecret`    | The name of the Kubernetes Secret that stores the API key, in the same namespace as this ModelConfig.                                |
    | `apiKeySecretKey` | The key within that Secret that holds the API key.                                                                                   |
    | `model`           | The model to use. For the available models, see the <a href="https://docs.mistral.ai/models" target="_blank">Mistral model docs</a>. |
    | `provider`        | The provider to use, `Mistral`.                                                                                                      |
    | `mistral`         | Settings that only the Mistral provider takes. An empty block is valid. A CEL rule rejects a `mistral` block on any other provider.  |

## Mistral provider settings

The `mistral` block takes the following optional settings. For every field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#mistralconfig).

| Field         | Description                                                                              |
| ------------- | ---------------------------------------------------------------------------------------- |
| `baseUrl`     | An alternative Mistral API endpoint. Defaults to `https://api.mistral.ai/v1`.            |
| `temperature` | How much randomness the model applies when it picks the next token, written as a string. |
| `topP`        | The nucleus sampling cutoff, written as a string.                                        |
| `maxTokens`   | A cap on the tokens generated in one response. Minimum 1.                                |
| `timeout`     | How long to wait on a request to the provider, in seconds. Minimum 1.                    |

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: mistral-model-config
```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>BYO OpenAI-compatible endpoint</strong></td><td>Point the OpenAI provider at a different service.</td><td><a href="byo-openai-compatible-endpoint.md">byo-openai-compatible-endpoint.md</a></td></tr></tbody></table>

[Google Vertex AI](google-vertex-ai.md)[Ollama](ollama.md)
