# Install agentgateway

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. Helm values: The Helm values on this page were checked against the values the chart accepts. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Install the agentgateway control plane in your Kubernetes cluster.

{% hint style="success" %}
Want your AI coding assistant to set up agentgateway for you? Install the [skill for AI assistants](skill-for-ai-assistants.md), which teaches Claude Code, Codex, and other assistants how to install, configure, and verify agentgateway.
{% endhint %}

Install the agentgateway control plane and get agentgateway running in your cluster. <a href="https://agentgateway.dev/" target="_blank">Agentgateway</a> is an open source, AI-first data plane that provides connectivity for agents, MCP tools, LLMs, and inferences in any environment. In Kubernetes environments, you can use agentgateway as the control plane to quickly spin up and manage the lifecycle of agentgateway proxies. The control plane translates Kubernetes Gateway API and agentgateway’s Kubernetes custom resources such as AgentgatewayPolicy and AgentgatewayBackend into proxy configuration for the data plane.

## Before you begin

Set up the following prerequisites.

* A Kubernetes cluster. For quick testing, you can use <a href="https://kind.sigs.k8s.io/" target="_blank">Kind</a>.
* <a href="https://kubernetes.io/docs/tasks/tools/" target="_blank">`kubectl`</a>, to manage the cluster.
* <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a>, to install agentgateway.
* <a href="https://jqlang.org/download/" target="_blank">`jq`</a>, to format the responses in the quick start guides that follow this one.

To create a Kind cluster, run the following command.

```sh
kind create cluster
```

## Install

The following steps get you started with a basic installation. For detailed instructions, see the [installation guides](/broken/pages/4427785fa8699645cc71b28965df48e194cf2904).

1. Deploy the Kubernetes Gateway API CRDs. The examples in this guide use Gateway API 1.7.0 for the standard channel and 1.7.0 for the experimental channel, but you can use any version within the [supported range](/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb) by setting the variable accordingly.
2. Deploy the CRDs for the agentgateway control plane by using Helm.
3. Install the agentgateway control plane by using Helm.
4.  Make sure that the `agentgateway` control plane is running.

    ```sh
    kubectl get pods -n agentgateway-system
    ```

    Example output:

    ```console
    NAME                        READY   STATUS    RESTARTS   AGE
    agentgateway-5495d98459-46dpk   1/1     Running   0          19s
    ```

Good job! You now have the agentgateway control plane running in your cluster.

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

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>The generated service for a Gateway is of type <code>LoadBalancer</code> by default. Depending on your load balancer implementation, each Gateway can consume an external IP address from the address pool of your cluster, so creating many Gateways can exhaust that pool. If a Gateway does not need to be reachable from outside the cluster, set the service type to <code>ClusterIP</code> instead. For more information, see <a href="../gateway-setup/customize-the-gateway/example-configs.md#clusterip-service">Internal-only ClusterIP service</a>.</p></div>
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

## Next steps

Choose a quick start to route traffic with agentgateway:

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>LLM (OpenAI)</strong></td><td>Route requests to OpenAI’s chat completions API.</td><td><a href="llm-openai.md">llm-openai.md</a></td></tr><tr><td><strong>MCP servers</strong></td><td>Connect to an MCP server and try tools.</td><td><a href="mcp-servers.md">mcp-servers.md</a></td></tr><tr><td><strong>Non-agentic HTTP</strong></td><td>Route HTTP traffic to a backend such as httpbin.</td><td><a href="non-agentic-http.md">non-agentic-http.md</a></td></tr></tbody></table>

## Cleanup

No longer need agentgateway? Uninstall with the following command:

```sh
helm uninstall agentgateway agentgateway-crds -n agentgateway-system
```

[Skill for AI assistants](skill-for-ai-assistants.md)[LLM (OpenAI)](llm-openai.md)
