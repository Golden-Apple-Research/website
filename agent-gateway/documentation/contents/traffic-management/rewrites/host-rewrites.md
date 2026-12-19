# Host rewrites

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Replace the host header value before forwarding a request to a backend service.

Replace the host header value before forwarding a request to a backend service by using the `URLRewrite` filter.

For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-spec/main/spec/#httpurlrewritefilter" target="_blank">Kubernetes Gateway API documentation</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## In-cluster service host rewrites

1.  Create an HTTPRoute resource for the httpbin app that uses the `URLRewrite` filter to rewrite the hostname of the request. In this example, all incoming requests on the `rewrite.example` domain are rewritten to the `www.example.com` host.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-rewrite
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - rewrite.example
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /
          filters:
            - type: URLRewrite
              urlRewrite:
                hostname: "www.example.com"
          backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```

    | Setting                                  | Description                                                                                                                                                                    |
    | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.parentRefs`                        | The name and namespace of the Gateway that serves this HTTPRoute. In this example, you use the `agentgateway-proxy` gateway that was created as part of the get started guide. |
    | `spec.rules.filters.type`                | The type of filter that you want to apply to incoming requests. In this example, the `URLRewrite` filter is used.                                                              |
    | `spec.rules.filters.urlRewrite.hostname` | The hostname that you want to rewrite requests to.                                                                                                                             |
    | `spec.rules.backendRefs`                 | The backend destination you want to forward traffic to. In this example, all traffic is forwarded to the httpbin app that you set up as part of the get started guide.         |
2.  Send a request to the httpbin app on the `rewrite.example` domain. Verify that you get back a 200 HTTP response code and that you see the `Host: www.example.com` header in your response.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>The following request returns a 200 HTTP response code, because you set up an HTTPRoute for the httpbin app on the <code>www.example.com</code> domain as part of the getting started guide. If you chose a different domain for your example, make sure that you have an HTTPRoute that can be reached under the host you want to rewrite to.</p></div>

    Example output:

    ```console
    ...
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
    ```

## External service host rewrites

1.  Create an AgentgatewayBackend that represents your external service. The following example creates an AgentgatewayBackend for the `httpbin.org` domain.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: httpbin
      namespace: httpbin
    spec:
      static:
        host: httpbin.org
        port: 80
    EOF
    ```
2.  Create an HTTPRoute resource that matches incoming traffic on the `external-rewrite.example` domain and forwards traffic to the AgentgatewayBackend that you created. Because the AgentgatewayBackend expects a different domain, you use the `URLRewrite` filter to rewrite the hostname from `external-rewrite.example` to `httpbin.org`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: backend-rewrite
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - external-rewrite.example
      rules:
         - filters:
           - type: URLRewrite
             urlRewrite:
               hostname: "httpbin.org"
           backendRefs:
           - name: httpbin
             kind: AgentgatewayBackend
             group: agentgateway.dev
    EOF
    ```
3.  Send a request to the `external-rewrite.example` domain. Verify that you get back a 200 HTTP response code and that you see the `Host: httpbin.org` header in your response.

    Example output:

    ```console
    * Request completely sent off
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < content-type: application/json
    content-type: application/json
    < content-length: 268
    content-length: 268
    < server: envoy
    server: envoy
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < x-envoy-upstream-service-time: 2416
    x-envoy-upstream-service-time: 2416
    < 

    {
      "headers": {
        "Accept": "*/*", 
        "Host": "httpbin.org", 
        "User-Agent": "curl/8.7.1"
      }
    }   
    ```

## Backend-specific host rewrites

When a rule splits traffic between backends that expect different hosts, rewrite the host for one backend only. To do so, add the `URLRewrite` filter to the `backendRefs` entry of that backend instead of to the rule. Requests to the other backends in the rule keep their original host.

1.  Create an HTTPRoute that splits traffic on the `backend-host-rewrite.example` domain between the in-cluster httpbin app and the `httpbin.org` AgentgatewayBackend that you created in the [external service](host-rewrites.md#external-service-host-rewrites) section. Only the requests to `httpbin.org` are rewritten to the `httpbin.org` host.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: backend-host-rewrite
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - backend-host-rewrite.example
      rules:
        - backendRefs:
            - name: httpbin
              port: 8000
              weight: 50
            - name: httpbin
              kind: AgentgatewayBackend
              group: agentgateway.dev
              weight: 50
              filters:
                - type: URLRewrite
                  urlRewrite:
                    hostname: "httpbin.org"
    EOF
    ```

    | Setting                                              | Description                                                                                                                                                                                                                                           |
    | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `spec.rules.backendRefs.weight`                      | The share of requests that each backend gets. In this example, each backend gets half of the requests.                                                                                                                                                |
    | `spec.rules.backendRefs.filters.type`                | The filter that applies only to the requests that the gateway forwards to this backend. In this example, the `URLRewrite` filter is used. The in-cluster httpbin backend has no filter, so its requests keep the `backend-host-rewrite.example` host. |
    | `spec.rules.backendRefs.filters.urlRewrite.hostname` | The hostname that you want to rewrite to for the requests that the gateway forwards to this backend.                                                                                                                                                  |
2.  Send six requests to the `backend-host-rewrite.example` domain, and print the `Host` header that each backend received. Verify that the requests to the in-cluster httpbin app keep the `backend-host-rewrite.example` host, and that the requests to `httpbin.org` have the `httpbin.org` host.

    Example output: The in-cluster httpbin app returns the host as a list, and `httpbin.org` returns it as a string. Because the gateway splits the traffic by weight, the order of your output differs.

    ```console
    ["backend-host-rewrite.example"]
    "httpbin.org"
    "httpbin.org"
    ["backend-host-rewrite.example"]
    "httpbin.org"
    ["backend-host-rewrite.example"]
    ```

## Set the host with a transformation

For an AgentgatewayBackend that uses a hostname, such as a static backend or an MCP target, agentgateway automatically sets the `Host` header to the hostname of the backend. This automatic host rewrite runs after transformations. If a transformation policy sets the `:authority` or `Host` header, the automatic host rewrite replaces that value, even though the policy status shows `Attached`. To keep the value from the transformation, turn off the automatic host rewrite for the route by setting `hostRewrite.mode` to `None`. This setting is also required when the transformation is in the `spec.backend` section of a policy that targets the AgentgatewayBackend.

Kubernetes Service backends do not get an automatic host rewrite by default, so a transformation can set their `Host` header without this setting. If you explicitly set `hostRewrite.mode` to `Auto`, agentgateway also rewrites the host for a Kubernetes Service backend, to the hostname of the Service. The `URLRewrite` filter in the previous sections also turns off the automatic host rewrite.

1.  Create an AgentgatewayBackend that reaches the in-cluster httpbin app by its hostname.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: httpbin-static
      namespace: httpbin
    spec:
      static:
        host: httpbin.httpbin.svc.cluster.local
        port: 8000
    EOF
    ```
2.  Create an HTTPRoute that matches traffic on the `transform-host.example` domain and forwards it to the AgentgatewayBackend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: transform-host
      namespace: httpbin
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
        - transform-host.example
      rules:
        - backendRefs:
          - name: httpbin-static
            kind: AgentgatewayBackend
            group: agentgateway.dev
    EOF
    ```
3.  Create an AgentgatewayPolicy that sets the `:authority` header with a transformation and turns off the automatic host rewrite for the route.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: transform-host
      namespace: httpbin
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: transform-host
      traffic:
        hostRewrite:
          mode: None
        transformation:
          request:
            set:
            - name: ":authority"
              value: '"transformed.example"'
    EOF
    ```

    | Setting                                   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                |
    | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `spec.traffic.hostRewrite.mode`           | Set to `None` so that the automatic host rewrite does not replace the `:authority` header from the transformation. If you leave this setting out, the backend gets the `httpbin.httpbin.svc.cluster.local` host. This setting applies to the whole route. Other hostname-based backends on the same route also lose the automatic host rewrite, so they get the host that the client sent, unless a transformation sets the host for them. |
    | `spec.traffic.transformation.request.set` | The `:authority` header to set on the request. The value is a CEL expression, so a fixed string needs quotes.                                                                                                                                                                                                                                                                                                                              |
4.  Send a request to the `transform-host.example` domain. Verify that the httpbin app receives the `transformed.example` host.

    Example output:

    ```console
    ["transformed.example"]
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete httproute httpbin-rewrite -n httpbin
kubectl delete httproute backend-rewrite -n httpbin
kubectl delete AgentgatewayBackend httpbin -n httpbin
```

If you created the backend-specific host rewrite, delete its HTTPRoute.

```sh
kubectl delete httproute backend-host-rewrite -n httpbin
```

If you set the host with a transformation, delete its resources.

```sh
kubectl delete AgentgatewayPolicy transform-host -n httpbin
kubectl delete httproute transform-host -n httpbin
kubectl delete AgentgatewayBackend httpbin-static -n httpbin
```

[Path rewrites](path-rewrites.md)
