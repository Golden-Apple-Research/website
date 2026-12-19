# Dynamic MCP

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Route traffic to MCP servers dynamically using label selectors so backends can be updated without changing the Backend resource.

Route to a Model Context Protocol (MCP) server dynamically by using a label selector. This way, unlike a static backend, you can update the backing MCP server without having to update the Backend resource. For more information, see the [About MCP](about.md) topic.

## Before you begin

[Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).

## Step 1: Deploy an MCP server

Deploy an MCP server that you want agentgateway to proxy traffic to. The following example sets up an MCP server that provides various utility tools.

1.  Create an MCP server (`mcp-server`) that provides various utility tools. Notice the following details about the Service:

    * `appProtocol` (required): Configure your service to use the MCP protocol, so that the agentgateway proxy uses MCP when it connects to the service. Set `agentgateway.dev/mcp` for the Streamable HTTP transport, as in this example, or `agentgateway.dev/mcp-sse` for the SSE transport.
    * `agentgateway.dev/mcp-path` annotation (optional): The default values are `/sse` for the SSE protocol or `/mcp` for the Streamable HTTP protocol. If you need to change the path of the MCP target endpoint, set this annotation on the Service.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: mcp-server-everything
      labels:
        app: mcp-server-everything
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: mcp-server-everything
      template:
        metadata:
          labels:
            app: mcp-server-everything
        spec:
          containers:
            - name: mcp-server-everything
              image: node:26-alpine
              command: ["npx"]
              args: ["-y", "@modelcontextprotocol/[email protected]", "streamableHttp"]
              env:
                - name: HOST
                  value: "0.0.0.0"
              ports:
                - containerPort: 3001
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: mcp-server-everything
      labels:
        app: mcp-server-everything
    spec:
      selector:
        app: mcp-server-everything
      ports:
        - protocol: TCP
          port: 3001
          targetPort: 3001
          appProtocol: agentgateway.dev/mcp
      type: ClusterIP
    EOF
    ```
2.  Create a AgentgatewayBackend for your MCP server that uses label selectors to select the MCP server.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: mcp-backend
    spec:
      mcp:
        targets:
          - name: mcp-server-everything
            selector:
              services:
                matchLabels:
                  app: mcp-server-everything
    EOF
    ```

    A `selector` target does not use its `name` field as the target name. Instead, agentgateway creates one target for each selected Service port and names it `<service>-<port name>`. If the port has no name, the target name is `<service>-<port>`, such as `mcp-server-everything-3001`. To choose the name, add the `agentgateway.dev/mcp-target-name` annotation to the Service. Agentgateway uses this target name as the prefix of tool and prompt names when the backend has more than one target. Authorization rules match on this name too.

## Step 2: Route with agentgateway

Create an HTTPRoute resource that routes to the Backend that you created in the previous step.

```yaml
kubectl apply -f- <<EOF
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: mcp
  labels:
    example: mcp-route
spec:
  parentRefs:
  - name: agentgateway-proxy
    namespace: agentgateway-system
  rules:
  - backendRefs:
      - name: mcp-backend
        group: agentgateway.dev
        kind: AgentgatewayBackend
    matches:
    - path:
        type: PathPrefix
        value: /mcp
EOF
```

## Step 3: Verify the connection

Use the <a href="https://modelcontextprotocol.io/docs/tools/inspector" target="_blank">MCP Inspector tool</a> to verify that you can connect to your MCP server through agentgateway.

1. Get the agentgateway address.
2.  From the terminal, run the MCP Inspector. The MCP Inspector opens in your browser. If the browser does not open, open the URL that the command prints, including the `MCP_INSPECTOR_API_TOKEN` query parameter. The MCP Inspector requires Node.js 22.23.4 or a later 22.x release, 24.22.1 or a later 24.x release, or 26.12.1 or later. To check your version, run `node -v`.

    ```sh
    npx @modelcontextprotocol/[email protected]
    ```
3. Add your agentgateway address as a server, and connect to it.
   1. Click **Add Servers** > **+ Add manually**.
   2. Enter the following details, and click **Add**.
      * **Server ID**: Enter a name for the server, such as `agentgateway`.
      * **Transport**: Select `streamable-http`.
      * **URL**: Enter the agentgateway address, port, and the `/mcp` path. If your agentgateway proxy is exposed with a LoadBalancer server, use `http://<lb-address>/mcp`. In local test setups where you port-forwarded the agentgateway proxy on your local machine, use `http://localhost:8080/mcp`.
   3. On the `agentgateway` server card, click the toggle. Verify that the card shows **Connected**.
4.  From the menu bar, click **Tools**. Verify that you see the tools of the MCP server.

    <figure><img src="../../.gitbook/assets/mcp tools everything.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/mcp tools everything dark.png" alt=""><figcaption></figcaption></figure>
5.  Test the tools: Select a tool, such as `echo`. In the **message** field, enter a message, such as `Hello, world!`, and click **Execute Tool**. Verify that the **Results** pane shows the echoed message.

    <figure><img src="../../.gitbook/assets/mcp tool echo.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/mcp tool echo dark.png" alt=""><figcaption></figcaption></figure>

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete Deployment mcp-server-everything
kubectl delete Service mcp-server-everything
kubectl delete AgentgatewayBackend mcp-backend
kubectl delete HTTPRoute mcp
```

[Static MCP](static-mcp.md)[Virtual MCP](virtual-mcp.md)
