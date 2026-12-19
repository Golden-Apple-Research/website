# Remove headers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Remove sensitive or internal headers from requests before they reach the upstream.

Remove headers from requests before they reach the upstream. Use this when a client sends headers that the backend service should not receive, such as internal routing hints, authentication tokens, or debugging headers added by a proxy.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Remove request headers

In this example, you remove the `x-debug-trace` request header before the request is forwarded to the upstream.

1.  Send a request to the httpbin app and include the `x-debug-trace` request header. Verify that httpbin echoes it back in the response body.

    Example output:

    ```console
    {
      "args": {},
      "headers": {
        "Accept": [
          "*/*"
        ],
        "Host": [
          "www.example.com"
        ],
        "User-Agent": [
          "curl/8.7.1"
        ],
        "X-Debug-Trace": [
          "true"
        ]
      },
      "origin": "10.244.0.6:12345",
      "url": "http://www.example.com/get"
    }
    ```

    The `x-debug-trace` header is present in the echoed headers.
2.  Create an AgentgatewayPolicy resource with your transformation rules.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: transformation
      namespace: httpbin
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: httpbin
      traffic:
        transformation:
          request:
            remove:
            - x-debug-trace
    EOF
    ```
3.  Send another request with the `x-debug-trace` request header. Verify that you get back a 200 HTTP response code and that the `x-debug-trace` header is no longer present in the headers echoed back by httpbin.

    Example output:

    ```console
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...

    {
      "args": {},
      "headers": {
        "Accept": [
          "*/*"
        ],
        "Host": [
          "www.example.com"
        ],
        "User-Agent": [
          "curl/8.7.1"
        ]
      },
      "origin": "10.244.0.6:12345",
      "url": "http://www.example.com/get"
    }
    ```

    The `x-debug-trace` header is absent from the echoed headers, confirming it was stripped before the request reached the upstream.

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy transformation -n httpbin
```

[Inject LLM model headers](inject-llm-model-headers.md)[Inject response bodies](inject-response-bodies.md)
