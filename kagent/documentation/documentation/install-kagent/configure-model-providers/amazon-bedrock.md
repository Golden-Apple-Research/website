# Amazon Bedrock

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Configure kagent to use models served through AWS Bedrock, with either the native Bedrock provider or its OpenAI-compatible API.

Amazon Bedrock serves models from several families behind one AWS API. kagent reaches it two ways: the native `Bedrock` provider, which is the fuller integration, and Bedrock’s OpenAI-compatible endpoint through the `OpenAI` provider.

Prefer the native provider. If you need the OpenAI request format, or an inference profile that only that endpoint exposes, use the OpenAI-compatible path.

{% hint style="info" %}
Bedrock is the only provider that every runtime supports. On each runtime, the Bedrock credential must be a bearer token. For a `codex` Harness, you must use OpenAI `gpt-*` model IDs. Neither a `codex` nor a `claude` Harness accepts a `bedrock` setting beyond `region`. An Agent that pairs either Harness with any other `bedrock` setting reports the `Compatible` condition as `False`. For more information, see [Agent harness](../../features/agents/agent-harness.md#model-provider-support).
{% endhint %}

{% hint style="warning" %}
Both paths authenticate with credentials from a Kubernetes Secret. Attaching an AWS IAM role to the agent, such as with <a href="https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html" target="_blank">EKS IAM Roles for Service Accounts</a>, is not currently supported: an agent runs as a Substrate Actor rather than as a pod that kagent controls, so there is no per-agent ServiceAccount to attach a role to.
{% endhint %}

## Before you begin

1. Grant the identity that issues your API key permission to call Bedrock. At minimum you need `bedrock:InvokeModel` for the models that you use. For more information, see the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html" target="_blank">AWS Bedrock model access docs</a>.
2. Choose an AWS region and a Bedrock model, and confirm that your account has access to that model in that region. For the available models, see the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html" target="_blank">AWS Bedrock supported models docs</a>.

## Native Bedrock provider

The native provider authenticates with a Bedrock API key, which kagent sends as a bearer token.

1.  Create a Bedrock API key. For more information, see the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/getting-started-api-keys.html" target="_blank">AWS Bedrock API keys guide</a>.

    ```bash
    export AWS_BEARER_TOKEN_BEDROCK=<your-bedrock-api-key>
    ```
2.  Create a Kubernetes Secret that holds the token under the key `AWS_BEARER_TOKEN_BEDROCK`. kagent looks that key up by name, so no other key works. Create the Secret in the same namespace as the ModelConfig, such as `kagent`.

    ```bash
    kubectl create secret generic bedrock-credentials -n kagent \
      --from-literal AWS_BEARER_TOKEN_BEDROCK=$AWS_BEARER_TOKEN_BEDROCK
    ```

    <div data-gb-custom-block data-tag="hint" data-style="warning" class="hint hint-warning"><p>A Secret that holds <code>AWS_ACCESS_KEY_ID</code> and <code>AWS_SECRET_ACCESS_KEY</code> instead does not work on any runtime. IAM credentials sign each request locally, and an agent reaches its provider through an egress gateway that injects a static header, so kagent rejects the ModelConfig. The Agent reports the <code>Compatible</code> condition as <code>False</code> with the message <code>environment credential "AWS_ACCESS_KEY_ID" cannot use gateway header injection; local signing and arbitrary secret environment variables are unsupported</code>. For more information, see <a href="about-model-providers.md#credentials-that-kagent-rejects">About model providers</a>.</p></div>
3.  Create a `ModelConfig` that uses the `Bedrock` provider.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: bedrock-model-config
      namespace: kagent
    spec:
      apiKeySecret: bedrock-credentials
      model: us.anthropic.claude-sonnet-4-20250514-v1:0
      provider: Bedrock
      bedrock:
        region: us-east-1
    EOF
    ```

    | Field            | Description                                                                                                                                                                   |
    | ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `apiKeySecret`   | The name of the Kubernetes Secret that holds `AWS_BEARER_TOKEN_BEDROCK`.                                                                                                      |
    | `model`          | The Bedrock model ID. For the format, see the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html" target="_blank">AWS Bedrock model IDs</a>. |
    | `provider`       | The provider to use, `Bedrock`.                                                                                                                                               |
    | `bedrock.region` | The AWS region that serves the model. This field is required.                                                                                                                 |

### Bedrock provider settings

The `bedrock` block takes the following settings. For every field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#bedrockconfig).

| Field                          | Description                                                                                                                                        |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `region`                       | The AWS region that serves the model. Required.                                                                                                    |
| `additionalModelRequestFields` | Extra request fields to pass through to the model, as arbitrary JSON. Use this field for parameters that only one model family accepts.            |
| `promptCaching`                | Whether to cache prompt prefixes across requests. Defaults to `false`.                                                                             |
| `cacheTTL`                     | How long a cached prefix lives, either `5m` or `1h`. Defaults to `5m`.                                                                             |
| `guardrail`                    | An AWS Bedrock guardrail to apply, given as an `identifier` and a `version`, with an optional `trace` of `disabled`, `enabled`, or `enabled_full`. |
| `readTimeout`                  | How long to wait on a response, in seconds.                                                                                                        |
| `connectTimeout`               | How long to wait on a connection, in seconds.                                                                                                      |

## OpenAI-compatible endpoint

Bedrock also serves an <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/inference-chat-completions.html" target="_blank">OpenAI-compatible chat completions API</a>, which the `OpenAI` provider can call.

1.  Follow the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/getting-started-api-keys.html" target="_blank">AWS Bedrock API keys guide</a> to create an API key, and save it as an environment variable.

    ```bash
    export AWS_API_KEY=<your-aws-api-key>
    ```
2.  Create a Kubernetes Secret that stores the API key.

    ```bash
    kubectl create secret generic kagent-bedrock -n kagent --from-literal AWS_API_KEY=$AWS_API_KEY
    ```
3.  Create a `ModelConfig` that uses the `OpenAI` provider and points at the Bedrock endpoint for your region.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: bedrock-openai-model-config
      namespace: kagent
    spec:
      apiKeySecret: kagent-bedrock
      apiKeySecretKey: AWS_API_KEY
      model: amazon.titan-text-express-v1
      provider: OpenAI
      openAI:
        baseUrl: https://bedrock-runtime.us-west-2.amazonaws.com/openai/v1
    EOF
    ```

    | Field             | Description                                                                                                                     |
    | ----------------- | ------------------------------------------------------------------------------------------------------------------------------- |
    | `apiKeySecret`    | The name of the Kubernetes Secret that stores the AWS API key.                                                                  |
    | `apiKeySecretKey` | The key within that Secret that holds the API key.                                                                              |
    | `model`           | The Bedrock model ID, such as `amazon.titan-text-express-v1`.                                                                   |
    | `provider`        | The provider to use, `OpenAI`.                                                                                                  |
    | `openAI.baseUrl`  | The Bedrock OpenAI-compatible endpoint for your region, in the form `https://bedrock-runtime.<region>.amazonaws.com/openai/v1`. |

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: bedrock-model-config
```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>About model providers</strong></td><td>Understand how a ModelConfig reaches a running agent.</td><td><a href="about-model-providers.md">about-model-providers.md</a></td></tr></tbody></table>

[agentgateway](agentgateway.md)[Anthropic](anthropic.md)
