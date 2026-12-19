# Request retries

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Set up retries for requests.

Specify the number of times and duration for the gateway to try a connection to an unresponsive backend service. You might commonly use retries alongside [Timeouts](../timeouts/) to ensure that your apps are available even if they are temporarily unavailable.

{% hint style="info" %}
HTTPRoute retries are in the standard channel of Gateway API version 1.7 and later. In earlier versions, retries are experimental and subject to change.
{% endhint %}

## About request retries

A request retry is the number of times a request is retried if it fails. This setting can be useful to avoid your apps from failing if they are temporarily unavailable. With retries, calls are retried a certain number of times before they are considered failed. Retries can enhance your app’s availability by making sure that calls don’t fail permanently because of transient problems, such as a temporarily overloaded service or network.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Step 1: Set up request retries

Set up retries to the sample app.

{% hint style="info" %}
Requests with a body larger than the frontend buffer limit are not retried, because the body must be buffered so that it can be resent. The default limit is 2 MiB, or 32 MiB for LLM requests. To retry larger requests, raise the limit in the `spec.frontend.http.maxBufferSize` field of an AgentgatewayPolicy.
{% endhint %}

1.  If you use Gateway API version 1.6 or earlier, install the experimental Kubernetes Gateway API CRDs. In version 1.7 and later, the standard channel includes retries, so you can skip this step.

    ```sh
    kubectl apply --server-side -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.7.0/experimental-install.yaml
    ```
2. Create your retry rules. You can choose to apply a retry on an HTTPRoute by using the Kubernetes Gateway API-native approach, or to add a retry to a specific HTTPRoute rule or Gateway listener by using an AgentgatewayBackend resource.
3.  Send a request to the sample app. Verify that the request succeeds.

    Example output:

    ```
    ...
    < HTTP/1.1 200 OK
    ...
    ```
4.  Verify that the request was not retried.

    ```sh
    kubectl logs -n agentgateway-system \
    -l gateway.networking.k8s.io/gateway-name=agentgateway-proxy \
    --tail=1 | grep -E 'retry.example'
    ```

    Example output:

    ```txt
    info	request gateway=agentgateway-system/agentgateway-proxy
    listener=http route=httpbin/retry endpoint=10.244.0.13:8080
    src.addr=127.0.0.1:34300 http.method=GET http.host=retry.example
    http.path=/headers http.version=HTTP/1.1 http.status=200
    protocol=http duration=0ms
    ```

## Step 2: Trigger a retry

Simulate a failure for the sample app so that you can verify that the request is retried.

1.  Send another request to the httpbin app along the `/status/500` path. This path returns a 500 HTTP response code. Because the agentgateway proxy is configured to retry a request when a 500 HTTP response code is received, the proxy starts retrying the request.

    Example output:

    ```
    ...
    < HTTP/1.1 500 Internal Server Error
    ...
    ```
2.  Verify that the request was retried. Look for `retry.attempt=3` in the output.

    ```sh
    kubectl logs -n agentgateway-system \
    -l gateway.networking.k8s.io/gateway-name=agentgateway-proxy \
    --tail=1 | grep -E 'retry.example'
    ```

    Example output:

    ```
    info	request gateway=agentgateway-system/agentgateway-proxy
    listener=http route=httpbin/retry endpoint=10.244.0.21:8080
    src.addr=127.0.0.1:59284 http.method=GET http.host=retry.example
    http.path=/status/500 http.version=HTTP/1.1 http.status=500
    protocol=http retry.attempt=3 duration=1ms
    ```

## Cleanup

You can remove the resources that you created in this guide.

1.  Delete the HTTPRoute resource.

    ```sh
    kubectl delete httproute retry -n httpbin
    ```
2.  If you created an AgentgatewayPolicy, delete it from the namespace you created it in.

    ```sh
    kubectl delete AgentgatewayPolicy retry -n httpbin
    kubectl delete AgentgatewayPolicy retry -n agentgateway-system
    ```

[About](about.md)[Per-try timeout](per-try-timeout.md)
