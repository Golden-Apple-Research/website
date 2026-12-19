# Path redirects

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Redirect requests to a different path prefix.

Redirect requests to a different path prefix.

For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-spec/main/spec/#httprequestredirectfilter" target="_blank">Kubernetes Gateway API documentation</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Set up path redirects

Path redirects use the HTTP path modifier to replace either an entire path or path prefixes.

### Replace prefix path

1.  Create an HTTPRoute for the httpbin app. In the following example, requests to the `/get` path are redirected to the `/status/200` path, and a 302 HTTP response code is returned to the user.

    Because the `ReplacePrefixPath` path modifier is used, only the path prefix is replaced during the redirect. For example, requests to `http://path.redirect.example/get` result in the `https://path.redirect.example/status/200` redirect location. However, for longer paths, such as in `http://path.redirect.example/get/headers`, only the prefix is replaced and a redirect location of `https://path.redirect.example/status/200/headers` is returned.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-redirect
      namespace: httpbin
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      hostnames:
        - path.redirect.example
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /get
          filters:
            - type: RequestRedirect
              requestRedirect:
                path:
                  type: ReplacePrefixMatch
                  replacePrefixMatch: /status/200
                statusCode: 302
    EOF
    ```

    | Setting                                                                            | Description                                                                                                                                       |
    | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
    | <p><code>spec.parentRefs.name</code><br><code>spec.parentRefs.namespace</code></p> | The name and namespace of the Gateway resource that serves the route. In this example, you use the Gateway that you created earlier.              |
    | `spec.hostnames`                                                                   | The hostname for which you want to apply the redirect.                                                                                            |
    | `spec.rules.matches.path`                                                          | The prefix path that you want to redirect. In this example, you want to redirect all requests to the `/get` path.                                 |
    | `spec.rules.filters.type`                                                          | The type of filter that you want to apply to incoming requests. In this example, the `RequestRedirect` is used.                                   |
    | `spec.rules.filters.requestRedirect.path.type`                                     | The type of path modifier that you want to apply. In this example, you want to replace only the prefix path.                                      |
    | `spec.rules.filters.requestRedirect.path.replacePrefixPath`                        | The prefix path you want to redirect to. In this example, all requests to the `/get` prefix path are redirected to the `/status/200` prefix path. |
    | `spec.rules.filters.requestRedirect.statusCode`                                    | The HTTP status code that you want to return to the client in case of a redirect. For non-permanent redirects, use the 302 HTTP response code.    |
2.  Send a request to the httpbin app on the `path.redirect.example` domain. Verify that you get back a 302 HTTP response code and the `path.redirect.example:8080/status/200` redirect location.

    Example output:

    ```
    * Mark bundle as not supporting multiuse
    < HTTP/1.1 302 Found
    HTTP/1.1 302 Found
    < location: http://path.redirect.example:8080/status/200
    location: http://path.redirect.example:8080/status/200
    < server: envoy
    server: envoy
    < content-length: 0
    content-length: 0
    ```
3.  Send another request to the httpbin app on the `path.redirect.example` domain. This time, you send the request to the `/get/headers` path. Verify that you get back a 302 HTTP response code and the redirect location `path.redirect.example:8080/status/200/headers`.

    Example output:

    ```
    * Mark bundle as not supporting multiuse
    < HTTP/1.1 302 Found
    HTTP/1.1 302 Found
    < location: http://path.redirect.example:8080/status/200/headers
    location: http://path.redirect.example:8080/status/200/headers
    < server: envoy
    server: envoy
    < content-length: 0
    content-length: 0
    ```

### Replace full path

1.  Create an HTTPRoute for the httpbin app. In the following example, requests to the `/get` path are redirected to the `/status/200` path, and a 302 HTTP response code is returned to the user.

    Because the `ReplaceFullPath` path modifier is used, requests to `http://path.redirect.example/get` and `http://path.redirect.example/get/headers` both receive `https://path.redirect.example/status/200` as the redirect location.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-redirect
      namespace: httpbin
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      hostnames:
        - path.redirect.example
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /get
          filters:
            - type: RequestRedirect
              requestRedirect:
                path:
                  type: ReplaceFullPath
                  replaceFullPath: /status/200
                statusCode: 302
    EOF
    ```

    | Setting                                                                            | Description                                                                                                                                     |
    | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
    | <p><code>spec.parentRefs.name</code><br><code>spec.parentRefs.namespace</code></p> | The name and namespace of the Gateway resource that serves the route. In this example, you use the Gateway that you created earlier.            |
    | `spec.hostnames`                                                                   | The hostname for which you want to apply the redirect.                                                                                          |
    | `spec.rules.matches.path`                                                          | The prefix path that you want to redirect. In this example, you want to redirect all requests to the `/get` path.                               |
    | `spec.rules.filters.type`                                                          | The type of filter that you want to apply to incoming requests. In this example, the `RequestRedirect` is used.                                 |
    | `spec.rules.filters.requestRedirect.path.type`                                     | The type of path modifier that you want to apply. In this example, you want to replace the full path..                                          |
    | `spec.rules.filters.requestRedirect.path.replaceFullPath`                          | The path that you want to redirect to. In this example, all requests to the `/get` prefix path are redirected to the `/status/200` prefix path. |
    | `spec.rules.filters.requestRedirect.statusCode`                                    | The HTTP status code that you want to return to the client in case of a redirect. For non-permanent redirects, use the 302 HTTP response code.  |
2.  Send a request to the httpbin app on the `path.redirect.example` domain. Verify that you get back a 302 HTTP response code and the redirect location `path.redirect.example:8080/status/200`.

    Example output:

    ```
    * Mark bundle as not supporting multiuse
    < HTTP/1.1 302 Found
    HTTP/1.1 302 Found
    < location: http://path.redirect.example:8080/status/200
    location: http://path.redirect.example:8080/status/200
    < server: envoy
    server: envoy
    < content-length: 0
    content-length: 0
    ```
3.  Send another request to the httpbin app on the `path.redirect.example` domain. This time, you send the request to the `/get/headers` path. Verify that you get back a 302 HTTP response code and the same redirect location as in the previous example (`path.redirect.example:8080/status/200`).

    Example output:

    ```
    * Mark bundle as not supporting multiuse
    < HTTP/1.1 302 Found
    HTTP/1.1 302 Found
    < location: http://path.redirect.example:8080/status/200
    location: http://path.redirect.example:8080/status/200
    < server: envoy
    server: envoy
    < content-length: 0
    content-length: 0
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete httproute httpbin-redirect -n httpbin --ignore-not-found
```

[Host redirect](host-redirect.md)
