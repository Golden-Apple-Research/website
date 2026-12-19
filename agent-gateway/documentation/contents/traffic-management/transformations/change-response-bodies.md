# Change response bodies

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Update the response status based on the headers in a response.

Update the response status based on request query parameters by using [CEL expressions](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0). The example uses `request.uri` and the `contains()` function with a conditional expression to set the `:status` pseudo header.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Change the response status on a route

In this example, the transformation applies after routing and targets a specific HTTPRoute. You change the value of the `:status` response header to 401 if the request URI contains the `foo=bar` query parameter. If the request URI does not contain `foo=bar`, you return a 403 HTTP response code.

1.  Create an AgentgatewayPolicy resource with your transformation rules.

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
            - name: ":status"
              value: 'request.uri.contains("foo=bar") ? 401 : 403'
    EOF
    ```
2.  Send a request to the httpbin app and include the `foo=bar` query parameter. Verify that you get back a 401 HTTP response code.

    Example output:

    ```console
    < HTTP/1.1 401 Unauthorized
    HTTP/1.1 401 Unauthorized
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < content-type: application/json; encoding=utf-8
    content-type: application/json; encoding=utf-8
    < foo: bar
    foo: bar
    < content-length: 29
    content-length: 29

    {
      "foo": [
        "bar"
      ]
    }
    ```
3.  Send another request to the httpbin app. This time, include the `foo=baz` query parameter. Verify that you get back a 403 HTTP response code.

    Example output:

    ```console
    < HTTP/1.1 403 Forbidden
    HTTP/1.1 403 Forbidden
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < content-type: application/json; encoding=utf-8
    content-type: application/json; encoding=utf-8
    < foo: baz
    foo: baz
    < content-length: 29
    content-length: 29

    {
      "foo": [
        "baz"
      ]
    }
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy transformation -n httpbin --ignore-not-found
```

[Inject response bodies](inject-response-bodies.md)[Filter and merge request body fields](filter-and-merge-request-body-fields.md)
