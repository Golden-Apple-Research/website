# Provider API keys

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Provide and rotate the API keys that agentgateway uses to authenticate to your LLM providers.

Provider API keys authenticate agentgateway to LLM providers such as OpenAI or Anthropic. A leaked key lets attackers run requests at your expense.

Clients can authenticate with [virtual keys](cost-controls/virtual-keys.md). The proxy replaces each virtual key with the provider key before forwarding the request. You can also apply [per-key token budgets](cost-controls/budget-and-spend-limits.md) and track usage.

Choose a method to provide the key to the proxy.

## Before you begin

[Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).

## Provide the API key

You can choose between the following options to provide an API key to agentgateway:

* [Inline](provider-api-keys.md#inline)
* [Kubernetes secret](provider-api-keys.md#api-key)
* [Passthrough token](provider-api-keys.md#passthrough)

### Inline token

Provide the token directly in the configuration for the AgentgatewayBackend. This option is the least secure. Only use this option for quick tests such as trying out AI Gateway.

1.  Get the token from your LLM provider, such as an API key to OpenAI.

    ```sh
    export TOKEN=<your-ai-provider-token>
    ```
2.  Provide the token inline in the AgentgatewayBackend configuration.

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
            #optionally pin the model or other OpenAI settings
            #model: gpt-5.4-nano
      policies:
        auth:
          key: $TOKEN
        ai:
          routes:
            "/v1/responses": "Responses"
            "/v1/chat/completions": "Completions"
            "/v1/models": "Models"
            "*": "Passthrough"
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API reference](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#aibackend).

    | Setting              | Description                                                                              |
    | -------------------- | ---------------------------------------------------------------------------------------- |
    | `ai.provider.openai` | Define the OpenAI provider.                                                              |
    | `openai.model`       | The OpenAI model to use, such as `gpt-5.4-nano`.                                         |
    | `policies.auth`      | Configure the authentication token for the OpenAI API. The example uses an inline token. |
3.  Create an HTTPRoute resource that routes incoming traffic to the AgentgatewayBackend. The following example sets up a route on the `/openai` path to the AgentgatewayBackend that you previously created. The `URLRewrite` filter rewrites the path from `/openai` to the path of the API in the LLM provider that you want to use, `/v1/chat/completions`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: openai
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /openai
        filters:
        - type: URLRewrite
          urlRewrite:
            path:
              type: ReplacePrefixMatch
              replacePrefixMatch: /v1/chat/completions
        backendRefs:
        - name: openai
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
    EOF
    ```
4.  Send a request to the LLM provider API. Verify that the request succeeds and that you get back a response from the chat completion API. If you did not pin a model in the AgentgatewayBackend, include the model in the request.

    Example output:

    ```json
    {
      "id": "chatcmpl-AEHYs2B0XUlEioCduH1meERmMwBGF",
      "object": "chat.completion",
      "created": 1727967462,
      "model": "gpt-5.4-nano-2026-03-17",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "In the world of code, a method elegant and rare,\nKnown as recursion, a loop beyond compare.\nLike a mirror reflecting its own reflection,\nIt calls upon itself with deep introspection.\n\nA function that calls itself with artful grace,\nDividing a problem into a smaller space.\nLike a nesting doll, layers deep and profound,\nIt solves complex tasks, looping around.\n\nWith each recursive call, a step is taken,\nTowards solving the problem, not forsaken.\nA dance of self-replication, a mesmerizing sight,\nUnraveling complexity with power and might.\n\nBut beware of infinite loops, a perilous dance,\nWithout a base case, it’s a risky chance.\nFor recursion is a waltz with a delicate balance,\nInfinite beauty, yet a risky dalliance.\n\nSo embrace the concept, in programming’s domain,\nLet recursion guide you, like a poetic refrain.\nA magical loop, a recursive song,\nIn the symphony of code, where brilliance belongs.",
            "refusal": null
          },
          "logprobs": null,
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 39,
        "completion_tokens": 200,
        "total_tokens": 239,
        "prompt_tokens_details": {
          "cached_tokens": 0
        },
        "completion_tokens_details": {
          "reasoning_tokens": 0
        }
      },
      "system_fingerprint": null
    }
    ```

### API key in a secret

Store the API key in a Kubernetes secret. Then, refer to the secret in the AgentgatewayBackend configuration. This option is more secure than an inline token, because the API key is encoded and you can restrict access to secrets through RBAC rules. Like the inline option, the API key and secret are fairly simple to create and set up. You might use this option in proofs of concept, controlled development and staging environments, or well-controlled prod environments that use secrets.

1. <a href="https://platform.openai.com/api-keys" target="_blank">Create an API key to access the OpenAI API</a>. If you use another AI provider, create an API key for that provider’s AI instead, and be sure to modify the example commands in these tutorials to use your provider’s AI API instead.
2.  Save the API key in an environment variable.

    ```sh
    export OPENAI_API_KEY=<insert your API key>
    ```
3.  Create a Kubernetes secret to store your AI API key.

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
4.  Create an AgentgatewayBackend resource to configure an LLM provider that references the AI API key secret.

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
          openai:
            model: gpt-5.4-nano  # Optional: specify default model
         # host: api.openai.com  # Optional: custom host if needed
         # port: 443  # Optional: custom port
      policies:
        auth:
          secretRef:
            name: openai-secret
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API reference](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#aibackend).

    | Setting              | Description                                                                                                      |
    | -------------------- | ---------------------------------------------------------------------------------------------------------------- |
    | `ai.provider.openai` | Define the OpenAI provider.                                                                                      |
    | `openai.model`       | The OpenAI model to use, such as `gpt-5.4-nano`.                                                                 |
    | `policies.auth`      | Configure the authentication token for OpenAI API. The example refers to the secret that you previously created. |
5.  Create an HTTPRoute resource that routes incoming traffic to the AgentgatewayBackend. The following example sets up a route on the `/openai` path to the AgentgatewayBackend that you previously created.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: openai
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /openai
        backendRefs:
        - name: openai
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
    EOF
    ```
6.  Send a request to the LLM provider API. Verify that the request succeeds and that you get back a response from the chat completion API. If you did not pin a model in the AgentgatewayBackend, include the model in the request.

    Example output:

    ```json
    {
      "id": "chatcmpl-AEHYs2B0XUlEioCduH1meERmMwBGF",
      "object": "chat.completion",
      "created": 1727967462,
      "model": "gpt-5.4-nano-2026-03-17",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "In the world of code, a method elegant and rare,\nKnown as recursion, a loop beyond compare.\nLike a mirror reflecting its own reflection,\nIt calls upon itself with deep introspection.\n\nA function that calls itself with artful grace,\nDividing a problem into a smaller space.\nLike a nesting doll, layers deep and profound,\nIt solves complex tasks, looping around.\n\nWith each recursive call, a step is taken,\nTowards solving the problem, not forsaken.\nA dance of self-replication, a mesmerizing sight,\nUnraveling complexity with power and might.\n\nBut beware of infinite loops, a perilous dance,\nWithout a base case, it’s a risky chance.\nFor recursion is a waltz with a delicate balance,\nInfinite beauty, yet a risky dalliance.\n\nSo embrace the concept, in programming’s domain,\nLet recursion guide you, like a poetic refrain.\nA magical loop, a recursive song,\nIn the symphony of code, where brilliance belongs.",
            "refusal": null
          },
          "logprobs": null,
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 39,
        "completion_tokens": 200,
        "total_tokens": 239,
        "prompt_tokens_details": {
          "cached_tokens": 0
        },
        "completion_tokens_details": {
          "reasoning_tokens": 0
        }
      },
      "system_fingerprint": null
    }
    ```

To replace the key later, see [Rotate a provider key](provider-api-keys.md#rotate).

### Passthrough token

Pass through an existing token directly from the client or a successful OpenID Connect (OIDC) connect flow before the request is sent to the AgentgatewayBackend. This option is useful for environments where you set up federated identity for backend clients so that they are already authenticated to the LLM providers that you create AgentgatewayBackends for. Currently, the request must place the token in the `Authorization` header.

1. Make sure that your client is set up as follows:
   * The client that sends a request to the AgentgatewayBackend can authenticate to the LLM provider, such as through an OIDC flow or API key.
   * The authenticated token or API key is sent in requests to the AgentgatewayBackend in an `Authorization` header.
2.  Configure the AgentgatewayBackend to use passthrough auth.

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
          openai:
            model: gpt-5.4-nano 
      policies:
        auth:
          passthrough: {}
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API reference](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#aibackend).

    | Setting              | Description                                                                                     |
    | -------------------- | ----------------------------------------------------------------------------------------------- |
    | `ai.provider.openai` | Define the OpenAI provider.                                                                     |
    | `openai.model`       | The OpenAI model to use, such as `gpt-5.4-nano`.                                                |
    | `policies.auth`      | Configure the authentication token for OpenAI API. The example uses passthrough authentication. |
3.  Create an HTTPRoute resource that routes incoming traffic to the AgentgatewayBackend. The following example sets up a route on the `/openai` path to the AgentgatewayBackend that you previously created.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: openai
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /openai
        backendRefs:
        - name: openai
          namespace: agentgateway-system
          group: agentgateway.dev
          kind: AgentgatewayBackend
    EOF
    ```
4.  Trigger your authenticated client to send a request to the AgentgatewayBackend, and verify that you get back a successful response. For example, you might instruct your client to send a curl request through the AI Gateway. Note that the request includes the `Authorization` header, which is required for passthrough authentication. If you did not pin a model in the AgentgatewayBackend, include the model in the request.

    Example output:

    ```json
    {
      "id": "chatcmpl-AEHYs2B0XUlEioCduH1meERmMwBGF",
      "object": "chat.completion",
      "created": 1727967462,
      "model": "gpt-5.4-nano-2026-03-17",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "In the world of code, a method elegant and rare,\nKnown as recursion, a loop beyond compare.\nLike a mirror reflecting its own reflection,\nIt calls upon itself with deep introspection.\n\nA function that calls itself with artful grace,\nDividing a problem into a smaller space.\nLike a nesting doll, layers deep and profound,\nIt solves complex tasks, looping around.\n\nWith each recursive call, a step is taken,\nTowards solving the problem, not forsaken.\nA dance of self-replication, a mesmerizing sight,\nUnraveling complexity with power and might.\n\nBut beware of infinite loops, a perilous dance,\nWithout a base case, it’s a risky chance.\nFor recursion is a waltz with a delicate balance,\nInfinite beauty, yet a risky dalliance.\n\nSo embrace the concept, in programming’s domain,\nLet recursion guide you, like a poetic refrain.\nA magical loop, a recursive song,\nIn the symphony of code, where brilliance belongs.",
            "refusal": null
          },
          "logprobs": null,
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 39,
        "completion_tokens": 200,
        "total_tokens": 239,
        "prompt_tokens_details": {
          "cached_tokens": 0
        },
        "completion_tokens_details": {
          "reasoning_tokens": 0
        }
      },
      "system_fingerprint": null
    }
    ```

## Rotate a provider key

Rotate provider keys regularly, when your provider requires it, or after a suspected leak. For keys stored in Kubernetes Secrets, update the Secret in the cluster. Clients that use [virtual keys](cost-controls/virtual-keys.md) need no configuration changes.

1. Create a new API key in the console of your LLM provider. Keep the old key active for now.
2.  Save the new key in an environment variable.

    ```sh
    export NEW_OPENAI_API_KEY=<insert your new API key>
    ```
3.  Update the secret that the AgentgatewayBackend references. The proxy picks up the new key without a restart.

    ```sh
    kubectl create secret generic openai-secret -n agentgateway-system \
      --from-literal=Authorization="$NEW_OPENAI_API_KEY" \
      --dry-run=client -o yaml | kubectl apply -f -
    ```
4.  Send a request through the proxy, and verify that it succeeds with the new key.

    Example output:

    ```json
    {
      "choices": [{
        "message": {
          "role": "assistant",
          "content": "Hello! How can I help you today?"
        }
      }]
    }
    ```
5. Revoke the old key in the console of your LLM provider.

If you provide the key inline instead, update the `policies.auth.key` field of the AgentgatewayBackend.

## Next steps

[Virtual keysProtect provider keys and add optional budgets and usage tracking](cost-controls/virtual-keys.md)

[Providers](providers.md)[Cost controls](cost-controls/)
