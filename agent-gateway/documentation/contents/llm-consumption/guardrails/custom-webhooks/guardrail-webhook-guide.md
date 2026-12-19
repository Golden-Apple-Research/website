# Guardrail webhook guide

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Use the Guardrail Webhook API to set up your own custom guardrail controls.

Use the Guardrail Webhook API to set up your own custom guardrail controls for agentgateway.

## About guardrails

Guardrails provide content safety and PII detection. They are control mechanisms that help ensure safe, consistent, and compliant interactions with large language models (LLMs) by validating both input and output content.

### Benefits of guardrails

Because LLMs generate text based on probability calculations and training data that is outside your control and business context, their responses can vary widely. LLMs might hallucinate, generate harmful or unhelpful content, leak sensitive data, or otherwise return unexpected responses that are not aligned with your organization’s standards.

Guardrails mitigate such risks by letting you take action on:

* Input, or the content before sending requests to the LLM.
* Output, or the content before delivering responses to the user.

For example, a guardrail might:

* Scan input and mask sensitive data patterns before they reach the LLM, such as employee IDs or other personally identifiable information (PII).
* Verify that LLM responses follow a required JSON structure before returning them to users.

By applying guardrails to both input and output, you can:

* Reject or mask harmful or unhelpful content.
* Enforce desired formats, content boundaries, and safety rules.
* Comply with regulatory requirements, industry standards, internal policies, style guides, and more.

### Support for guardrails

Agentgateway includes built-in [prompt guards](../) to reject, mask, or pass prompt data through a moderation endpoint.

However, you might want to bring your own guardrails for situations such as:

* Small language models (SMLs) that do not have a moderation endpoint but that you want to use to sanitize input or output.
* Advanced guards and moderation rules that are not part of agentgateway or the LLM provider’s moderation endpoint.
* Full control over safety and compliance logic.
* Centralized enforcement across multiple models and providers.
* The ability to update your policies without redeploying the gateway proxy or models.
* Extra logging and auditing capabilities that are built into your own guardrail implementation.

To support such advanced scenarios, agentgateway includes a Guardrail Webhook API that you can use to bring your own guardrails. This way, your webhook server can integrate with agentgateway to process requests synchronously before they reach the LLM and responses before they return to the user. This architecture allows for flexible integration with your existing security and compliance tools.

### Example diagram

The following diagram shows a simple sequence of how the Guardrail Webhook API lets your webhook server integrate with agentgateway to process LLM requests and responses.

```
    sequenceDiagram
    participant Client
    participant Gateway as Agentgateway
    participant Webhook as Guardrail Webhook
    participant LLM

    Client->>Gateway: Send prompt
    Gateway->>Webhook: Pre-request guardrail check
    Webhook-->>Gateway: Allow/Modify/Reject
    
    alt Request Allowed
        Gateway->>LLM: Forward prompt
        LLM-->>Gateway: Generate response
        Gateway->>Webhook: Post-response guardrail check
        Webhook-->>Gateway: Allow/Modify/Reject
        Gateway-->>Client: Return response
    else Request Rejected
        Webhook-->>Gateway: Return rejection
        Gateway-->>Client: Forward rejection
    end
  
```

1. The client sends a request to the LLM.
2. Agentgateway receives the request and passes it to the webhook server for a pre-request guardrail check.
3. If the request is allowed, agentgateway forwards the request to the LLM. The LLM generates a response that the webhook server can modify before agentgateway returns the response to the client.
4. If the request is rejected by the Guardrail Webhook, agentgateway forwards the rejection to the client.

### Considerations for using guardrails

When implementing a guardrail webhook server, consider the following performance, implementation, and operational factors.

* **Performance impact**: Each guardrail check adds latency to the request-response cycle. Plan accordingly, such as deploying the webhook server close to the gateway proxy to minimize latency and implementing resiliency best practices such as timeouts and horizontal scaling.
* **Implementation challenges**: Your webhook server must handle requests synchronously and respond quickly to avoid user experience degradation. The requests might be streaming or non-streaming.
* **Operational responsibilities**: You are responsible for developing, integrating, and operating your own guardrail webhook server.

### Webhook response actions

The webhook returns an `action` object whose fields determine how agentgateway handles the content.

| Action | Fields in the `action` object                                                                     | Result                                                       |
| ------ | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Pass   | Empty object or `reason` only.                                                                    | The content continues unchanged.                             |
| Mask   | `body` and an optional `reason`. `body` contains masked request `messages` or response `choices`. | Agentgateway replaces the content with the masked version.   |
| Reject | `status_code`, `body`, and an optional `reason`.                                                  | Agentgateway returns the status code and body to the client. |

Extra fields in a pass action, such as a score, cause a webhook error. For mask actions, message fields other than `role` and `content` also cause an error.

For request guards, a `Mask` action patches editable text in the original request when the reply returns the same number of messages in the same role order. Tool calls, tool call IDs, images, `name`, and metadata such as `cache_control` stay in the request. If the mask adds a message, drops a message, or changes a message role, the proxy rebuilds the request from the webhook reply. The rebuild removes non-text content that the reply does not include.

Do not return an empty string for a masked message. Some provider APIs reject empty text blocks. If you need to remove a message’s text, return a placeholder such as `<removed by guardrail>`.

The webhook receives all text in a message as one string. If a mask changes text split around an image or another non-text part, the proxy keeps the non-text part and writes the full masked text into the last editable text block.

Return extra metadata outside the `action` object, where agentgateway ignores it.

The guard’s `failureMode` determines how agentgateway handles webhook errors:

* With the default, `FailClosed`, agentgateway rejects the request with a `503` status code and the body `failed to process LLM request`. For a response guard, the body is `failed to process LLM response`.
* With `failureMode: FailOpen`, agentgateway forwards the content unchanged.

For a streamed response, `FailClosed` ends the stream with an error event that contains `Content blocked by guardrail policy` instead of returning a `503` status code. `FailOpen` lets the stream continue.

The proxy log explains the error. For example:

```console
warn	llm	failed to call prompt guard webhook: data did not match any variant of untagged enum RequestAction at line 1 column 51
```

### Optimize guardrail webhook performance

To optimize guardrail webhook performance, you can update the AgentgatewayParameters for agentgateway with the following settings.

* `GUARDRAIL_WEBHOOK_MAX_CONNECTIONS`: The maximum number of concurrent connections that the gateway can open to the webhook server. A value of `0` means no limit. The default value is `100`. Higher values allow for greater concurrency, which is good for high-throughput systems, such as when many user requests trigger requests to the webhook server. Lower values help reduce resource usage and the risk of overwhelming the webhook server.
* `GUARDRAIL_WEBHOOK_KEEPALIVE_SECONDS`: The number of seconds to keep an idle connection alive. The default value is `300`. Higher values help avoid delays to setup and teardown connections when requests are intermittent. Lower values help free up unused connections faster, which can help if the webhook server does not handle idle connections well.

Example configuration file:

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agw-override
  namespace: agentgateway-system
spec:
  env:
  - name: GUARDRAIL_WEBHOOK_MAX_CONNECTIONS
    value: "50"
  - name: GUARDRAIL_WEBHOOK_KEEPALIVE_SECONDS
    value: "60"
EOF
```

### More information

* [Example scenario](guardrail-webhook-guide.md#example-scenario) of a simple Python webhook server that integrates with the Guardrail Webhook API.
* [Guardrail Webhook API reference docs](webhook-api-reference.md).

## Example scenario

To learn how to implement your own guardrail webhook server, you can use the following sample Python webhook server. For the source code, see the <a href="https://github.com/solo-io/gloo-gateway-use-cases/tree/main/ai-guardrail-webhook-server" target="_blank">GitHub repository</a>.

The webhook server is configured to take the following actions:

* If the content has the word `block`, the request is rejected with a 403 Forbidden response.
* If the response has the word `mask`, the gateway transforms the word `mask` to asterisks (`****`) in the body with a 200 response.

{% hint style="warning" %}
The following example uses a sample app for demonstration purposes only. You can use the app to try out the feature and to help design your own app. The app is not intended for production use and might not have updated dependencies or security patches.
{% endhint %}

### Before you begin

1. Set up an [agentgateway proxy](../../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

### Step 1: Deploy the webhook server to your cluster

1.  Deploy the webhook server. The example includes a Deployment based on the `gcr.io/solo-public/docs/ai-guardrail-webhook:latest` image and Service of type LoadBalancer that listens for incoming requests on port 8000. If the image does not work for your environment, you can build your own from the sample code in the <a href="https://github.com/solo-io/gloo-gateway-use-cases/tree/main/ai-guardrail-webhook-server" target="_blank">GitHub repository</a>.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: ai-guardrail-webhook
      namespace: agentgateway-system
      labels:
        app: ai-guardrail
    spec:
      replicas: 2
      selector:
        matchLabels:
          app: ai-guardrail-webhook
      template:
        metadata:
          labels:
            app: ai-guardrail-webhook
        spec:
          containers:
          - name: webhook
            image: gcr.io/solo-public/docs/ai-guardrail-webhook:latest
            ports:
            - containerPort: 8000
            resources:
              requests:
                memory: "128Mi"
                cpu: "100m"
              limits:
                memory: "256Mi"
                cpu: "200m"
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: ai-guardrail-webhook
      namespace: agentgateway-system
      labels:
        app: ai-guardrail
    spec:
      selector:
        app: ai-guardrail-webhook
      ports:
      - port: 8000
        targetPort: 8000
      type: LoadBalancer
    EOF
    ```
2.  Verify that the webhook server is running.

    ```sh
    kubectl get deploy,svc -n agentgateway-system -l app=ai-guardrail
    ```

    Example output:

    ```
    NAME                                   READY   UP-TO-DATE   AVAILABLE   AGE
    deployment.apps/ai-guardrail-webhook   2/2     2            2           88s

    NAME                           TYPE           CLUSTER-IP       EXTERNAL-IP                                 PORT(S)          AGE
    service/ai-guardrail-webhook   LoadBalancer   172.xx.xxx.xx    <external-ip>.us-east-2.elb.amazonaws.com   8000:30752/TCP   88s
    ```
3. Save the address of the webhook server in an environment variable.

### Step 2: Configure the gateway proxy to use the webhook server

Configure an AgentgatewayPolicy to use the webhook server for prompt guarding.

```yaml
kubectl apply -f - <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: openai-prompt-guard
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: openai
  backend:
    ai:
      promptGuard:
        request:
        - webhook:
            backendRef: 
              kind: Service
              name: ai-guardrail-webhook
              port: 8000
        response:
        - webhook:
            backendRef: 
              kind: Service
              name: ai-guardrail-webhook
              port: 8000
EOF
```

Review the following table to understand this configuration. For more prompt guard options such as custom responses, see the AgentgatewayPolicy API docs for AI.

| Setting                  | Description                                                                                                                                               |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `targetRefs`             | The HTTPRoute that you want to apply the guardrail to. This example uses the `openai` HTTPRoute that you created before you began.                        |
| `backend.ai.promptGuard` | The AI prompt guarding configuration that you want to set up. In this example, you configure the webhook server for both request and response guardrails. |
| `webhook.backendRef`     | The reference to the webhook server service. The example webhook server is configured to use port 8000.                                                   |

By default, agentgateway calls `POST /request` and `POST /response` on the webhook target.

#### Optional: Configure the webhook timeout

The `webhook` field takes no timeout of its own, so the webhook call has no response deadline unless you set one. Because the webhook server is a backend like any other, you set the deadline on a separate AgentgatewayPolicy that targets the webhook Service.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: guardrail-webhook-timeout
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: ""
    kind: Service
    name: ai-guardrail-webhook
  backend:
    http:
      requestTimeout: 5s
EOF
```

| Setting                       | Description                                                                                                           |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `targetRefs`                  | The webhook Service that you want the deadline to apply to. Create this policy in the same namespace as that Service. |
| `backend.http.requestTimeout` | Maximum time to receive the complete response from the webhook server. The value must be at least `1ms`.              |

When this deadline expires, the webhook counts as unavailable, and the `failureMode` field on the `webhook` block decides what happens to the LLM request. The default is `FailClosed`, which rejects the request. Set `FailOpen` to let the request continue instead. For more information about connection and response deadlines, see [Backend timeouts](../../../resiliency/timeouts/backend-timeouts.md).

#### Optional: Call the webhook over TLS

If your webhook server accepts only HTTPS, reference the webhook server through an AgentgatewayBackend instead of the Service. For example, your webhook server might use a certificate that your organization’s private CA issued. The AgentgatewayBackend sets the TLS options, including the CA certificate that verifies the webhook server.

The following example assumes that the webhook server serves HTTPS on port 8443. The server certificate is issued for `ai-guardrail-webhook.agentgateway-system.svc.cluster.local` and signed by the CA in the `ca.crt` file. The sample webhook server in this guide serves plain HTTP only, so this section needs your own HTTPS webhook server. Because the policy in this section replaces the policy from Step 2, complete [Step 3](guardrail-webhook-guide.md#test-webhook-server) before you try this section.

1.  Store the CA certificate in a ConfigMap, under the `ca.crt` key.

    ```sh
    kubectl create configmap ai-guardrail-webhook-ca --from-file=ca.crt=ca.crt -n agentgateway-system
    ```
2.  Create an AgentgatewayBackend for the HTTPS port of the webhook server.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: ai-guardrail-webhook-tls
      namespace: agentgateway-system
    spec:
      static:
        host: ai-guardrail-webhook.agentgateway-system.svc.cluster.local
        port: 8443
      policies:
        tls:
          caCertificateRefs:
          - name: ai-guardrail-webhook-ca
    EOF
    ```
3.  Update the prompt guard policy to point the webhook guards at the AgentgatewayBackend. Set the `group` and `kind` of the reference. Leave out `port`, which the AgentgatewayBackend sets.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: openai-prompt-guard
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      backend:
        ai:
          promptGuard:
            request:
            - webhook:
                backendRef:
                  group: agentgateway.dev
                  kind: AgentgatewayBackend
                  name: ai-guardrail-webhook-tls
            response:
            - webhook:
                backendRef:
                  group: agentgateway.dev
                  kind: AgentgatewayBackend
                  name: ai-guardrail-webhook-tls
    EOF
    ```

    | Setting                          | Description                                                                                                                                                                          |
    | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `static.host`, `static.port`     | The HTTPS address of the webhook server. The server certificate must be valid for this hostname.                                                                                     |
    | `policies.tls.caCertificateRefs` | The ConfigMap with the CA certificate that verifies the webhook server. Without this setting, the gateway verifies the server certificate against the system’s trusted certificates. |
    | `webhook.backendRef`             | The AgentgatewayBackend for the webhook server.                                                                                                                                      |

If the gateway cannot verify the certificate of the webhook server, the webhook counts as unavailable. The `failureMode` field of the guard then decides what happens to the LLM request. With the default `FailClosed` mode, the gateway rejects the request with a `503` HTTP response code. The webhook server never receives the request.

### Step 3: Test the webhook server

1.  Send a request through agentgateway to the OpenAI provider. In the body, include the word `block` to trigger the 403 Forbidden response.

    Example response:

    ```
    HTTP/1.1 403 Forbidden
    ...
    request blocked
    ```
2.  Send another request. This time, include the word `mask` in the body to trigger the 200 response with the content masked.

    Example response: Note that the response turns the word `mask` into asterisks (`****`).

    ```
    HTTP/1.1 200 OK
    ```

    ```json
    {
      "id": "chatcmpl-BMFO97jLVP4YOjf6CZEOL5sHSqhbn",
      "object": "chat.completion",
      "created": 1744642069,
      "model": "gpt-5.4-nano-2026-03-17",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "Sure! In programming, we use the term \"****\" to refer to a process of hiding sensitive information such as names, passwords, or other personal data. This is done to protect privacy and prevent unauthorized access to the information. \n\nIn this context, if you want to hide the names of the people in the directory, you can replace them with placeholders like this:\n\n- ****, Sr. Developer\n- ****, Jr. Developer\n- ****, Manager\n\nThis way, you are concealing the actual names while still providing their job titles or roles in the directory.",
            "refusal": null,
            "annotations": []
          },
          "logprobs": null,
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 55,
        "completion_tokens": 116,
        "total_tokens": 171,
        "prompt_tokens_details": {
          "cached_tokens": 0,
          "audio_tokens": 0
        },
        "completion_tokens_details": {
          "reasoning_tokens": 0,
          "audio_tokens": 0,
          "accepted_prediction_tokens": 0,
          "rejected_prediction_tokens": 0
        }
      },
      "service_tier": "default",
      "system_fingerprint": null
    }
    ```

### Customize the request path and headers

Use the `webhook.headers` field to set headers on the outgoing webhook request from [CEL expressions](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0). Set this field when your webhook service hosts other endpoints and cannot dedicate its root path to the guardrail API, or when you want to forward context such as JWT claims to the webhook.

Keys are either regular header names or the `:path`, `:method`, and `:authority` pseudo-headers. Expressions are evaluated against the original client request, not against the webhook request, so `request.*`, `jwt.*`, and `llmRequest.*` all refer to the request that the client sent to the gateway.

For example, the following AgentgatewayPolicy forwards the JWT subject and a tenant header to the webhook server that you deployed in this guide. The example webhook server serves the default `/request` and `/response` paths, so this example does not override `:path`.

```yaml
kubectl apply -f - <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: openai-prompt-guard
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: openai
  backend:
    ai:
      promptGuard:
        request:
        - webhook:
            backendRef:
              kind: Service
              name: ai-guardrail-webhook
              port: 8000
            headers:
              x-user: jwt.sub
              x-tenant: request.headers["x-tenant"]
              x-model: llmRequest.model
        response:
        - webhook:
            backendRef:
              kind: Service
              name: ai-guardrail-webhook
              port: 8000
EOF
```

| Setting           | Description                                                                                                                                                                                                                         |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `webhook.headers` | A map of header names, or the `:path`, `:method`, and `:authority` pseudo-headers, to CEL expressions. Each expression is evaluated against the original client request.                                                            |
| `:path`           | Replaces the default `/request` or `/response` path that agentgateway sends to the webhook target. The value is a CEL expression, so a literal path is a quoted string within single quotes, such as `'"/api/guardrails/request"'`. |

To send the guardrail calls to a different path, set the `:path` pseudo-header. Your webhook service must serve that path.

```yaml
            headers:
              ":path": '"/api/guardrails/request"'
```

{% hint style="info" %}
An expression that cannot be evaluated, such as `jwt.sub` on a request with no JWT, omits that header instead of failing the request. A `:path` expression that cannot be evaluated leaves the default `/request` or `/response` path in place. The `llmRequest.*` variables are available on request-phase webhooks only.
{% endhint %}

### Cleanup

You can remove the resources that you created in this guide.

1.  Delete the webhook server deployment and service.

    ```sh
    kubectl delete deploy,svc -n agentgateway-system -l app=ai-guardrail
    ```
2.  Delete the AgentgatewayPolicy resources.

    ```sh
    kubectl delete AgentgatewayPolicy \
      -n agentgateway-system --ignore-not-found \
      openai-prompt-guard guardrail-webhook-timeout
    ```
3.  If you set up TLS for the webhook, delete the AgentgatewayBackend and the ConfigMap with the CA certificate.

    ```sh
    kubectl delete AgentgatewayBackend ai-guardrail-webhook-tls -n agentgateway-system --ignore-not-found
    kubectl delete configmap ai-guardrail-webhook-ca -n agentgateway-system --ignore-not-found
    ```

[Webhook API reference](webhook-api-reference.md)
