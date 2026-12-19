# External processing (ExtProc)

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Modify requests and responses with an external gRPC processing server.

Modify aspects of an HTTP request or response with an external processing server.

## About external processing

With the external processing, you can implement an external gRPC processing server that can read and modify all aspects of an HTTP request or response, and add that server to the agentgateway proxy processing chain. The external service can manipulate headers of a request before it is forwarded to an upstream or downstream service. The request or response can also be terminated at any given time.

With this approach, you have the flexibility to apply your requirements to all types of apps, without the need to run WebAssembly or other custom scripts.

### How it works

The following diagram shows how request header manipulation works when an external processing server is used.

```
    sequenceDiagram
    participant Downstream as Downstream Service
    participant Gateway as Gateway
    participant ExtProc as ExtProc Server
    participant Upstream as Upstream Application
    
    Downstream->>Gateway: 1. Send request with headers
    
    Gateway->>ExtProc: 2. Extract and send header information
    
    ExtProc->>ExtProc: 3. Modify, add, or remove headers
    
    ExtProc-->>Gateway: 4. Return modified headers
    
    Gateway->>Gateway: 5. Add modified headers to request
    
    Gateway->>Upstream: 6. Forward request to upstream
    
    Upstream-->>Gateway: 7. Return response

    Gateway->>Downstream: 8. Forward response
  
```

### ExtProc server considerations

The ExtProc server is a gRPC interface that must be able to respond to events in the lifecycle of an HTTP request. When ExtProc is enabled and a request or response is received on the gateway proxy, the proxy communicates with the ExtProc server by using bidirectional gRPC streams.

To implement your own ExtProc server, make sure that you follow <a href="https://www.envoyproxy.io/docs/envoy/latest/api-v3/extensions/filters/http/ext_proc/v3/ext_proc.proto#extensions-filters-http-ext-proc-v3-externalprocessor" target="_blank">Envoy’s technical specification for an external processor</a>. This guide uses a sample ExtProc server that you can use to try out the ExtProc functionality.

By default, agentgateway waits 10 seconds for the ExtProc server to answer when it opens a processing stream. When the wait runs out, the call fails and the `traffic.extProc.failureMode` setting decides what happens to the request. `FailClosed`, the default, rejects the request, and `FailOpen` lets it continue. To use a different timeout, apply a second AgentgatewayPolicy whose `targetRefs` names the ExtProc server, either as a Kubernetes Service or as an AgentgatewayBackend, and set `backend.http.requestTimeout` on it.

For requests with a body, `FailOpen` applies only while no request body bytes have been sent to the ExtProc server. If the server can’t be reached or fails before that point, the original request, including its body, is forwarded to the upstream application. After the request body starts streaming to the server, a failure returns an error even with `FailOpen`. In the default `FullDuplexStreamed` request body mode (`traffic.extProc.processingOptions.requestBodyMode`), the body starts streaming as soon as the processing stream is established, so `FailOpen` applies only when that stream can’t be established.

A clean close from the ExtProc server is different from a failure. If the server finishes request processing and closes its gRPC stream, the gateway skips later ExtProc phases for that exchange. The request continues to the upstream application, and the upstream response is returned to the client even when `traffic.extProc.failureMode` is `FailClosed`.

If the downstream client disconnects while the gateway waits for an ExtProc response, the gateway resets the gRPC stream to the ExtProc server. This behavior applies during a request or response phase. The reset lets the server release queued work for that exchange without waiting for the normal response path. For example, an inference routing Endpoint Picker (EPP) server can free the queue slot that the request held.

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../install/sample-app.md).

## Set up an ExtProc server

Use a sample ExtProc server implementation to try out the ExtProc functionality in agentgateway.

1.  Set up the ExtProc server. This example uses a prebuilt ExtProc server that manipulates request and response headers based on instructions that are sent in an instructions header.

    ```yaml
    kubectl apply -n agentgateway-system -f- <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: ext-proc-grpc
    spec:
      selector:
        matchLabels:
          app.kubernetes.io/name: ext-proc-grpc
      replicas: 1
      template:
        metadata:
          labels:
            app.kubernetes.io/name: ext-proc-grpc
        spec:
          containers:
            - name: ext-proc-grpc
              # Source code for this image is in test/e2e/features/agentgateway/extproc/example
              image: gcr.io/solo-test-236622/ext-proc-example-basic-sink:0.0.7
              imagePullPolicy: IfNotPresent
              ports:
                - containerPort: 18080
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: ext-proc-grpc
      labels:
        app: ext-proc-grpc
    spec:
      ports:
      - port: 4444
        targetPort: 18080
        protocol: TCP
        appProtocol: kubernetes.io/h2c
      selector:
        app.kubernetes.io/name: ext-proc-grpc
    EOF
    ```

    The `instructions` header must be provided as a JSON string in the following format:

    ```json
    {
      "addHeaders": {
        "header1": "value1",
        "header2": "value2"
      },
      {
      "removeHeaders": [ "header3", "header4" ],
      }
    }
    ```
2.  Verify that the ExtProc server is up and running.

    ```sh
    kubectl get pods -n agentgateway-system | grep ext-proc-grpc
    ```

## Set up ExtProc

Attach the AgentgatewayPolicy to a Gateway to process all routes of the Gateway, as in the following example. To process only one route, attach the policy to the HTTPRoute instead. When a Gateway policy and a route policy both set `extProc`, the route policy wins for that route, unless the Gateway policy sets `strategy.inheritance: Override`. For more information, see [Merge strategy overrides for traffic policies](../about/policies/targeting-and-merging.md#strategy).

1.  Create an AgentgatewayPolicy that enables external processing for the agentgateway-proxy.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: extproc
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
      traffic: 
        extProc:
          backendRef: 
            name: ext-proc-grpc
            namespace: agentgateway-system
            port: 4444
    EOF
    ```
2.  Send a request to the httpbin app along the `/headers` path and provide your instructions in the `instructions` header. This example instructs the ExtProc server to add the `extproc: true` header. Verify that you get back a 200 HTTP response and that your response includes the `extproc: true` header.

    Example output:

    ```console
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    < 
    {
      "headers": {
        "Accept": [
          "*/*"
        ],
        "Extproc": [
          "true"
        ],
        "Host": [
          "www.example.com"
        ],
        "Instructions": [
          "{\"addHeaders\":{\"extproc\":\"true\"}}"
        ],
        "User-Agent": [
          "curl/8.7.1"
        ]
      }
    }
    ...
    ```

## Configure processing options

By default, ExtProc sends request headers, response headers, request trailers, and response trailers to the external processor, and streams request and response bodies. To change which request or response phases are sent to the external processor, configure `traffic.extProc.processingOptions`.

{% hint style="info" %}
The default body mode is `FullDuplexStreamed`. If the external processor must inspect a complete body before the gateway forwards it, use `Buffered` or `BufferedPartial` and account for the gateway’s body buffer limit, which defaults to 2 MiB, or 32 MiB for requests that enter LLM processing. To change the limit, set `frontend.http.maxBufferSize` in an AgentgatewayPolicy that targets the Gateway. For more information, see [Buffer limits](buffering.md).
{% endhint %}

| Field                                                   | Default              | Values                                                      | Description                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------------- | -------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `traffic.extProc.processingOptions.requestHeaderMode`   | `Send`               | `Send`, `Skip`                                              | Send or skip request headers.                                                                                                                                                                                                                                                                                                                                    |
| `traffic.extProc.processingOptions.responseHeaderMode`  | `Send`               | `Send`, `Skip`                                              | Send or skip response headers.                                                                                                                                                                                                                                                                                                                                   |
| `traffic.extProc.processingOptions.requestBodyMode`     | `FullDuplexStreamed` | `None`, `Buffered`, `BufferedPartial`, `FullDuplexStreamed` | Control how request bodies are sent. `None` skips the body. `Buffered` buffers the full body and returns an error if the body is larger than the gateway’s body buffer limit, 2 MiB by default. `BufferedPartial` buffers up to that limit and sends the buffered prefix if the body is larger. `FullDuplexStreamed` streams the body to the external processor. |
| `traffic.extProc.processingOptions.responseBodyMode`    | `FullDuplexStreamed` | `None`, `Buffered`, `BufferedPartial`, `FullDuplexStreamed` | Control how response bodies are sent. The body modes behave the same as `requestBodyMode`, but apply to upstream responses.                                                                                                                                                                                                                                      |
| `traffic.extProc.processingOptions.requestTrailerMode`  | `Send`               | `Send`, `Skip`                                              | Send or skip request trailers.                                                                                                                                                                                                                                                                                                                                   |
| `traffic.extProc.processingOptions.responseTrailerMode` | `Send`               | `Send`, `Skip`                                              | Send or skip response trailers.                                                                                                                                                                                                                                                                                                                                  |
| `traffic.extProc.processingOptions.allowModeOverride`   | `false`              | `true`, `false`                                             | Allow `mode_override` values returned by the external processor in matching header responses to update later request and response processing phases for the same exchange.                                                                                                                                                                                       |

The following example sends headers and trailers, buffers request bodies up to the body buffer limit, skips response bodies, and allows the external processor to override later processing phases after a matching header response.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: extproc-processing-options
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: Gateway
    name: agentgateway-proxy
  traffic:
    extProc:
      backendRef:
        name: ext-proc-grpc
        namespace: agentgateway-system
        port: 4444
      processingOptions:
        requestHeaderMode: Send
        responseHeaderMode: Send
        requestBodyMode: BufferedPartial
        responseBodyMode: None
        requestTrailerMode: Send
        responseTrailerMode: Send
        allowModeOverride: true
```

You can also set `processingOptions` inside a conditional ExtProc policy. Each conditional policy can use different phase settings.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: extproc-conditional-processing
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: Gateway
    name: agentgateway-proxy
  traffic:
    extProc:
      conditional:
      - condition: 'request.path.startsWith("/upload")'
        policy:
          backendRef:
            name: ext-proc-grpc
            namespace: agentgateway-system
            port: 4444
          processingOptions:
            requestBodyMode: Buffered
            responseBodyMode: None
      - policy:
          backendRef:
            name: ext-proc-grpc
            namespace: agentgateway-system
            port: 4444
          processingOptions:
            requestBodyMode: None
            responseBodyMode: None
```

## Conditional execution

To send only certain requests through external processing, use the `conditional` field on your `extProc` policy. For example, you can route LLM chat traffic through a content filter and bypass the processor for every other request. For details, see [Conditional policies](../about/policies/conditional-policies.md).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy extproc -n agentgateway-system
kubectl delete deployment ext-proc-grpc -n agentgateway-system
kubectl delete service ext-proc-grpc -n agentgateway-system
```

[Dynamic Forward Proxy (DFP)](dynamic-forward-proxy-dfp.md)[gRPC routing](grpc-routing.md)
