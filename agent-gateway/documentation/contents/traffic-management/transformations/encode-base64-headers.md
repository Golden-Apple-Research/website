# Encode base64 headers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Automatically encode and decode base64 values in request headers.

Use [CEL expressions](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0) to encode and decode base64 values in request headers and add the results as response headers. The examples use the `base64.encode()`, `base64.decode()`, and `string()` CEL functions, and the `request.headers[]` context variables.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Encode a header value to base64

In this example, you read a plain-text request header and add its base64-encoded value as a response header.

1.  Create an AgentgatewayPolicy resource that reads the `x-user-id` request header and encodes it to base64 before adding it as the `x-user-id-encoded` response header.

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
          response:
            set:
            - name: x-user-id-encoded
              value: 'base64.encode(request.headers["x-user-id"])'
    EOF
    ```
2.  Send a request to the httpbin app and include the `x-user-id` request header. Verify that you get back a 200 HTTP response code and that the `x-user-id-encoded` response header contains the base64-encoded value.

    Example output:

    ```console
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < content-type: application/json; encoding=utf-8
    content-type: application/json; encoding=utf-8
    < content-length: 3
    content-length: 3
    < x-user-id-encoded: dXNlcjEyMw==
    x-user-id-encoded: dXNlcjEyMw==
    ```

    You can verify the encoded value by decoding it locally:

    ```sh
    echo "dXNlcjEyMw==" | base64 --decode
    ```

    Example output:

    ```
    user123
    ```

## Decode a base64 header value

In this example, you take the encoded value from the encode example (`dXNlcjEyMw==`) and decode it back to its original plain-text value.

1.  Create an AgentgatewayPolicy resource that reads the `x-user-id-encoded` request header, decodes it from base64, and adds the result as the `x-user-id-decoded` response header.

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
          response:
            set:
            - name: x-user-id-decoded
              value: 'string(base64.decode(request.headers["x-user-id-encoded"]))'
    EOF
    ```
2.  Send a request to the httpbin app and include the base64-encoded value from the encode example in the `x-user-id-encoded` request header. Verify that you get back a 200 HTTP response code and that the `x-user-id-decoded` response header contains the original plain-text value.

    Example output:

    ```console
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < content-type: application/json; encoding=utf-8
    content-type: application/json; encoding=utf-8
    < content-length: 3
    content-length: 3
    < x-user-id-decoded: user123
    x-user-id-decoded: user123
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy transformation -n httpbin
```

[Generate request tracing headers](generate-request-tracing-headers.md)[Rewrite dynamic path segments](rewrite-dynamic-path-segments.md)
