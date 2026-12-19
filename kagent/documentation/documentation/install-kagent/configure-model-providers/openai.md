# OpenAI

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure kagent to use OpenAI models by creating a ModelConfig for the OpenAI provider.

The `OpenAI` provider calls the OpenAI API directly.

{% hint style="info" %}
This provider works on the `kagent`, `byo`, and `codex` runtimes, but not on `claude`. A `codex` Harness additionally requires `openAI.apiFormat: responses` and does not accept any other `openAI` setting beyond `baseUrl`. For more information, see [Agent harness](../../features/agents/agent-harness.md#model-provider-support). It also backs every OpenAI-compatible endpoint, so several other providers in this section set `provider: OpenAI` and point `openAI.baseUrl` somewhere else.
{% endhint %}

## Create the ModelConfig

1.  Save your <a href="https://platform.openai.com/api-keys" target="_blank">OpenAI API key</a> as an environment variable.

    ```bash
    export OPENAI_API_KEY=<your_api_key>
    ```
2.  Create a Kubernetes Secret that stores the API key. Create the Secret in the same namespace as the ModelConfig, such as `kagent`. If you set an API key when you installed kagent, the chart already created this Secret. The command updates the Secret in that case.

    ```bash
    kubectl create secret generic kagent-openai -n kagent --from-literal OPENAI_API_KEY=$OPENAI_API_KEY \
      --dry-run=client -o yaml | kubectl apply -f -
    ```
3.  Create a `ModelConfig` that references the Secret.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: openai-model-config
      namespace: kagent
    spec:
      apiKeySecret: kagent-openai
      apiKeySecretKey: OPENAI_API_KEY
      model: gpt-4o-mini
      provider: OpenAI
      openAI: {}
    EOF
    ```

    | Field             | Description                                                                                                                                        |
    | ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `apiKeySecret`    | The name of the Kubernetes Secret that stores the API key, in the same namespace as this ModelConfig.                                              |
    | `apiKeySecretKey` | The key within that Secret that holds the API key.                                                                                                 |
    | `model`           | The model to use. For the available models, see the <a href="https://developers.openai.com/api/docs/models" target="_blank">OpenAI model docs</a>. |
    | `provider`        | The provider to use, `OpenAI`.                                                                                                                     |
    | `openAI`          | Settings that only the OpenAI provider takes. An empty block is valid, and is the common case for OpenAI itself.                                   |

## OpenAI provider settings

The `openAI` block takes the following optional settings. For every field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#openaiconfig).

| Field                 | Description                                                                                                                                                                                                                                          |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `baseUrl`             | An alternative API endpoint. Set this to point the OpenAI provider at an OpenAI-compatible service rather than at OpenAI.                                                                                                                            |
| `organization`        | The OpenAI organization to bill requests to.                                                                                                                                                                                                         |
| `apiFormat`           | Which OpenAI HTTP API to call, either `chatCompletions` or `responses`. Defaults to `chatCompletions`. Use `responses` for gateways and models that require the Responses API.                                                                       |
| `maxTokens`           | A cap on the tokens generated in one response, sent as the deprecated `max_tokens` parameter. Reasoning models reject it. Mutually exclusive with `maxCompletionTokens`.                                                                             |
| `maxCompletionTokens` | A cap on visible output plus reasoning tokens, sent as `max_completion_tokens`. Reasoning models require this field in place of `maxTokens`. Mutually exclusive with `maxTokens`.                                                                    |
| `reasoningEffort`     | How many reasoning tokens the model generates before it answers. Accepted values are `none`, `minimal`, `low`, `medium`, `high`, and `xhigh`. Support varies by model, and some models require `none` to use tools through the Chat Completions API. |
| `temperature`         | How much randomness the model applies when it picks the next token.                                                                                                                                                                                  |
| `topP`                | The nucleus sampling cutoff.                                                                                                                                                                                                                         |
| `frequencyPenalty`    | How strongly to discourage repeating tokens that already appeared.                                                                                                                                                                                   |
| `presencePenalty`     | How strongly to discourage reusing topics that already appeared.                                                                                                                                                                                     |
| `seed`                | A fixed seed, for more repeatable output.                                                                                                                                                                                                            |
| `n`                   | How many completions to request.                                                                                                                                                                                                                     |
| `timeout`             | How long to wait on a request to the provider.                                                                                                                                                                                                       |

The `openAI` block in `v1alpha3` does not include the `tokenExchange` field that 0.x accepted. When a ModelConfig sets `tokenExchange`, the API server rejects the ModelConfig and reports the field as unknown.

## Send a file to the model

When `apiFormat` is `responses`, the `kagent` runtime sends supported files through the Responses API without first extracting them as text. The provider fetches a link only in the turn that sends it. In later turns, the runtime replaces the link with the bare URL as text.

| What the message includes                                                | What the runtime sends                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| An `http://` or `https://` link with an `image/` media type              | An `input_image` part with the link.                                                                                                                                                                                                                                                                                                                                                            |
| An `http://` or `https://` link with any other media type, such as a PDF | An `input_file` part with the link.                                                                                                                                                                                                                                                                                                                                                             |
| Inline image bytes                                                       | An `input_image` part with the bytes as a `data:` URL.                                                                                                                                                                                                                                                                                                                                          |
| Inline bytes of a PDF, `.docx`, `.xlsx`, or `.pptx` file                 | An `input_file` part with the bytes as a `data:` URL. The bytes must match the media type. A file whose bytes do not match, such as a text file labeled `application/pdf`, reaches the model as a note that the file could not be read. When the inline PDF and Office files in the Session total more than 50 MB, the runtime sends the newest files and replaces each older file with a note. |
| Inline bytes of any other type                                           | The file’s text, or a note when the file cannot be read as text.                                                                                                                                                                                                                                                                                                                                |

The runtime refuses a link whose scheme is not `http` or `https`. When the newest user message includes such a link, the turn fails with `cannot send link "<uri>" with media type "<type>": this provider integration can only pass http and https links`. A link in an older message does not fail the turn, because the runtime sends links from older messages as bare URLs. A model with a fetch tool can still retrieve the file.

When a link or an inline PDF or Office file has a display name, the runtime adds a text part that reads `File: <name>` immediately before the file part. An inline image does not get this text part. For the file types and sizes that the UI accepts, see [Attach files to a message](../../features/ui/launch-the-ui.md#attach-files-to-a-message).

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: openai-model-config
```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>BYO OpenAI-compatible endpoint</strong></td><td>Point the OpenAI provider at a different service.</td><td><a href="byo-openai-compatible-endpoint.md">byo-openai-compatible-endpoint.md</a></td></tr></tbody></table>

[About model providers](about-model-providers.md)[agentgateway](agentgateway.md)
