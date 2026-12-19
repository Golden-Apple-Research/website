# Query parameter

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Specify a set of URL query parameters which requests must match in entirety.

Specify a set of URL query parameters which requests must match in entirety.

For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-types/httproute/#matches" target="_blank">Kubernetes Gateway API documentation</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Set up query parameter matching

1.  Create an HTTPRoute resource for the `match.example` domain that matches incoming requests with a `user=me` query parameter.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-match
      namespace: httpbin
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      hostnames:
        - match.example
      rules:
        - matches:
          - queryParams: 
              - type: Exact
                value: me
                name: user
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```
2.  Send a request to the `/status/200` path of the httpbin app on the `match.example` domain without any query parameters. Verify that your request is not forwarded to the httpbin app because no matching query parameter is found.

    Example output:

    ```
    < HTTP/1.1 404 Not Found
    HTTP/1.1 404 Not Found
    < content-length: 9
    content-length: 9
    < content-type: text/plain; charset=utf-8
    content-type: text/plain; charset=utf-8
    ```
3.  Send a request to the `/status/200` path of the httpbin app on the `match.example` domain. This time, you provide the `user=me` query parameter. Verify that your request now succeeds and that you get back a 200 HTTP response code.

    Example output:

    ```
    * Request completely sent off
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < content-length: 0
    content-length: 0
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete httproute httpbin-match -n httpbin --ignore-not-found
```

[Path](path.md)
