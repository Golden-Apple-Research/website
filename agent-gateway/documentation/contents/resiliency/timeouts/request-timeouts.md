# Request timeouts

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure timeouts for all routes in an HTTPRoute.

Set the route-level timeout with an HTTPRoute or AgentgatewayPolicy. To ensure that your apps are available even if they are temporarily unavailable, you can use timeouts alongside [Retries](../retries/).

A request timeout ends when the response headers arrive. To end a response whose body stops sending data, use a [response idle timeout](response-idle-timeouts.md).

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Set up timeouts

Specify timeouts for a specific route.

1. Configure a timeout for specific routes by using the Kubernetes Gateway API-native configuration in an HTTPRoute or by using an AgentgatewayPolicy.
2.  Send a request along the `/delay` path of the httpbin. This path delays requests for the number of seconds that you specify. In this example, you delay the request by 1 second. Because the delay is shorter than the timeout that you configured, the request succeeds and a 200 HTTP response code is returned.

    Example output:

    ```
    ...
    < HTTP/1.1 200 OK
    ...
    {
       "args": {},
       "headers": {
         "Accept": [
           "*/*"
         ],
         "Host": [
           "timeout.example"
         ],
         "User-Agent": [
           "curl/8.7.1"
         ]
       },
       "origin": "10.244.0.2:37150",
       "url": "http://timeout.example/delay/1",
       "data": "",
       "files": null,
       "form": null,
       "json": null
    }
    ```
3.  Review the logs of the httpbin app and verify that you can see the successful request.

    ```sh
    kubectl logs -n agentgateway-system \
    -l gateway.networking.k8s.io/gateway-name=agentgateway-proxy \
    --tail=1 | grep -E 'timeout.example' 
    ```

    Example output:

    ```txt
    info	request gateway=agentgateway-system/agentgateway-proxy
    listener=http route=httpbin/timeout endpoint=10.244.0.13:8080
    src.addr=127.0.0.1:34300 http.method=GET http.host=timeout.example
    http.path=/delay/1 http.version=HTTP/1.1 http.status=200
    protocol=http duration=0ms
    ```
4.  Repeat the request along the `/delay` path. This time, you use a delay that is longer than the request timeout that you previously specified and therefore simulates an app that is slow to respond. Verify that the request times out and that you get back a 504 HTTP response code.

    Example output:

    ```
    ...
    < HTTP/1.1 504 Gateway Timeout
    ...
    request timeout%    
    ```
5.  In the httpbin logs, verify that the request took longer than 2 seconds, which triggered the request timeout.

    ```sh
    kubectl logs -n agentgateway-system \
    -l gateway.networking.k8s.io/gateway-name=agentgateway-proxy \
    --tail=1 | grep -E 'timeout.example' 
    ```

    Example output:

    ```txt
    info	request gateway=agentgateway-system/agentgateway-proxy listener=http
    route=httpbin/httpbin-timeout endpoint=10.244.0.21:8080 src.addr=127.0.0.1:43640
    http.method=GET http.host=timeout.example http.path=/delay/5 http.version=HTTP/1.1
    http.status=504 protocol=http error="upstream call timeout" duration=2001ms
    ```

## Cleanup

You can remove the resources that you created in this guide. Run the following commands.

1.  Delete the HTTPRoute resource.

    ```sh
    kubectl delete httproute httpbin-timeout -n httpbin
    ```
2.  If you created an AgentgatewayPolicy, delete it from the namespace you created it in.

    ```sh
    kubectl delete AgentgatewayPolicy timeout -n httpbin
    kubectl delete AgentgatewayPolicy timeout -n agentgateway-system
    ```

[About timeouts](about-timeouts.md)[Backend timeouts](backend-timeouts.md)
