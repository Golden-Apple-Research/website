# Azure AI Foundry

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Configure kagent to use models served through an Azure AI Foundry deployment.

The `Foundry` provider calls a model deployment in an Azure AI Foundry resource. By default, the chat model must be reachable through Foundry’s OpenAI-compatible chat completions API. To call a Claude model, which Foundry serves over the Anthropic Messages API, set `foundry.apiFormat` to `Anthropic`. For more information, see [Use a Claude model](azure-ai-foundry.md#use-a-claude-model).

## Create the ModelConfig

1.  Save your Azure AI Foundry API key as an environment variable.

    ```bash
    export FOUNDRY_API_KEY=<your-foundry-api-key>
    ```
2.  Create a Kubernetes Secret that stores the API key. Create the Secret in the same namespace as the ModelConfig, such as `kagent`.

    ```bash
    kubectl create secret generic foundry-api-key -n kagent --from-literal api-key=$FOUNDRY_API_KEY
    ```
3.  Create a `ModelConfig` for your Foundry deployment.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: foundry-model-config
      namespace: kagent
    spec:
      apiKeySecret: foundry-api-key
      apiKeySecretKey: api-key
      model: gpt-4.1-nano
      provider: Foundry
      foundry:
        endpoint: https://<account>.cognitiveservices.azure.com/
        deployment: gpt-4-1-nano
        apiVersion: "2024-10-21"
    EOF
    ```

    | Field                | Description                                                                                                                                                                  |
    | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `apiKeySecret`       | The name of the Kubernetes Secret that stores the API key, in the same namespace as this ModelConfig.                                                                        |
    | `apiKeySecretKey`    | The key within that Secret that holds the API key. For other ways to authenticate, see [Authentication](azure-ai-foundry.md#authentication).                                 |
    | `model`              | The model that the deployment serves.                                                                                                                                        |
    | `provider`           | The provider to use, `Foundry`.                                                                                                                                              |
    | `foundry.endpoint`   | The endpoint of your Foundry account. To read it from a ConfigMap instead, see [Read the endpoint from a ConfigMap](azure-ai-foundry.md#read-the-endpoint-from-a-configmap). |
    | `foundry.deployment` | The name of the deployment within the account. This field is required.                                                                                                       |
    | `foundry.apiVersion` | The Foundry API version to call. Defaults to `2024-10-21`.                                                                                                                   |

    For the other `foundry` settings, see [Azure AI Foundry provider settings](azure-ai-foundry.md#azure-ai-foundry-provider-settings).

## Azure AI Foundry provider settings

The `foundry` block takes the following settings. For every field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#foundryconfig).

| Field          | Description                                                                                                                                                                                                                                                                                     |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `deployment`   | The deployment name within the Foundry account. Required.                                                                                                                                                                                                                                       |
| `endpoint`     | The endpoint of the Foundry account.                                                                                                                                                                                                                                                            |
| `endpointFrom` | Read the endpoint from a key in a ConfigMap instead of setting it inline. Use this field when the endpoint differs per environment and is published by a platform team. For more information, see [Read the endpoint from a ConfigMap](azure-ai-foundry.md#read-the-endpoint-from-a-configmap). |
| `apiVersion`   | The Foundry API version. Defaults to `2024-10-21`. kagent ignores this field when `apiFormat` is `Anthropic`.                                                                                                                                                                                   |
| `apiFormat`    | The API that kagent calls on the deployment. `OpenAI`, the default, calls the OpenAI-compatible chat completions API. `Anthropic` calls the Anthropic Messages API, which serves Claude models. For more information, see [Use a Claude model](azure-ai-foundry.md#use-a-claude-model).         |

### Read the endpoint from a ConfigMap

Set `endpointFrom` in place of `endpoint` to take the endpoint from a ConfigMap in the same namespace.

```yaml
spec:
  provider: Foundry
  model: gpt-4.1-nano
  apiKeySecret: foundry-api-key
  apiKeySecretKey: api-key
  foundry:
    endpointFrom:
      name: foundry-endpoint
      key: endpoint
    deployment: gpt-4-1-nano
```

When the named ConfigMap or key does not exist, the ModelConfig**ModelConfig**A Kubernetes custom resource naming one model at one provider, along with the credentials to reach it. An AgentTemplate references one by name, and every agent compiled from that template calls the model that it names.[Learn more](about-model-providers.md#how-a-modelconfig-reaches-an-agent) reports `Accepted` as `False`. Inspect it to find which reference failed.

```bash
kubectl describe modelconfig foundry-model-config -n kagent
```

## Use a Claude model

Foundry serves Claude models over the Anthropic Messages API and not over the OpenAI-compatible API. Set `foundry.apiFormat` to `Anthropic` so that kagent calls the Messages API. The example reuses the Secret that [Create the ModelConfig](azure-ai-foundry.md#create-the-modelconfig) creates.

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: ModelConfig
metadata:
  name: foundry-claude
  namespace: kagent
spec:
  apiKeySecret: foundry-api-key
  apiKeySecretKey: api-key
  model: claude-sonnet-4-5
  provider: Foundry
  foundry:
    endpoint: https://<account>.cognitiveservices.azure.com/
    deployment: claude-sonnet-4-5
    apiFormat: Anthropic
EOF
```

kagent sends each request to `<endpoint>/anthropic/v1/messages` and puts the deployment name in the request’s `model` field. The `apiVersion` field has no effect, because the Messages API takes its version from a request header instead. Authentication works as it does for any other Foundry deployment, as described in [Authentication](azure-ai-foundry.md#authentication).

## Authentication

| Configuration            | Credential                                                                                                                                                                                                                                                          |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `apiKeySecret` is set    | The API key from the referenced Secret.                                                                                                                                                                                                                             |
| `tokenPassthrough: true` | The bearer token from the caller’s request, forwarded to Foundry as the API key. Mutually exclusive with `apiKeySecret`.                                                                                                                                            |
| `actorJwt` is set        | A newly issued Actor token, sent in the provider’s credential header. Mutually exclusive with `apiKeySecret`, `apiKeySecretKey`, and `tokenPassthrough`. For more information, see [Authenticate as the Actor](about-model-providers.md#authenticate-as-the-actor). |

{% hint style="warning" %}
**Azure Workload Identity is not currently supported.** In earlier versions of kagent, omitting the credential fields fell back to Azure Workload Identity, which depended on an annotated ServiceAccount on the agent’s pod. An agent now runs as a Substrate Actor rather than as a pod that kagent controls, so there is no per-agent ServiceAccount to federate an Azure identity onto. Supply an API key instead.
{% endhint %}

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: foundry-model-config
```

## Memory embeddings

A Foundry deployment can also serve the embedding model behind [long-term memory](../../features/agents/agent-memory.md). Point a second ModelConfig at your embedding deployment, reusing the Secret that [Create the ModelConfig](azure-ai-foundry.md#create-the-modelconfig) creates, then name it from the Harness’s `spec.kagent.memory.modelConfigRef`.

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: ModelConfig
metadata:
  name: foundry-embeddings
  namespace: kagent
spec:
  apiKeySecret: foundry-api-key
  apiKeySecretKey: api-key
  model: text-embedding-3-small
  provider: Foundry
  foundry:
    endpoint: https://<account>.cognitiveservices.azure.com/
    deployment: text-embedding-3-small
EOF
```

## Troubleshooting

| Symptom                                               | Cause                                                                                                                                                                                                          |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The ModelConfig reports `Accepted` as `False`         | A referenced Secret or [`endpointFrom` ConfigMap](azure-ai-foundry.md#read-the-endpoint-from-a-configmap) does not exist, or does not hold the named key. Run `kubectl describe modelconfig` to see which one. |
| Foundry returns `401 Unauthorized` or `403 Forbidden` | The API key does not have access to the resource. For the credential options, see [Authentication](azure-ai-foundry.md#authentication).                                                                        |
| The Agent reports `Compatible` as `False`             | The resolved configuration cannot run on the Harness. Read the condition message for the specific reason.                                                                                                      |

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>Azure OpenAI</strong></td><td>Reach OpenAI models hosted directly on Azure OpenAI.</td><td><a href="azure-openai.md">azure-openai.md</a></td></tr></tbody></table>

[Anthropic](anthropic.md)[Azure OpenAI](azure-openai.md)
