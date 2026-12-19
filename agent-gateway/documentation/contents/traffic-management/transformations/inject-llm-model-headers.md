# Inject LLM model headers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Detect model fallback by injecting the requested and actual LLM model names as response headers using llm.requestModel and llm.responseModel CEL variables.

Use LLM request transformations to dynamically compute and set fields in LLM requests using Common Expression Language (CEL)**CEL (Common Expression Language)**&#x41; simple expression language used throughout agentgateway to enable flexible configuration. CEL expressions can access request context, JWT claims, and other variables to make dynamic decisions. expressions. Transformations let you enforce policies such as capping token usage or conditionally modifying request parameters, without changing client code.

To learn more about CEL, see the following resources:

* [CEL expression reference](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0)
* <a href="https://cel.dev/tutorials/cel-get-started-tutorial" target="_blank">cel.dev tutorial</a>

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

## Configure LLM request transformations

1.  Create an AgentgatewayPolicy resource to apply an LLM request transformation. The following example limits `max_completion_tokens` to no more than 10. If the client requests less than 10 tokens, this number is applied. If the client requests more than 10 tokens, the maximum number of 10 is applied.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: cap-max-tokens
      namespace: agentgateway-system
      labels:
        app: agentgateway
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      backend:
        ai:
          transformations:
          - field: max_completion_tokens
            expression: "min(llmRequest.max_completion_tokens, 10)"
    EOF
    ```

    | Setting                      | Description                                                                                                                                                                                                                                                                                               |
    | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `backend.ai.transformations` | A list of LLM request field transformations.                                                                                                                                                                                                                                                              |
    | `field`                      | The name of the LLM request field to set. Maximum 256 characters. When the client sends the model in the URL path, such as in a native Bedrock, Vertex AI, or Gemini request, a transformation that sets `model` rewrites the model ID in the path instead of adding a `model` field to the request body. |
    | `expression`                 | A CEL expression that computes the value for the field. Use the `llmRequest` variable to access the original LLM request body. Maximum 16,384 characters.                                                                                                                                                 |

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>You can specify up to 64 transformations per policy. Transformations take priority over <code>overrides</code> for the same field. If an expression fails to evaluate, the field is silently removed from the request.</p><p>Thinking budget fields, such as <code>reasoning_effort</code> and <code>thinking_budget_tokens</code> can also be set or capped by using transformations. This way, operators can enforce reasoning limits centrally without requiring client changes. For example, use <code>"field": "reasoning_effort"</code> with the expression <code>"medium"</code> to cap all requests to medium reasoning efforts regardless of what the client sends.</p></div>
2.  Verify that the AgentgatewayPolicy is accepted.

    ```sh
    kubectl get AgentgatewayPolicy cap-max-tokens -n agentgateway-system -o jsonpath='{.status.ancestors[0].conditions[?(@.type=="Accepted")].status}'
    ```
3.  Send a request with `max_completion_tokens` set to a value greater than 10. The transformation limits it to 10 before the request reaches the LLM provider. Verify that the `completion_tokens` value in the response is 10 or fewer and the `finish_reason` is set to `length`.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>Some older OpenAI models use <code>max_tokens</code> instead of <code>max_completion_tokens</code>. If the transformation does not appear to take effect, check the model’s API documentation for the correct field name and update the transformation’s <code>field</code> value accordingly.</p></div>

    Example output:

    ```console
    {
      "model": "gpt-5.4-nano-2026-03-17",
      "usage": {
        "prompt_tokens": 12,
        "completion_tokens": 10,
        "total_tokens": 22,
        "completion_tokens_details": {
          "reasoning_tokens": 0,
          "audio_tokens": 0,
          "accepted_prediction_tokens": 0,
          "rejected_prediction_tokens": 0
        },
        "prompt_tokens_details": {
          "cached_tokens": 0,
          "audio_tokens": 0
        }
      },
      "choices": [
        {
          "message": {
            "content": "Once upon a time, in a small village nestled",
            "role": "assistant",
            "refusal": null,
            "annotations": []
          },
          "index": 0,
          "logprobs": null,
          "finish_reason": "length"
        }
      ],
      ...
    }
    ```

## Transform requests after provider conversion

The `transformations` field runs before agentgateway converts the request into the format that the provider expects. To write one, you must know how the conversion works, and you cannot change a field that the conversion itself adds.

The `finalTransformations` field runs after the conversion instead. You only need to know the shape of the target API.

The difference shows in the field names. When a client sends `max_tokens` to an OpenAI provider, the conversion renames the field to `max_completion_tokens`, so the provider receives the following request body.

```json
{
  "model": "gpt-4",
  "max_completion_tokens": 5000,
  "messages": [{"role": "user", "content": "Tell me a short story"}]
}
```

A `transformations` entry must target `max_tokens`, the name that the client sent. A `finalTransformations` entry must target `max_completion_tokens`, the name that the provider receives.

1.  Create an AgentgatewayPolicy resource that caps the converted field and removes a field from the provider request. The `min()` expression caps `max_completion_tokens` at 10. The `fail("remove")` expression always fails to evaluate, which deletes `reasoning_effort` from the request.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: cap-converted-tokens
      namespace: agentgateway-system
      labels:
        app: agentgateway
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      backend:
        ai:
          finalTransformations:
          - field: max_completion_tokens
            expression: "min(llmRequest.max_completion_tokens, 10)"
          - field: reasoning_effort
            expression: 'fail("remove")'
    EOF
    ```

    | Setting                           | Description                                                                                                                                                                     |
    | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `backend.ai.finalTransformations` | A list of transformations that apply to the converted provider request. You can specify up to 64 entries per policy. Entries take priority over `overrides` for the same field. |
    | `field`                           | The name of the field to set in the converted request. Maximum 256 characters.                                                                                                  |
    | `expression`                      | A CEL expression that computes the value for the field. Maximum 16,384 characters.                                                                                              |

    <div data-gb-custom-block data-tag="hint" data-style="warning" class="hint hint-warning"><p>In a <code>finalTransformations</code> expression, <code>llmRequest</code> is the <strong>converted</strong> request body, not the request that the client sent. An expression that reads a field which the converted body does not have, such as <code>llmRequest.max_tokens</code> for an OpenAI provider, fails to evaluate. A failed expression removes the target field, so a mistyped field name silently deletes the field that you meant to set. For more information about <code>fail()</code>, see <a href="validate-and-set-request-body-defaults.md">Validate and set request body defaults</a>.</p></div>
2.  Verify that the AgentgatewayPolicy is accepted.

    ```sh
    kubectl get AgentgatewayPolicy cap-converted-tokens -n agentgateway-system -o jsonpath='{.status.ancestors[0].conditions[?(@.type=="Accepted")].status}'
    ```
3.  Send a request that sets `max_tokens` and `reasoning_effort`. The conversion renames `max_tokens` to `max_completion_tokens`, and the transformation then caps that field at 10 and drops `reasoning_effort`. Verify that the `completion_tokens` value in the response is 10 or fewer and the `finish_reason` is set to `length`.

    Example output:

    ```console
    {
      "model": "gpt-5.4-nano-2026-03-17",
      "usage": {
        "prompt_tokens": 12,
        "completion_tokens": 10,
        "total_tokens": 22
      },
      "choices": [
        {
          "message": {
            "content": "Once upon a time, in a small village nestled",
            "role": "assistant"
          },
          "index": 0,
          "finish_reason": "length"
        }
      ],
      ...
    }
    ```

## Inject LLM model information as response headers

Use [CEL expressions](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0) to inject LLM model information as response headers. This strategy is useful for detecting silent fallbacks, where a request is redirected to a different model without the client being notified. However, this setup might not be suitable for streaming responses.

### Inject model headers from request and response bodies

Parse the `model` field from the incoming request body and the upstream response body using `json()`, then inject them as response headers. This configuration lets you compare which model was requested against which model actually responded.

* `json(request.body).model`: Reads the `model` field from the incoming request body.
* `json(response.body).model`: Reads the `model` field from the upstream response body.

{% hint style="warning" %}
`json(response.body)` requires buffering and parsing the entire upstream response body before the transformation can run. On routes that can return streaming (SSE) responses, such as chat completions sent with `stream: true`, this buffering prevents the gateway from flushing response chunks to the client as they arrive. In practice, an incremental, token-by-token stream can turn into a single delayed burst delivered all at once.

On a streamed response, a response header cannot carry the model that served the request because the headers are sent before the model is known. Avoid parsing `response.body` on streaming routes. Instead, scope this policy to non-streaming routes only, or record the served model in the access log.
{% endhint %}

On streamed responses, response transformations can read request-side LLM [CEL context variables](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0) such as `llm.provider`, `llm.requestModel`, and `llm.streaming`. To return the model that the client requested in a response header, use `llm.requestModel`. Response-derived fields such as `llm.responseModel` are not set.

1.  Create a AgentgatewayPolicy resource that targets the OpenAI provider’s HTTPRoute and injects the model fields as response headers.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: llm-model-headers
      namespace: agentgateway-system
      labels:
        app: agentgateway
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      traffic:
        transformation:
          response:
            set:
            - name: x-requested-model
              value: 'string(json(request.body).model)'
            - name: x-actual-model
              value: 'string(json(response.body).model)'
    EOF
    ```
2.  Send a chat completion request through the gateway and inspect the response headers.

    Example output:

    ```console
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < content-type: application/json
    content-type: application/json
    < x-requested-model: gpt-5.4-nano
    x-requested-model: gpt-5.4-nano
    < x-actual-model: gpt-5.4-nano-2026-03-17
    x-actual-model: gpt-5.4-nano-2026-03-17
    ...
    ```

    Actual model values might differ slightly from the requested model, even if the same model is used. Some responses might include a unique identifier as part of the model name. In these circumstances, you might use the `contains()` function to verify.

    When a fallback model handles the request, `x-actual-model` differs from `x-requested-model`:

    ```console
    < x-requested-model: gpt-4o
    x-requested-model: gpt-4o
    < x-actual-model: gpt-4o-mini
    x-actual-model: gpt-4o-mini
    ```

### Detect fallback with the llm context variables

When the agentgateway proxy routes to an AI backend, the `llm` CEL context provides first-class variables that are parsed directly from the LLM protocol layer rather than from raw body strings:

* `llm.requestModel`: The model name from the original request.
* `llm.responseModel`: The model name the upstream LLM provider reported in the response.

Use the [`metadata`](templating-language.md#pre-compute-values-with-metadata) context variable to pre-compute LLM model data, and the `default()` function in the `set` expressions to fall back to parsing the raw body if the metadata context variable is unavailable. This approach computes each value once and keeps the `x-model-fallback` comparison readable.

1.  Delete the `llm-model-headers` policy from the previous section. Both policies set the same response headers on the same HTTPRoute.

    ```sh
    kubectl delete AgentgatewayPolicy llm-model-headers -n agentgateway-system --ignore-not-found
    ```
2.  Create a AgentgatewayPolicy resource that pre-computes the model values with `metadata` and injects them as response headers.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: llm-context-vars
      namespace: agentgateway-system
      labels:
        app: agentgateway
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      traffic:
        transformation:
          response:
            metadata:
              requestedModel: 'llm.requestModel'
              actualModel: 'llm.responseModel'
            set:
            - name: x-requested-model
              value: 'default(metadata.requestedModel, string(json(request.body).model))'
            - name: x-actual-model
              value: 'default(metadata.actualModel, string(json(response.body).model))'
            - name: x-model-fallback
              value: 'default(metadata.requestedModel, string(json(request.body).model)) != default(metadata.actualModel, string(json(response.body).model)) ? "true" : "false"'
    EOF
    ```

    The `metadata` field pre-computes the `llm` context values once. The `default()` fallback in each `set` expression ensures the header is still populated even if the `llm` context variable is unavailable.
3.  Send a chat completion request through the gateway and inspect the response headers.

    Example output:

    ```console
    < x-requested-model: gpt-5.4-nano
    x-requested-model: gpt-5.4-nano
    < x-actual-model: gpt-5.4-nano-2026-03-17
    x-actual-model: gpt-5.4-nano-2026-03-17
    < x-model-fallback: true
    x-model-fallback: true
    ...
    ```

    In this example, `x-model-fallback` is `true` even though no fallback occurred. The header compares the exact model strings, and the provider answers a request for `gpt-5.4-nano` with a versioned model name, `gpt-5.4-nano-2026-03-17`.

## Cleanup

You can remove the resources that you created in this guide.

```shell
kubectl delete AgentgatewayPolicy cap-max-tokens -n agentgateway-system --ignore-not-found
kubectl delete AgentgatewayPolicy llm-model-headers -n agentgateway-system --ignore-not-found
kubectl delete AgentgatewayPolicy llm-context-vars -n agentgateway-system --ignore-not-found
```

```shell
kubectl delete AgentgatewayPolicy cap-converted-tokens -n agentgateway-system --ignore-not-found
```

[Promote query parameters to request headers](promote-query-parameters-to-request-headers.md)[Remove headers](remove-headers.md)
