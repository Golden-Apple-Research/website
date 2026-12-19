# Host

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Match requests by hostname.

Expose a route on multiple hosts. Hostnames are matched without regard to case, so a request with `Host: HOST1.example` matches the `host1.example` hostname. The request is forwarded with its original `Host` header casing. For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-types/httproute/#matches" target="_blank">Kubernetes Gateway API documentation</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Set up host matching

1.  Create an HTTPRoute that is exposed on two domains, `host1.example` and `host2.example`.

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
        - host1.example
        - host2.example
      rules:
        - backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```
2.  Send a request to the `/status/200` path of the httpbin app on the `host1.example` domain. Verify that you get back a 200 HTTP response code.<br>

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
3.  Send another request to the httpbin app. This time, you send it along the `host2.example` domain. Verify that the request succeeds and that you also get back a 200 HTTP response code.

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
kubectl delete httproute httpbin-match -n httpbin
```

[Header](header.md)[HTTP method](http-method.md)
