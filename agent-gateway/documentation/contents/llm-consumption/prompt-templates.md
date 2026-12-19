# Prompt templates

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Use static and dynamic prompt templates to customize LLM requests.

Use prompt templates to inject dynamic context, user identity, or other runtime information into your LLM prompts. Agentgateway supports both static template patterns (prepend/append) and dynamic variable-based templating using CEL expressions.

## About prompt templates

Prompt templates allow you to standardize prompts across your organization with consistent instructions, inject dynamic context such as user identity or JWT claims, customize behavior per user, and add metadata like request IDs for tracking.

Unlike simple `{{variable}}` substitution systems, agentgateway uses <a href="https://agentgateway.dev/docs/standalone/latest/reference/cel/" target="_blank">CEL (Common Expression Language)</a> expressions. This gives you full expression logic including conditionals, functions, and complex transformations.

## Templating approaches

Agentgateway provides two complementary approaches to prompt templating.

| Approach          | Use Case                                                        | Example                                                             |
| ----------------- | --------------------------------------------------------------- | ------------------------------------------------------------------- |
| Static templates  | Fixed prompts that apply to all requests                        | “Answer all questions in French.”                                   |
| Dynamic templates | Variable injection from JWT claims, headers, or request context | “You are assisting user `{jwt.sub}` from organization `{jwt.org}`.” |

You can use these approaches individually or combine them for maximum flexibility.

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

## Static prompt templates

Static templates use prompt enrichment to prepend or append fixed messages to every request. This is ideal for setting consistent behavior guidelines, adding organizational policies, or defining output formats.

1.  Create an AgentgatewayPolicy resource with static prompt enrichment.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: static-prompt-template
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      backend:
        ai:
          prompt:
            prepend:
            - role: system
              content: "You are a helpful customer service assistant. Always be polite and professional."
            append:
            - role: system
              content: "If you cannot answer a question, say so clearly rather than making up information."
    EOF
    ```
2.  Send a request without system prompts. The static template is automatically applied.

    The response follows the prepended and appended guidelines even though they were not in the original request.

## Dynamic prompt templates

Dynamic templates use CEL transformations to inject variables from the request context into prompts. This is ideal for personalizing prompts with user identity, adding request metadata, or applying conditional prompt modification based on headers or claims.

{% hint style="info" %}
JWT claims in transformations require JWT authentication to be configured. See the [JWT authentication guide](/broken/pages/bdb5453b2949f00e0cb146aa9c407f708b4b4c6e) for setup instructions.
{% endhint %}

### Inject user identity from headers

1.  Create an AgentgatewayPolicy resource that injects user identity from request headers.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: dynamic-prompt-template
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      traffic:
        transformation:
          request:
            body: |
              toJson(json(request.body).with(body,
                {
                  "model": body.model,
                  "messages": [{"role": "system", "content": "You are assisting user: " + default(request.headers["x-user-id"], "anonymous")}]
                    + body.messages
                }
              ))
    EOF
    ```
2.  Send a request with a user ID header.

    The request body includes a system message: `"You are assisting user: alice"`.

### Available CEL variables for templating

You can use these variables in your CEL transformation expressions.

| Variable                  | Description           | Example                                        |
| ------------------------- | --------------------- | ---------------------------------------------- |
| `request.headers["name"]` | Request header values | `request.headers["x-user-id"]`                 |
| `request.path`            | Request path          | `request.path` returns `/openai`               |
| `request.method`          | HTTP method           | `request.method` returns `POST`                |
| `jwt.sub`                 | JWT subject claim     | `jwt.sub` returns `"user123"`                  |
| `jwt.iss`                 | JWT issuer claim      | `jwt.iss` returns `"https://auth.example.com"` |
| `jwt.aud`                 | JWT audience claim    | `jwt.aud` returns `"api://myapp"`              |
| `jwt['custom-claim']`     | Custom JWT claims     | `jwt['org-id']` returns custom claim value     |

For a complete list of available variables and functions, see the <a href="https://agentgateway.dev/docs/standalone/latest/reference/cel/" target="_blank">CEL reference documentation</a>.

## Common templating patterns

### User context from JWT claims

{% hint style="warning" %}
JWT claims are not currently available in CEL transformations when using `mcpAuthentication`. This is tracked in <a href="https://github.com/agentgateway/agentgateway/issues/870" target="_blank">agentgateway issue #870</a>. Use `jwtAuthentication` in the traffic policy instead.
{% endhint %}

Inject user identity and organization from JWT claims into the prompt.

```yaml
traffic:
  transformation:
    request:
      body: |
        toJson(json(request.body).with(body,
          {
            "model": body.model,
            "messages": [
              {
                "role": "system",
                "content": "You are assisting " + jwt.sub + " from organization " + jwt['org-id'] + ". Tailor responses to their role: " + default(jwt.role, "user") + "."
              }
            ] + body.messages
          }
        ))
```

### Conditional templates based on headers

Route premium users to enhanced instructions.

```yaml
traffic:
  transformation:
    request:
      body: |
        toJson(json(request.body).with(body,
          request.headers["x-user-tier"] == "premium" ?
            {
              "model": body.model,
              "messages": [{"role": "system", "content": "Provide detailed, comprehensive answers with examples."}] + body.messages
            } :
            {
              "model": body.model,
              "messages": [{"role": "system", "content": "Provide concise, brief answers."}] + body.messages
            }
        ))
```

### Add request tracking metadata

Inject request ID and timestamp for debugging.

```yaml
traffic:
  transformation:
    request:
      body: |
        toJson(json(request.body).with(body,
          {
            "model": body.model,
            "messages": [
              {
                "role": "system",
                "content": "Request ID: " + uuid() + " | Timestamp: " + string(request.startTime)
              }
            ] + body.messages
          }
        ))
```

### Combine static and dynamic templates

Use prompt enrichment for static guidelines and transformations for dynamic context.

```yaml
# Static guidelines via prompt enrichment
backend:
  ai:
    prompt:
      prepend:
      - role: system
        content: "You are a helpful assistant. Always be polite."
      append:
      - role: system
        content: "If uncertain, say so clearly."

# Dynamic user context via transformation
traffic:
  transformation:
    request:
      body: |
        toJson(json(request.body).with(body,
          {
            "model": body.model,
            "messages": body.messages + [
              {
                "role": "system",
                "content": "User context: " + default(request.headers["x-user-id"], "anonymous")
              }
            ]
          }
        ))
```

This applies both static prompts (prepend/append) and dynamic user context (from headers).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy static-prompt-template dynamic-prompt-template -n agentgateway-system
```

## Next steps

* Learn about <a href="https://agentgateway.dev/docs/standalone/latest/reference/cel/" target="_blank">CEL expressions</a> for advanced templating.
* Explore [transformations](../traffic-management/transformations/) for request/response modification.
* Set up [JWT authentication](/broken/pages/bdb5453b2949f00e0cb146aa9c407f708b4b4c6e) to use JWT claims in templates.

[Prompt enrichment](prompt-enrichment.md)[Request transformations](request-transformations.md)
