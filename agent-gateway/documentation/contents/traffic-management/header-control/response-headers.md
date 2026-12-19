# Response headers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Add, set, or remove response headers.

Use the `ResponseHeaderModifier` filter to add, append, overwrite, or remove headers from a response before it is sent back to the client.

For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-spec/main/spec/#httpheaderfilter" target="_blank">HTTPHeaderFilter specification</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Add response headers

Add headers to incoming requests before they are sent back to the client. If the response already has the header set, the value of the header in the `ResponseHeaderModifier` filter is appended to the value of the header in the response.

1.  Set up a header modifier that adds a `my-response: hello` response header.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-headers
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - headers.example
      rules:
        - filters:
            - type: ResponseHeaderModifier
              responseHeaderModifier:
                add:
                - name: my-response
                  value: hello
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                         | Description                                                                                                                                                                    |
    | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                               | The name and namespace of the gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                       | The type of filter that you want to apply to incoming requests. In this example, the `ResponseHeaderModifier` filter is used.                                                  |
    | `spec.rules.filters.responseHeaderModifier.add` | The name and value of the response header that you want to add.                                                                                                                |
    | `spec.rules.backendRefs`                        | The backend destination you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.         |
2.  Send a request to the httpbin app on the `headers.example` domain. Verify that you get back a 200 HTTP response code and that you see the `my-response` header in the response.

    Example output:

    <table data-header-hidden><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><pre><code> 1
     2
     3
     4
     5
     6
     7
     8
     9
    10
    11
    12
    13
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">* Mark bundle as not supporting multiuse
    &#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    &#x3C; access-control-allow-credentials: true
    access-control-allow-credentials: true
    &#x3C; access-control-allow-origin: *
    access-control-allow-origin: *
    &#x3C; content-type: application/json; encoding=utf-8
    content-type: application/json; encoding=utf-8
    &#x3C; content-length: 3
    content-length: 3
    &#x3C; my-response: hello
    my-response: hello
    </code></pre></td></tr></tbody></table>
3.  Optional: Remove the resources that you created.

    ```sh
    kubectl delete httproute httpbin-headers -n httpbin
    ```

## Set response headers

Setting headers is similar to adding headers. If the response does not include the header, it is added by the `ResponseHeaderModifier` filter. However, if the request already contains the header, its value is overwritten with the value from the `ResponseHeaderModifier` filter.

1.  Set up a header modifier that sets a `my-response: custom` response header.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-headers
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - headers.example
      rules:
        - filters:
            - type: ResponseHeaderModifier
              responseHeaderModifier:
                set:
                - name: my-response
                  value: custom
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                         | Description                                                                                                                                                                    |
    | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                               | The name and namespace of the gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` Gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                       | The type of filter that you want to apply to incoming requests. In this example, the `ResponseHeaderModifier` filter is used.                                                  |
    | `spec.rules.filters.responseHeaderModifier.set` | The name and value of the response header that you want to set.                                                                                                                |
    | `spec.rules.backendRefs`                        | The backend destination you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.         |
2.  Send a request to the httpbin app on the `headers.example` domain. Verify that you get back a 200 HTTP response code and that the `my-response: custom` header was set.

    Example output:

    <table data-header-hidden><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><pre><code> 1
     2
     3
     4
     5
     6
     7
     8
     9
    10
    11
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">...
    * Request completely sent off
    &#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    &#x3C; access-control-allow-credentials: true
    access-control-allow-credentials: true
    &#x3C; access-control-allow-origin: *
    access-control-allow-origin: *
    ...
    &#x3C; my-response: custom
    my-response: custom
    </code></pre></td></tr></tbody></table>
3.  Optional: Remove the resources that you created.

    ```sh
    kubectl delete httproute httpbin-headers -n httpbin
    ```

## Remove response headers

You can remove HTTP headers from a response before the response is sent back to the client.

1.  Send a request to the httpbin app and find the `content-type` header.

    Example output:

    <table data-header-hidden><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><pre><code> 1
     2
     3
     4
     5
     6
     7
     8
     9
    10
    11
    12
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">...
    * Mark bundle as not supporting multiuse
    &#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    &#x3C; access-control-allow-credentials: true
    access-control-allow-credentials: true
    &#x3C; access-control-allow-origin: *
    access-control-allow-origin: *
    &#x3C; content-type: application/json; encoding=utf-8
    content-type: application/json; encoding=utf-8
    &#x3C; content-length: 3
    content-length: 3
    </code></pre></td></tr></tbody></table>
2.  Set up a header modifier that removes the `content-type` header from the response.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-headers
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - headers.example
      rules:
        - filters:
            - type: ResponseHeaderModifier
              responseHeaderModifier:
                remove:
                - content-type
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                            | Description                                                                                                                                                                    |
    | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                                  | The name and namespace of the gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                          | The type of filter that you want to apply. In this example, the `ResponseHeaderModifier` filter is used.                                                                       |
    | `spec.rules.filters.responseHeaderModifier.remove` | The name of the response header that you want to remove.                                                                                                                       |
    | `spec.rules.backendRefs`                           | The backend destination you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.         |
3.  Send a request to the httpbin app on the `headers.example` domain . Verify that the `content-type` response header is removed.

    Example output:

    ```yaml
    * Mark bundle as not supporting multiuse
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < content-length: 3
    content-length: 3
    ```
4.  Optional: Remove the resource that you created.

    ```sh
    kubectl delete httproute httpbin-headers -n httpbin
    ```

[Request headers](request-headers.md)[Early request header modification](early-request-header-modification.md)
