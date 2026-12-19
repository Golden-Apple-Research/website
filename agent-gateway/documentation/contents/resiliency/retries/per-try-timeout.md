# Per-try timeout

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Set up per-try timeouts.

Set separate timeouts for retries.

{% hint style="info" %}
HTTPRoute retries are in the standard channel of Gateway API version 1.7 and later. In earlier versions, retries are experimental and subject to change.
{% endhint %}

## About per-try timeouts

The per-try timeout allows you to set a timeout for retried requests. If the timeout expires, the agentgateway proxy cancels the retry attempt and immediately retries on another upstream host.

A request timeout represents the time the proxy waits for the entire request to complete, including retries. Without a per-try timeout, retries might take longer than the overall request timeout, and therefore might not be executed as the request times out before the retry attempts can be performed. You can configure a larger [request timeout](../timeouts/request-timeouts.md) to account for this case. However, you can also define timeouts for each retry so that you can protect against slow retry attempts from consuming the entire request timeout.

Per-try timeouts can be configured on an HTTPRoute directly. To enable per-try timeouts on a Gateway listener level, use an AgentgatewayPolicy instead.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Set up per-try timeouts

1.  If you use Gateway API version 1.6 or earlier, install the experimental Kubernetes Gateway API CRDs. In version 1.7 and later, the standard channel includes retries, so you can skip this step.

    ```sh
    kubectl apply --server-side -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.7.0/experimental-install.yaml
    ```
2. Configure the per-try timeout. You can apply the timeout to an HTTPRoute by using a Kubernetes Gateway API-native approach. To apply it to an HTTPRoute rule or Gateway listener, use an AgentgatewayPolicy resource.

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete httproute retry -n httpbin
kubectl delete AgentgatewayPolicy retry -n httpbin
kubectl delete AgentgatewayPolicy retry -n agentgateway-system
```

[Request retries](request-retries.md)
