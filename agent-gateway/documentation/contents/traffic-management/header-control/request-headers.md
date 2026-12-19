# Request headers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Add, set, or remove request headers.

Use the `RequestHeaderModifier` filter to add, append, overwrite, or remove request headers for a specific route.

For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-spec/main/spec/#httpheaderfilter" target="_blank">HTTPHeaderFilter specification</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Add and append request headers

Add headers to incoming requests before they are forwarded to an upstream service. If the request already has the header set, the value of the header in the `RequestHeaderModifier` filter is appended to the value of the header in the request.

1.  Set up a header modifier that adds a `my-header: hello` request header for a Gateway API-native HTTPRoute.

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
            - type: RequestHeaderModifier
              requestHeaderModifier:
                add:
                - name: my-header
                  value: hello
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                        | Description                                                                                                                                                                    |
    | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                              | The name and namespace of the gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` Gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                      | The type of filter that you want to apply to incoming requests. In this example, the `RequestHeaderModifier` filter is used.                                                   |
    | `spec.rules.filters.requestHeaderModifier.add` | The name and value of the request header that you want to add.                                                                                                                 |
    | `spec.rules.backendRefs`                       | The backend destination you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.         |
2.  Send a request to the httpbin app on the `headers.example` domain and verify that you get back a 200 HTTP response code and that you see the `my-header` request header.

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
    14
    15
    16
    17
    18
    19
    20
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">&#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    {
      "headers": {
        "Accept": [
          "*/*"
       ],
        "Host": [
          "headers.example"
        ],
        "My-Header": [
          "hello"
        ],
       "User-Agent": [
          "curl/7.77.0"
        ],
    ...
     }
    }
    </code></pre></td></tr></tbody></table>
3.  Send another request to the httpbin app. This time, you already include the `my-header` header in your request. Verify that you get back a 200 HTTP response code and that your `my-header` header value is appended with the value from the `RequestHeaderModifier` filter.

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
    14
    15
    16
    17
    18
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">&#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    {
      "headers": {
         "Accept": [
          "*/*"
        ],
        "Host": [
          "headers.example"
        ],
        "My-Header": [
          "foo",
          "hello"
        ],
    ...
     }
    }
    </code></pre></td></tr></tbody></table>
4.  Optional: Remove the resources that you created.

    ```sh
    kubectl delete httproute httpbin-headers -n httpbin
    ```

## Set request headers

Setting headers is similar to adding headers. If the request does not include the header, it is added by the `RequestHeaderModifier` filter. However, if the request already contains the header, its value is overwritten with the value from the `RequestHeaderModifier` filter.

1.  Set up a header modifier that sets a `my-header: hello` request header.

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
            - type: RequestHeaderModifier
              requestHeaderModifier:
                set:
                - name: my-header
                  value: hello
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                        | Description                                                                                                                                                                    |
    | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                              | The name and namespace of the gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` Gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                      | The type of filter that you want to apply to incoming requests. In this example, the `RequestHeaderModifier` filter is used.                                                   |
    | `spec.rules.filters.requestHeaderModifier.set` | The name and value of the request header that you want to set.                                                                                                                 |
    | `spec.rules.backendRefs`                       | The Kubernetes service you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.          |
2.  Send a request to the httpbin app on the `headers.example` domain. Verify that you get back a 200 HTTP response code and that the `my-header: hello` header was added.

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
    14
    15
    16
    17
    18
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">&#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    {
      "headers": {
        "Accept": [
          "*/*"
       ],
        "Host": [
          "headers.example"
        ],
        "My-Header": [
          "hello"
        ],
       "User-Agent": [
          "curl/7.77.0"
        ],
    ...
    </code></pre></td></tr></tbody></table>
3.  Send another request to the httpbin app. This time, you already include the `my-header` header in your request. Verify that you get back a 200 HTTP response code and that your `my-header` header value is overwritten with the value from the `RequestHeaderModifier` filter.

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
    14
    15
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">&#x3C; HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    {
      "headers": {
         "Accept": [
          "*/*"
        ],
        "Host": [
          "headers.example"
        ],
        "My-Header": [
          "hello"
        ],
    ...
    </code></pre></td></tr></tbody></table>
4.  Optional: Remove the resources that you created.

    ```sh
    kubectl delete httproute httpbin-headers -n httpbin
    ```

## Remove request headers

You can remove HTTP headers from a request before the request is forwarded to the target service in the cluster.

1.  Send a request to the httpbin app and find the `User-Agent` header.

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
    14
    </code></pre></td><td><pre class="language-yaml"><code class="lang-yaml">...
    {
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
      }
    }
    </code></pre></td></tr></tbody></table>
2.  Set up a header modifier that removes the `User-Agent` header when requests are sent to the `headers.example` domain.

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
            - type: RequestHeaderModifier
              requestHeaderModifier:
                remove:
                  - User-Agent
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                           | Description                                                                                                                                                                    |
    | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                                 | The name and namespace of the gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` Gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                         | The type of filter that you want to apply to incoming requests. In this example, the `RequestHeaderModifier` filter is used.                                                   |
    | `spec.rules.filters.requestHeaderModifier.remove` | The name of the request header that you want to remove.                                                                                                                        |
    | `spec.rules.backendRefs`                          | The backend destination you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.         |
3.  Send a request to the httpbin app on the `headers.example` domain . Verify that the `User-Agent` request header is removed.

    Example output:

    ```sh
    {
      "headers": {
        "Accept": [
          "*/*"
        ],
        "Host": [
          "headers.example"
        ]
      }
    }
    ```
4.  Optional: Clean up the resources that you created.

    ```sh
    kubectl delete httproute httpbin-headers -n httpbin
    ```

[Response headers](response-headers.md)
