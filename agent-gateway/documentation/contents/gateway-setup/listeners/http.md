# HTTP

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Create an HTTP listener on your gateway proxy to serve HTTPRoutes.

Create an HTTP listener on your gateway proxy. Your proxy listens for HTTP traffic on the specified port and hostname that you configure.

## Before you begin

Deploy the [httpbin sample app](../../install/sample-app.md).

## Set up an HTTP listener

Set up an HTTP listener on your Gateway.

1. Create a Gateway resource with an HTTP listener.
2.  Check the status of the Gateway to make sure that your configuration is accepted. Note that in the output, a `NoConflicts` status of `False` indicates that the Gateway is accepted and does not conflict with other Gateway configuration.

    ```sh
    kubectl get gateway agentgateway-proxy-http -n agentgateway-system -o yaml
    ```
3. Create an HTTPRoute resource for the httpbin app that is served by the Gateway that you created.
4.  Verify that the HTTPRoute is applied successfully.

    ```sh
    kubectl get httproute/httpbin-route -n httpbin -o yaml
    ```

    Example output: Notice in the `status` section that the `parentRef` is either the Gateway or the ListenerSet, depending on how you attached the HTTPRoute.

    ```yaml
    ...
    status:
      parents:
      - conditions:
        ...
        parentRef:
          group: gateway.networking.k8s.io
          kind: Gateway
          name: agentgateway-proxy-http
          namespace: agentgateway-system
    ```
5. Verify that the listener now has a route attached.
6. Get the external address of the gateway and save it in an environment variable.
7.  Send a request to the httpbin app and verify that you get back a 200 HTTP response code.

    Example output:

    ```console
    * Mark bundle as not supporting multiuse
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    < access-control-allow-credentials: true
    access-control-allow-credentials: true
    < access-control-allow-origin: *
    access-control-allow-origin: *
    < date: Fri, 03 Nov 2023 20:02:48 GMT
    date: Fri, 03 Nov 2023 20:02:48 GMT
    < content-length: 0
    content-length: 0
    < x-envoy-upstream-service-time: 1
    x-envoy-upstream-service-time: 1
    < server: envoy
    server: envoy
    ```

## Cleanup

You can remove the resources that you created in this guide.

{% tabs %}
{% tab title="Gateway listeners" %}
```sh
kubectl delete gateway agentgateway-proxy-http -n agentgateway-system
kubectl delete httproute httpbin-route -n httpbin
```
{% endtab %}

{% tab title="ListenerSet" %}
```sh
kubectl delete gateway agentgateway-proxy-http -n agentgateway-system
kubectl delete httproute httpbin-route -n httpbin
kubectl delete listenerset http-listenerset -n httpbin
```
{% endtab %}
{% endtabs %}

[Listener overview](listener-overview.md)[HTTPS](https.md)
