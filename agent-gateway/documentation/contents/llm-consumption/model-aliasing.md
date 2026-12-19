# Model aliasing

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure global or provider-specific model aliases to reference models by user-friendly names.

Configure global or provider-specific aliases for your models to refer to your model by using user-friendly names.

{% hint style="info" %}
**Model-centric alternative**: The `AgentgatewayModel` API uses a `model` transformation to map a client-facing name to the provider’s model name. It has no `modelAliases` field. See [About models](models/about-models.md).
{% endhint %}

{% hint style="success" %}
Compare provider prefixes, exact names, wildcards, and custom names in [Choose how to expose models](about.md#choose-how-to-expose-models).
{% endhint %}

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

## Set up aliases

1.  Update your AgentgatewayBackend to add global model aliases. The following example adds two aliases, `fast` and `smart`. Each alias points to a specific model. Note that the example does not specify a default model.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend 
    metadata:
      name: openai
      namespace: agentgateway-system 
    spec:
      ai:
        provider:
          openai: {}
      policies:
        auth:
          secretRef:
            name: openai-secret
        ai: 
          modelAliases: 
            fast: gpt-5.4-nano
            smart: gpt-4-turbo      
    EOF
    ```
2.  Send a request to the OpenAI provider with the `fast` model. Verify that the request succeeds and that you also see the `gpt-5.4-nano` model in your response.

    Example output:

    ```console
    {
      "model": "gpt-5.4-nano-2026-03-17",
      "usage": {
        "prompt_tokens": 39,
    ...
    ```
3.  Repeat the request to the OpenAI provider with the `smart` model. Verify that the request succeeds and that you also see the `gpt-4-turbo` model in your response.

    Example output:

    ```console
    {
      "model": "gpt-4-turbo-2024-04-09",
      "usage": {
        "prompt_tokens": 39,
    ...
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayBackend openai -n agentgateway-system 
```

[Inference workloads](inference-workloads/)[Providers](providers.md)
