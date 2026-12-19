# BYO OpenAI-compatible endpoint

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure kagent to use any provider that serves the OpenAI API, including a self-hosted gateway in front of your own models.

Many providers serve the <a href="https://developers.openai.com/api/reference/overview" target="_blank">OpenAI API</a> rather than an API of their own. To use one, set `provider: OpenAI` and point `openAI.baseUrl` at the provider’s endpoint. This mechanism is used by the [xAI](xai.md) and [Amazon Bedrock](amazon-bedrock.md) OpenAI-compatible paths.

## Create the ModelConfig

The following example uses <a href="https://cohere.com/" target="_blank">Cohere</a>, which serves an OpenAI-compatible endpoint.

1.  Save the API key from your provider as an environment variable.

    ```bash
    export PROVIDER_API_KEY=<your_api_key>
    ```
2.  Create a Kubernetes Secret that stores the API key. Create the Secret in the same namespace as the ModelConfig, such as `kagent`.

    ```bash
    kubectl create secret generic kagent-my-provider -n kagent --from-literal PROVIDER_API_KEY=$PROVIDER_API_KEY
    ```
3.  Create a `ModelConfig` that points at your provider’s endpoint.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: my-provider-model-config
      namespace: kagent
    spec:
      apiKeySecret: kagent-my-provider
      apiKeySecretKey: PROVIDER_API_KEY
      model: command-a-03-2025
      provider: OpenAI
      openAI:
        baseUrl: https://api.cohere.ai/compatibility/v1
    EOF
    ```

    | Field             | Description                                                                                                              |
    | ----------------- | ------------------------------------------------------------------------------------------------------------------------ |
    | `apiKeySecret`    | The name of the Kubernetes Secret that stores the API key, in the same namespace as this ModelConfig.                    |
    | `apiKeySecretKey` | The key within that Secret that stores the API key.                                                                      |
    | `model`           | The model identifier that your provider routes on. Consult your provider’s documentation.                                |
    | `provider`        | The provider to use, `OpenAI`.                                                                                           |
    | `openAI.baseUrl`  | Your provider’s OpenAI-compatible endpoint. Providers often serve this at a dedicated path, such as `/compatibility/v1`. |

For the rest of the settings that the `openAI` block accepts, see [OpenAI](openai.md#openai-provider-settings). Not every compatible provider honors every setting, so check your provider’s documentation before setting one. For every `openAI` field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#openaiconfig).

## Choose an API format

Your provider must serve the OpenAI HTTP API that the ModelConfig’s `openAI.apiFormat` field selects. When `apiFormat` is set to `chatCompletions`, the runtime posts to `/chat/completions` under `baseUrl`. When `apiFormat` is set to `responses`, the runtime posts to `/responses` under `baseUrl`. For the default `apiFormat` of a ModelConfig that you create, see <a href="openai.md#openai-provider-settings" target="_blank">OpenAI provider settings</a>.

The `default-model-config` ModelConfig that the installation creates for the `OpenAI` provider sets `apiFormat` to `responses`. To point `default-model-config` at a provider that serves the Responses API, set only the `providers.openAI.config.baseUrl` Helm value. If the provider serves only the Chat Completions API, also set `providers.openAI.config.apiFormat` to `chatCompletions`.

A `codex` Harness requires `apiFormat` to be `responses`, and accepts no other `openAI` setting except `baseUrl`. If you set `apiFormat` to `chatCompletions`, or set any other `providers.openAI.config` value, agents on a `codex` Harness cannot use `default-model-config`.

## Self-hosted vLLM behind a gateway

To serve your own model, run a <a href="https://docs.vllm.ai/" target="_blank">vLLM</a> server behind an OpenAI-compatible gateway, such as <a href="https://github.com/maximhq/bifrost" target="_blank">Bifrost</a> or <a href="https://docs.litellm.ai/" target="_blank">LiteLLM</a>. Requests then travel from kagent through the gateway to vLLM, and you configure the gateway as the provider endpoint.

Launch vLLM with automatic tool choice, and set `model` to the identifier that the gateway routes on.

### Enable tool calling in vLLM

kagent sends a `tools` array with `tool_choice: "auto"` on every request. By default, kagent’s runtime registers built-in tools on every agent, such as `ask_user`, the file tools, and `bash`. kagent therefore sends that array even when you do not bind any tools yourself. To prevent every agent turn from failing, launch vLLM with automatic tool choice enabled.

```bash
vllm serve Qwen/Qwen2.5-7B-Instruct \
  --enable-auto-tool-choice \
  --tool-call-parser hermes
```

The correct `--tool-call-parser` depends on your model family. Qwen2.5 uses `hermes`. Llama 3.1 uses `llama3_json`. Parser names change across vLLM releases, so check the <a href="https://docs.vllm.ai/en/latest/features/tool_calling.html" target="_blank">vLLM tool calling docs</a> for the current name for your model.

### Use the gateway’s model identifier

Set `model` to the identifier that your gateway routes on, which is often provider-prefixed and can differ from the bare model name that vLLM serves internally. Point `openAI.baseUrl` at the gateway. LiteLLM defaults to port `4000`. Bifrost defaults to port `8080`.

```yaml
spec:
  apiKeySecret: kagent-my-provider
  apiKeySecretKey: PROVIDER_API_KEY
  model: vllm/Qwen/Qwen2.5-7B-Instruct
  provider: OpenAI
  openAI:
    baseUrl: http://litellm.kagent.svc.cluster.local:4000/v1
```

### Troubleshooting a 400 from the provider

When every agent message fails with a generic `provider API error (status 400)`, the most common cause is a vLLM server started without `--enable-auto-tool-choice` and a matching `--tool-call-parser`. Restart vLLM with both flags and try again.

## TLS

A provider on your own network might present a Transport Layer Security (TLS) certificate that the agent does not already trust. To skip verification of that certificate, set `tls.disableVerify` to `true`. The field defaults to `false`.

{% hint style="info" %}
**The `tls` block does not accept a certificate authority (CA) bundle.** An agent running on Agent Substrate**Agent Substrate**The runtime that kagent runs agents on. It multiplexes many sandboxed Actors onto a smaller pool of pre-started Workers, suspending idle ones to snapshots.[Learn more](../../overview/agent-substrate-architecture.md) cannot mount files, so the API server rejects `caCertSecretRef`, `caCertSecretKey`, and `disableSystemCAs` as unknown fields. Use a certificate that chains to a public authority, or terminate Transport Layer Security (TLS) at a gateway that the agent can trust.
{% endhint %}

The following ModelConfig turns off verification for a provider on an internal network.

```yaml
spec:
  apiKeySecret: kagent-my-provider
  apiKeySecretKey: PROVIDER_API_KEY
  model: command-a-03-2025
  provider: OpenAI
  openAI:
    baseUrl: https://llm.internal.example.com/v1
  tls:
    disableVerify: true
```

{% hint style="warning" %}
Disabling verification removes the guarantee that the agent connects to the intended server. Disable verification only for local testing, never in production.
{% endhint %}

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: my-provider-model-config
```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>agentgateway</strong></td><td>Route model traffic through an agentgateway deployment.</td><td><a href="agentgateway.md">agentgateway.md</a></td></tr></tbody></table>

[xAI](xai.md)
