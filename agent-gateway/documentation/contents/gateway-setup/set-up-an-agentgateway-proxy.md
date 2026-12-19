# Set up an agentgateway proxy

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Set up an agentgateway proxy with Gateway API resources and custom configuration.

Set up an agentgateway proxy.

## Before you begin

[Install the agentgateway control plane](../get-started/).

## Set up an agentgateway proxy

1.  Create a Gateway that uses the `agentgateway` GatewayClass. The following example sets up a Gateway that uses the <a href="https://github.com/agentgateway/agentgateway/blob/main/controller/pkg/deployer/agentgateway-proxy/templates/deployment.yaml" target="_blank">default agentgateway proxy template</a>.

    ```sh
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      listeners:
      - protocol: HTTP
        port: 80
        name: http
        allowedRoutes:
          namespaces:
            from: All
    EOF
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>The generated service for a Gateway is of type <code>LoadBalancer</code> by default. Depending on your load balancer implementation, each Gateway can consume an external IP address from the address pool of your cluster, so creating many Gateways can exhaust that pool. If a Gateway does not need to be reachable from outside the cluster, set the service type to <code>ClusterIP</code> instead. For more information, see <a href="customize-the-gateway/example-configs.md#clusterip-service">Internal-only ClusterIP service</a>.</p></div>
2.  Verify that the agentgateway proxy is created.

    * Gateway: Note that it might take a few minutes for an address to be assigned.
    * Pod for `agentgateway-proxy`: The pod has one container: `agent-gateway`.

    ```sh
    kubectl get gateway agentgateway-proxy -n agentgateway-system
    kubectl get deployment agentgateway-proxy -n agentgateway-system
    ```

    Example output:

    ```
    NAME           CLASS          ADDRESS                                                                  PROGRAMMED   AGE
    agentgateway-proxy   agentgateway   a1cff4bd974a34d8b882b2fa01d357f0-119963959.us-east-2.elb.amazonaws.com   True         6m9s
    NAME           READY   UP-TO-DATE   AVAILABLE   AGE
    agentgateway-proxy   1/1     1            1           6m11s
    ```
3. Get the address to access the agentgateway proxy. The steps depend on how your cluster exposes the proxy service.

## Next

Explore how you can use agentgateway by checking out guides for the most common use cases:

* [LLM consumption](../llm-consumption/)
* [Inference routing](../llm-consumption/inference-workloads/)
* [MCP connectivity](../mcp-connectivity/)
* [Agent connectivity](../agent-connectivity/)

You can also install the [httpbin sample app](../install/sample-app.md) and use this app to test traffic management, security, and resiliency guides with your agentgateway proxy.

## Other configuration examples

Review other common configuration examples for your Gateway. To customize your Gateway even further, such as with Kubernetes overlays, check out [Customize the gateway](customize-the-gateway/).

### Static IP address

You can assign a static IP address to the service that exposes your gateway proxy by using the `spec.addresses` field.

```yaml
kind: Gateway
apiVersion: gateway.networking.k8s.io/v1
metadata:
  name: agentgateway-proxy
  namespace: agentgateway-system
spec:
  gatewayClassName: agentgateway
  addresses:
    - type: IPAddress
      value: 203.0.113.11
  listeners:
    - protocol: HTTP
      port: 80
      name: http
      allowedRoutes:
        namespaces:
          from: Same
```

### Same namespace HTTPRoutes

Allow only HTTPRoutes that are in the same namespace as the Gateway to be attached to this Gateway (`allowedRoutes.namespaces.from=Same`).

```yaml
kind: Gateway
apiVersion: gateway.networking.k8s.io/v1
metadata:
  name: agentgateway-proxy
  namespace: agentgateway-system
spec:
  gatewayClassName: agentgateway
  listeners:
    - protocol: HTTP
      port: 80
      name: http
      allowedRoutes:
        namespaces:
          from: Same
```

[Listeners](listeners/)
