# OpenAI Realtime

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Proxy OpenAI Realtime API WebSocket traffic and track token usage.

Proxy OpenAI Realtime API traffic through agentgateway to get token usage tracking and observability for WebSocket-based interactions.

## About

The <a href="https://developers.openai.com/api/docs/guides/realtime" target="_blank">OpenAI Realtime API</a> uses WebSocket connections for low-latency, multimodal interactions. agentgateway can proxy these WebSocket connections and parse the `response.done` events to extract token usage data, including input tokens, output tokens, and cached token counts.

To enable token usage tracking, you must prevent the client and server from negotiating WebSocket frame compression. When the `sec-websocket-extensions: permessage-deflate` header is present, the WebSocket frames are compressed and agentgateway cannot parse the token usage data. Remove this header from the request so that frames remain uncompressed and parseable.

You must also force the connection to the LLM provider to use HTTP/1.1. WebSocket upgrades rely on the HTTP/1.1 `Upgrade` mechanism. If the connection to the provider is negotiated over HTTP/2 instead, the WebSocket handshake fails and the Realtime request does not work. Set `policies.http.version` to `HTTP1` on the AgentgatewayBackend.

{% hint style="info" %}
The `Realtime` route type supports token usage tracking and observability. Other LLM policies such as prompt guards, prompt enrichment, and request-body rate limiting are not supported for WebSocket traffic.
{% endhint %}

## Before you begin

1. [Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).
2. Set up access to the [OpenAI](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c) or an [OpenAI API-compatible](../llm/providers/openai-compatible-providers.md) LLM provider.

## Step 1: Add the Realtime route type

Verify that your OpenAI AgentgatewayBackend includes the `Realtime` route type in the `policies.ai.routes` map. The default behavior routes all traffic as `Completions`. You must explicitly add the `Realtime` route type for the `/v1/realtime` path.

Also set `policies.http.version` to `HTTP1` so that the connection to the provider uses HTTP/1.1 instead of negotiating HTTP/2.

If you already set up [multiple endpoints](/broken/pages/777da9a1070186c9655b5132bb93955b152aee08), add the `/v1/realtime` path to your existing AgentgatewayBackend.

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
        model: gpt-4
  policies:
    auth:
      secretRef:
        name: openai-secret
    ai:
      routes:
        "/v1/chat/completions": "Completions"
        "/v1/realtime": "Realtime"
        "*": "Passthrough"
    http:
      version: HTTP1
EOF
```

## Step 2: Remove the WebSocket compression header

Create an AgentgatewayPolicy resource that removes the `sec-websocket-extensions` header from requests to the OpenAI Realtime endpoint. This step prevents the client and server from negotiating `permessage-deflate` compression, which would make WebSocket frames unreadable for token tracking.

1.  Create the AgentgatewayPolicy to strip the header. Target the HTTPRoute section that handles the `/v1/realtime` path.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: realtime-strip-websocket-extensions
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
        sectionName: openai-realtime
      traffic:
        transformation:
          request:
            remove:
            - sec-websocket-extensions
    EOF
    ```
2.  Verify that the AgentgatewayPolicy is accepted.

    ```sh
    kubectl get agentgatewaypolicy realtime-strip-websocket-extensions -n agentgateway-system
    ```

## Step 3: Send a Realtime request

Send a request to the OpenAI Realtime API through agentgateway using a WebSocket client. The Realtime API uses WebSocket connections, so standard HTTP tools like `curl` do not work. Use a WebSocket client such as <a href="https://github.com/vi/websocat" target="_blank">`websocat`</a>, <a href="https://github.com/websockets/wscat" target="_blank">`wscat`</a>, or a custom application.

Connect to the agentgateway proxy URL with the `model` query parameter and send the following <a href="https://developers.openai.com/api/docs/guides/realtime" target="_blank">client events</a> as JSON messages.

1.  Create a conversation item with a text message.

    ```json
    {"type":"conversation.item.create","item":{"type":"message","role":"user","content":[{"type":"input_text","text":"Say hello in one word."}]}}
    ```
2.  Trigger a text response.

    ```json
    {"type":"response.create","response":{"modalities":["text"]}}
    ```
3.  Look for a `response.done` event in the server output. This event contains the token usage data that agentgateway extracts for metrics.

    ```json
    {"type":"response.done","response":{...,"usage":{"total_tokens":225,"input_tokens":150,"output_tokens":75}}}
    ```

## Step 4: Verify token tracking

After the Realtime request completes, verify that agentgateway recorded the token usage metrics.

1. Open the agentgateway <a href="http://localhost:15020/metrics" target="_blank">metrics endpoint</a>.
2. Look for the `agentgateway_gen_ai_client_token_usage` metric. The metric includes labels for the token type (`input` or `output`) and the model used.

For more information about LLM metrics and observability, see [LLM cost tracking](cost-controls/llm-cost-tracking.md).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy realtime-strip-websocket-extensions -n agentgateway-system
```

[Streaming](streaming.md)[Function calling](function-calling.md)
