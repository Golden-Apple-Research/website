# MCP servers

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Connect to an MCP server and try tools with agentgateway on Kubernetes.

Route to a Model Context Protocol (MCP) server through a static address. For more information, see the [About MCP](../mcp-connectivity/about.md) topic.

## Before you begin

[Install and set up an agentgateway proxy](install-agentgateway.md).

### Static MCP server

### Step 1: Deploy an MCP server

Deploy a Model Context Protocol (MCP) server that you want agentgateway to proxy traffic to. The following example sets up a simple MCP server with one tool, `fetch`, that retrieves the content of a website URL that you pass in.

Notice the following details about the Service:

* `appProtocol: agentgateway.dev/mcp`: Only label-selector targets read this setting, so a static target does not require it. The example keeps it so that you can reuse the Service with label selectors. For more information, see [Multiplex MCP servers](../mcp-connectivity/virtual-mcp.md).
* `agentgateway.dev/mcp-path` annotation: Only label-selector targets read this annotation. A static target sets the transport and path in the `static.protocol` and `static.path` fields of the AgentgatewayBackend instead.

```yaml
kubectl apply -f- <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mcp-website-fetcher
spec:
  selector:
    matchLabels:
      app: mcp-website-fetcher
  template:
    metadata:
      labels:
        app: mcp-website-fetcher
    spec:
      containers:
      - name: mcp-website-fetcher
        image: ghcr.io/peterj/mcp-website-fetcher:main
        imagePullPolicy: Always
---
apiVersion: v1
kind: Service
metadata:
  name: mcp-website-fetcher
  labels:
    app: mcp-website-fetcher
spec:
  selector:
    app: mcp-website-fetcher
  ports:
  - port: 80
    targetPort: 8000
    appProtocol: agentgateway.dev/mcp
EOF
```

### Step 2: Create the backend for the MCP server

Create a AgentgatewayBackend that sets up the agentgateway target details for the MCP server.

{% tabs %}
{% tab title="Static host" %}
```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
metadata:
  name: mcp-backend
spec:
  mcp:
    targets:
    - name: mcp-target
      static:
        host: mcp-website-fetcher.default.svc.cluster.local
        port: 80
        protocol: SSE   
EOF
```
{% endtab %}

{% tab title="Service" %}
Instead of specifying the full hostname with `static.host`, you can use `backendRef` to reference a `Service` by name. The `backendRef` approach is simpler and avoids hardcoding the full cluster DNS name.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
metadata:
  name: mcp-backend
spec:
  mcp:
    targets:
    - name: mcp-target
      static:
        backendRef:
          name: mcp-website-fetcher
        port: 80
        protocol: SSE
```
{% endtab %}
{% endtabs %}

### Step 3: Route to the backend

Create an HTTPRoute resource that routes to the AgentgatewayBackend that you created in the previous step. Use a path match so that requests to `/mcp` go to the MCP backend and are not routed to an LLM or other backend.

```yaml
kubectl apply -f- <<EOF
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: mcp
spec:
  parentRefs:
    - name: agentgateway-proxy
      namespace: agentgateway-system
  rules:
    - matches:
      - path:
          type: PathPrefix
          value: /mcp
      backendRefs:
      - name: mcp-backend
        group: agentgateway.dev
        kind: AgentgatewayBackend  
EOF
```

### Step 4: Verify the connection

Use the <a href="https://modelcontextprotocol.io/docs/tools/inspector" target="_blank">MCP Inspector tool</a> to verify that you can connect to your sample MCP server through agentgateway.

1. Get the agentgateway address.
   *   **Cloud Provider LoadBalancer**:

       ```sh
       export INGRESS_GW_ADDRESS=$(kubectl get gateway agentgateway-proxy -n agentgateway-system -o=jsonpath="{.status.addresses[0].value}")
       echo $INGRESS_GW_ADDRESS
       ```
   *   **Port-forward for local testing**:

       ```sh
       kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 8080:80
       ```
2.  From the terminal, run the MCP Inspector. The MCP Inspector opens in your browser. If the browser does not open, open the URL that the command prints, including the `MCP_INSPECTOR_API_TOKEN` query parameter. The MCP Inspector requires Node.js 22.23.4 or a later 22.x release, 24.22.1 or a later 24.x release, or 26.12.1 or later. To check your version, run `node -v`.

    ```sh
    npx @modelcontextprotocol/[email protected]
    ```
3.  Add your agentgateway address as a server, and connect to it.

    1. Click **Add Servers** > **+ Add manually**.
    2. Enter the following details, and click **Add**.
       * **Server ID**: Enter a name for the server, such as `agentgateway`.
       * **Transport**: Select `streamable-http`.
       * **URL**: Enter the agentgateway address, port, and the `/mcp` path. If your agentgateway proxy is exposed with a LoadBalancer server, use `http://<lb-address>/mcp`. In local test setups where you port-forwarded the agentgateway proxy on your local machine, use `http://localhost:8080/mcp`.
    3. On the `agentgateway` server card, click the toggle. Verify that the card shows **Connected**.

    <figure><img src="../../.gitbook/assets/mcp inspector connected.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/mcp inspector connected dark.png" alt=""><figcaption></figcaption></figure>
4. From the menu bar, click **Tools**. From the list of tools, select the `fetch` tool.
5. In the **url** field, enter a website URL, such as `https://lipsum.com/`, and click **Execute Tool**.
6.  Verify that the **Results** pane shows the fetched URL content.

    <figure><img src="../../.gitbook/assets/mcp inspector fetch.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/mcp inspector fetch dark.png" alt=""><figcaption></figcaption></figure>

## Verify in the UI

You can also confirm that the proxy received your configuration in the read-only [UI](/broken/pages/097306a01fbd967ebd05aae97b336673ac448087). In Kubernetes mode, the UI reflects the configuration that the agentgateway controller pushes to the proxy, so it is a quick way to check that your resources took effect.

1.  Forward port 15000 from the `agentgateway-proxy` deployment to your local machine.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000
    ```
2. While the port-forward is running, open <a href="http://localhost:15000/ui/" target="_blank">http://localhost:15000/ui/</a> in your browser.
3. From the **Traffic** menu, click **Routes**. Find your route, and click the view (eye) icon in its row to inspect the route and backend details.

<figure><img src="../../.gitbook/assets/agentgateway ui kube route mcp.png" alt="" width="600"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/agentgateway ui kube route mcp dark.png" alt="" width="600"><figcaption></figcaption></figure>

## Connect an IDE

After verifying connectivity with MCP Inspector, you can connect AI coding assistants such as Claude Code, Cursor, or VS Code to the MCP server through agentgateway. For configuration instructions, see [MCP clients](/broken/pages/862a306b772722d55c48fda9932deb357737e4eb).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete Deployment mcp-website-fetcher
kubectl delete Service mcp-website-fetcher
kubectl delete AgentgatewayBackend mcp-backend
kubectl delete HTTPRoute mcp
```

[LLM (OpenAI)](llm-openai.md)[Non-agentic HTTP](non-agentic-http.md)
