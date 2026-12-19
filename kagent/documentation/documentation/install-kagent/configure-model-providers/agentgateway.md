# agentgateway

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Route kagent model requests through an agentgateway deployment for traffic management, observability, and security.

<a href="https://agentgateway.dev/docs/" target="_blank">agentgateway</a> is an AI-native proxy that adds traffic management, observability, and security to large language model calls. It serves an OpenAI-compatible API, so a ModelConfig**ModelConfig**A Kubernetes custom resource naming one model at one provider, along with the credentials to reach it. An AgentTemplate references one by name, and every agent compiled from that template calls the model that it names.[Learn more](about-model-providers.md#how-a-modelconfig-reaches-an-agent) for agentgateway sets `provider: OpenAI` and points `openAI.baseUrl` at the Gateway service.

## Set up agentgateway model routing

{% hint style="info" %}
The `AgentgatewayModel` feature is experimental and disabled by default. Enable it when you install agentgateway by passing `--set agentgatewayModels.enabled=true` to the control plane Helm chart.
{% endhint %}

1. Install agentgateway in your cluster, adding `--set agentgatewayModels.enabled=true` to the Helm command for the control plane. For more information, see the <a href="https://agentgateway.dev/docs/kubernetes/latest/documentation/setup/" target="_blank">agentgateway documentation</a>.
2.  Create a `Gateway` resource for model routing.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      listeners:
      - name: http
        protocol: HTTP
        port: 80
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
3.  Store the provider credentials that agentgateway uses to call the model. agentgateway authenticates to the provider on your agents’ behalf, so this key belongs to the gateway rather than to kagent. Read the value from the `Authorization` key of the Secret by default.

    ```bash
    kubectl create secret generic openai-key -n agentgateway-system \
      --from-file=Authorization=<path-to-a-file-holding-your-api-key>
    ```
4.  Create an `AgentgatewayModel` resource for each model that kagent should reach. The resource name becomes the model name that kagent sends in its requests, so it must match the `model` field of the ModelConfig that you create later. The following example routes requests for `gpt-4o-mini` to OpenAI. For more provider and authentication options, see the <a href="https://docs.solo.io/agentgateway/kubernetes/latest/documentation/llm/models/" target="_blank">agentgateway model documentation</a>.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayModel
    metadata:
      name: gpt-4o-mini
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
            name: openai-key
    EOF
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><code>policies.auth</code> gives the gateway the credentials that it needs to reach the provider. A model with no <code>auth</code> is still accepted and programmed, and every request through it returns the provider’s own <code>401</code>, because agentgateway forwards the call with no credentials.</p></div>
5.  Save the agentgateway Gateway service address in an environment variable. The `/v1` suffix is required: kagent appends `/chat/completions` to this value, and agentgateway serves that endpoint at `/v1/chat/completions`. Without the suffix, every model call returns `404 Not Found`.

    ```bash
    export AGENTGATEWAY_URL=http://agentgateway-proxy.agentgateway-system.svc.cluster.local/v1
    ```

## Create the ModelConfig

Choose the tab that matches how your agentgateway deployment authenticates callers.

{% tabs %}
{% tab title="No authentication" %}
When your agentgateway deployment does not enforce API key authentication, the ModelConfig does not need a Secret.

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: ModelConfig
metadata:
  name: agentgateway-model-config
  namespace: kagent
spec:
  model: gpt-4o-mini
  provider: OpenAI
  openAI:
    baseUrl: "$AGENTGATEWAY_URL"
EOF
```

| Field            | Description                                                                                                                               |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `model`          | The model name to request from agentgateway. This must match the name of an `AgentgatewayModel` resource in your agentgateway deployment. |
| `provider`       | The provider to use, `OpenAI`, because agentgateway serves an OpenAI-compatible API.                                                      |
| `openAI.baseUrl` | The Kubernetes Service address of your agentgateway Gateway, including the `/v1` path.                                                    |
{% endtab %}

{% tab title="API key authentication" %}
When your agentgateway deployment applies an `apiKeyAuthentication` policy with `mode: Strict`, supply the API key that callers send in the `Authorization` header.

1.  Create a Kubernetes Secret that stores the API key, in the same namespace as the ModelConfig.

    ```bash
    export AGENTGATEWAY_API_KEY=<your-api-key>
    kubectl create secret generic kagent-agentgateway-key -n kagent \
      --from-literal AGENTGATEWAY_API_KEY=$AGENTGATEWAY_API_KEY
    ```
2.  Create the `ModelConfig`.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: ModelConfig
    metadata:
      name: agentgateway-model-config
      namespace: kagent
    spec:
      apiKeySecret: kagent-agentgateway-key
      apiKeySecretKey: AGENTGATEWAY_API_KEY
      model: gpt-4o-mini
      provider: OpenAI
      openAI:
        baseUrl: "$AGENTGATEWAY_URL"
    EOF
    ```

    | Field             | Description                                                                                                                               |
    | ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
    | `apiKeySecret`    | The name of the Kubernetes Secret that stores the agentgateway API key.                                                                   |
    | `apiKeySecretKey` | The key within that Secret that holds the API key.                                                                                        |
    | `model`           | The model name to request from agentgateway. This must match the name of an `AgentgatewayModel` resource in your agentgateway deployment. |
    | `provider`        | The provider to use, `OpenAI`, because agentgateway serves an OpenAI-compatible API.                                                      |
    | `openAI.baseUrl`  | The Kubernetes Service address of your agentgateway Gateway, including the `/v1` path.                                                    |
{% endtab %}
{% endtabs %}

For every `openAI` field, including its type, default, and validation rules, see the [API reference](../../reference/api-reference.md#openaiconfig).

## Use the ModelConfig

Reference the ModelConfig by name from an AgentTemplate in the same namespace. To use the ModelConfig from another namespace, see [Share a ModelConfig across namespaces](about-model-providers.md#share-a-modelconfig-across-namespaces).

```yaml
spec:
  modelConfig:
    name: agentgateway-model-config
```

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first agent</strong></td><td>Create an agent that uses this model, and hold a conversation with it.</td><td><a href="../../tutorials/build-and-configure/your-first-agent.md">your-first-agent.md</a></td></tr><tr><td><strong>BYO OpenAI-compatible endpoint</strong></td><td>Point the OpenAI provider at any other compatible service.</td><td><a href="byo-openai-compatible-endpoint.md">byo-openai-compatible-endpoint.md</a></td></tr></tbody></table>

[OpenAI](openai.md)[Amazon Bedrock](amazon-bedrock.md)
