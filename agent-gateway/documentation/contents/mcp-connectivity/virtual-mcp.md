# Virtual MCP

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Federate tools from multiple MCP servers on a single gateway endpoint using virtual MCP multiplexing.

To federate multiple MCP servers on the same gateway, you can use a label selector in the MCP Backend.

This approach, also referred to as multiplexing, makes it easier for you to add more MCP servers by adding labels. It also lets your clients access tools from multiple MCP servers through a single endpoint and MCP connection.

{% hint style="info" %}
Label selectors select only Service ports that set `appProtocol: agentgateway.dev/mcp` for streamable HTTP or `appProtocol: agentgateway.dev/mcp-sse` for SSE. Ports without one of these values are ignored. You can also use a [static MCP Backend](static-mcp.md).
{% endhint %}

## Before you begin

[Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).

## Step 1: Deploy the MCP servers

Deploy multiple Model Context Protocol (MCP) servers that you want agentgateway to proxy traffic to. The following example sets up two MCP servers with different tools: one `npx` based MCP server that provides various utility tools and an MCP server with a website `fetch` tool.

1.  Create an MCP server (`mcp-server-everything`) that provides various utility tools. Notice that the Service uses the `appProtocol: agentgateway.dev/mcp` setting. This way, agentgateway configures the agentgateway proxy to look for an equivalent AgentgatewayBackend resource.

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
              readinessProbe:
                tcpSocket:
                  port: 3001
                initialDelaySeconds: 2
                periodSeconds: 2
                failureThreshold: 30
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
2.  Create another MCP server workload with a website fetcher tool.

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
3.  Create an AgentgatewayBackend that selects both MCP servers that you created.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: mcp
    spec:
      mcp:
        targets:
          - name: mcp-server-everything
            selector:
              services:
                matchLabels:
                  app: mcp-server-everything
          - name: mcp-website-fetcher
            static:
              host: mcp-website-fetcher.default.svc.cluster.local
              port: 80
              protocol: SSE
    EOF
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Failure mode</strong>: By default, agentgateway uses <code>FailClosed</code> behavior, which means that if any MCP target fails to initialize or becomes unavailable during a fanout, the entire session fails. To allow the gateway to skip failed targets and continue serving from the healthy ones, set the <code>failureMode</code> field to <code>FailOpen</code> on the AgentgatewayBackend:</p><pre class="language-yaml"><code class="lang-yaml">
    spec:
      mcp:
        failureMode: FailOpen
        targets:
          ...
    </code></pre><p>With <code>FailOpen</code>, if one MCP server is down, the gateway still serves tools from the remaining healthy servers. If all targets fail, the gateway returns an error. <code>FailOpen</code> does not skip a target that rejects the client’s token. If a target’s <a href="/broken/pages/e0688e7c6dc31bc6ddd868d4233a9d682d7a79a0">token exchange</a> rejects an expired token, any call that reaches that target, including <code>tools/list</code>, returns the <code>401</code> so that the client can refresh the token and retry.</p></div>

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Tool name prefixing</strong>: When multiplexing, agentgateway namespaces tool and prompt names with the target name so that identical names from different servers do not collide. Resource URIs always retain target routing information and are unaffected. Control this behavior with the <code>prefixMode</code> field on the AgentgatewayBackend:</p><ul><li><code>Conditional</code> (default): Prefix names only when the backend has more than one target.</li><li><code>Always</code>: Always prefix names, even with a single target.</li><li><code>Never</code>: Never prefix names. Calls are routed by looking up which target serves the name, so names must be unique across all targets. Use this mode when clients need plain tool names, such as for <a href="mcp-apps.md">MCP Apps</a>.</li></ul><pre class="language-yaml"><code class="lang-yaml">spec:
      mcp:
        prefixMode: Never
        targets:
          ...
    </code></pre></div>

If two or more targets resolve to the same MCP target name, only one target is kept and the others are dropped with an error. The target to keep is chosen in the following order: a static target always wins over a selected Service. Among selected Services, a Service in the same namespace as the AgentgatewayBackend wins, then a Service without the `agentgateway.dev/mcp-target-name` annotation, then the oldest Service. If the Services have the same age, the namespace and Service name break the tie. For how selector target names are generated, see [Target conditions](virtual-mcp.md#target-conditions).

### Optional: Limit the wait for a slow target

With `failureMode: FailOpen`, the gateway skips a target only after the call to that target fails. A target that accepts the call but is slow to respond has not failed yet, so the fanout waits for that target. By default, the gateway ends the call to a target after 10 seconds, counts the target as failed, and returns the tools from the healthy targets. To change how long the gateway waits, set a backend request timeout in an AgentgatewayPolicy that targets the AgentgatewayBackend.

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: mcp-target-timeout
spec:
  targetRefs:
  - group: agentgateway.dev
    kind: AgentgatewayBackend
    name: mcp
  backend:
    http:
      requestTimeout: 5s
EOF
```

Review the following table to understand this configuration.

| Setting                       | Description                                                                                                                                           |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `targetRefs`                  | The AgentgatewayBackend that combines the MCP servers.                                                                                                |
| `backend.http.requestTimeout` | The time that the gateway waits for the response to a call to a target. When the time passes, the target counts as failed. The default is 10 seconds. |

A request timeout on the HTTPRoute works differently. If the route timeout passes before the targets respond, the whole call, such as `tools/list`, fails with a `504` HTTP response code, even with `FailOpen`. The client then gets no tools from the healthy targets either. Set the route request timeout to a longer time than the timeout for each target.

## Step 2: Route with agentgateway

Route to the federated MCP servers with agentgateway.

1.  Create an HTTPRoute resource that routes to the AgentgatewayBackend that you created in the previous step.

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
        - backendRefs:
          - name: mcp
            group: agentgateway.dev
            kind: AgentgatewayBackend
          matches:
          - path:
              type: PathPrefix
              value: /mcp
    EOF
    ```
2.  Check that the HTTPRoute is `Accepted`, selects the Gateway, and includes backend rules for the AgentgatewayBackend that you created.

    ```sh
    kubectl describe httproute mcp
    ```

    Example output:

    ```
    Name:         mcp
    Namespace:    default
    Labels:       <none>
    Annotations:  <none>
    API Version:  gateway.networking.k8s.io/v1
    Kind:         HTTPRoute
    Metadata:
      Creation Timestamp:  2025-08-11T16:16:16Z
      Generation:          1
      Resource Version:    13598
      UID:                    78f649b9-310e-4f21-ac0f-e516f06d8f22
    Spec:
      Parent Refs:
        Group:        gateway.networking.k8s.io
        Kind:         Gateway
        Name:         agentgateway-proxy 
        Namespace:    agentgateway-system
      Rules:
        Backend Refs:
          Group:   agentgateway.dev
          Kind:    AgentgatewayBackend
          Name:    mcp
          Weight:  1
        Matches:
          Path:
            Type:   PathPrefix
            Value:  /mcp
    Status:
      Parents:
        Conditions:
          Last Transition Time:  2025-12-19T03:13:18Z
          Message:               
          Observed Generation:   2
          Reason:                Accepted
          Status:                True
          Type:                  Accepted
          Last Transition Time:  2025-12-19T14:24:01Z
          Message:               
          Observed Generation:   2
          Reason:                ResolvedRefs
          Status:                True
          Type:                  ResolvedRefs
        Controller Name:         agentgateway.dev/agentgateway
        Parent Ref:
          Group:      gateway.networking.k8s.io
          Kind:       Gateway
          Name:       agentgateway-proxy
          Namespace:  agentgateway-system
    ```

## Step 3: Verify the connection

Use the <a href="https://modelcontextprotocol.io/docs/tools/inspector" target="_blank">MCP Inspector tool</a> to verify that you can connect to your federated MCP servers through agentgateway.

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
      * **URL**: Enter the agentgateway address and the `/mcp` path, such as `${INGRESS_GW_ADDRESS}/mcp` or `http://localhost:8080/mcp`.
   3. On the `agentgateway` server card, click the toggle. Verify that the card shows **Connected**.
4.  From the menu bar, click **Tools**. Verify that you see the tools from both servers. The names of the tools are prefixed with the names of the MCP targets that you set up in the AgentgatewayBackend.

    * **`mcp-server-everything-3001_*`**: Tools from the `server-everything` MCP server, such as `echo` and `get-sum`.
    * **`mcp-website-fetcher_fetch`**: The `fetch` tool from the website fetcher MCP server.

    <figure><img src="../../.gitbook/assets/mcp multiplex.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/mcp multiplex dark.png" alt=""><figcaption></figcaption></figure>
5. Test the federated tools. To find a tool in the list, enter its name in the **Search tools** field.
   * **Test the `mcp-server-everything-3001_echo` tool**: Select the tool. In the **message** field, enter any string, such as `Hello world`, and click **Execute Tool**. Verify that the **Results** pane shows your string.
   * **Test the `mcp-website-fetcher_fetch` tool**: Select the tool. In the **url** field, enter a website URL, such as `https://lipsum.com/`, and click **Execute Tool**. Verify that the **Results** pane shows the fetched content.

## Include targets conditionally

Set `condition` on an MCP target to include it only when a Common Expression Language (CEL) expression returns `true`. Omit `condition` to always include the target.

The expression can read request attributes, such as headers, and `mcp.target.name`, the target under evaluation. With authentication configured, it can also read identity attributes, such as JWT claims.

Agentgateway evaluates conditions before contacting targets. Excluded targets receive no requests from the client. [MCP authorization](tool-access.md) filters list responses after agentgateway contacts the targets. See [About MCP guardrails](mcp-guardrails/about-mcp-guardrails.md) to compare the filtering options.

1.  Update the AgentgatewayBackend to include the `mcp-website-fetcher` target only when the request has the `x-include-fetcher: true` header.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: mcp
    spec:
      mcp:
        targets:
          - name: mcp-server-everything
            selector:
              services:
                matchLabels:
                  app: mcp-server-everything
          - name: mcp-website-fetcher
            static:
              host: mcp-website-fetcher.default.svc.cluster.local
              port: 80
              protocol: SSE
            condition: '"x-include-fetcher" in request.headers && request.headers["x-include-fetcher"] == "true"'
    EOF
    ```
2. Save the MCP endpoint of your agentgateway proxy in an environment variable. Select the connection method that you used in [Step 3](virtual-mcp.md#verify).
3.  Initialize an MCP session without the header, and save the session ID.

    ```sh
    export MCP_SESSION_ID=$(curl -s -D - $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1.0.0"}}}' \
      | grep -i "mcp-session-id:" | sed 's/.*: //' | tr -d '\r')
    curl -s $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -H "mcp-session-id: $MCP_SESSION_ID" \
      -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
    ```
4.  List the tools in the session. Verify that the list includes only the `mcp-server-everything-3001_*` tools, such as `mcp-server-everything-3001_echo`, and not the `mcp-website-fetcher_fetch` tool.

    ```sh
    curl -s $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -H "mcp-session-id: $MCP_SESSION_ID" \
      -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
      | sed -n 's/^data: //p' | jq -r '.result.tools[].name'
    ```

    Example output:

    ```console
    mcp-server-everything-3001_echo
    mcp-server-everything-3001_get-annotated-message
    mcp-server-everything-3001_get-env
    ...
    mcp-server-everything-3001_simulate-research-query
    ```
5.  Initialize another session with `x-include-fetcher: true` and list its tools. Include the header on every request. Verify that the list now includes `mcp-website-fetcher_fetch`.

    ```sh
    export MCP_SESSION_ID=$(curl -s -D - $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -H "x-include-fetcher: true" \
      -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1.0.0"}}}' \
      | grep -i "mcp-session-id:" | sed 's/.*: //' | tr -d '\r')
    curl -s $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -H "x-include-fetcher: true" \
      -H "mcp-session-id: $MCP_SESSION_ID" \
      -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
    curl -s $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -H "x-include-fetcher: true" \
      -H "mcp-session-id: $MCP_SESSION_ID" \
      -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
      | sed -n 's/^data: //p' | jq -r '.result.tools[].name'
    ```

    Example output:

    ```console
    mcp-server-everything-3001_echo
    mcp-server-everything-3001_get-annotated-message
    mcp-server-everything-3001_get-env
    ...
    mcp-server-everything-3001_simulate-research-query
    mcp-website-fetcher_fetch
    ```
6.  In the same session, send a request without the header. The conditions now select different targets, so agentgateway rejects the request.

    ```sh
    curl -i -s $MCP_URL \
      -H "Content-Type: application/json" \
      -H "Accept: application/json, text/event-stream" \
      -H "mcp-session-id: $MCP_SESSION_ID" \
      -d '{"jsonrpc":"2.0","id":3,"method":"tools/list"}'
    ```

    Example output:

    ```console
    HTTP/1.1 404 Not Found
    content-type: text/plain
    content-length: 17

    session not found
    ```

Conditions run on every request. Keep these behaviors in mind:

* **Stateful sessions (default)**: Each request must select the same targets as at initialization. A change, such as dropping the header, returns `404` with `session not found`.
* **Session recovery**: After a session `404`, the MCP specification requires the client to start a new session. Its requests determine the new target selection.
* **Stateless sessions**: With `sessionRouting: Stateless`, each request uses the targets its conditions select.
* **Stable names**: Tool and prompt names keep their target-name prefix even when only one target remains.
* **Excluded targets**: Their tools are absent from lists. Calls to those tools fail because the target is not part of the session.
* **Evaluation errors**: Agentgateway excludes the target if its condition fails to evaluate, such as when it reads a missing JWT claim.
* **Invalid expressions**: Invalid CEL excludes the target from all sessions. See [Check for invalid conditions](virtual-mcp.md#invalid-conditions).
* **No targets**: If every condition returns `false`, clients see a virtual MCP server with no tools, prompts, or resources.
* **Selector targets**: Conditions apply to each selected Service. The `mcp.target.name` variable holds that Service’s generated name. Set the name with the `agentgateway.dev/mcp-target-name` annotation. Otherwise, it defaults to `<service>-<port name>`, or `<service>-<port>` for an unnamed port, such as `mcp-server-everything-3001`.
* **Validation**: A condition requires at least two targets in the AgentgatewayBackend, unless the target uses a `selector`.

| Field                          | Description                                                                                                                                  |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `spec.mcp.targets[].condition` | Optional CEL expression that controls whether the target participates in the virtual MCP server. The expression must return a boolean value. |
| `mcp.target.name`              | CEL variable that holds the name of the target under evaluation.                                                                             |

### Check for invalid conditions

An invalid CEL `condition` causes the AgentgatewayBackend to report `Accepted: True` with reason `PartiallyValid`. The status message identifies the expression.

The affected target is excluded from all sessions. Other targets keep working.

Check the status of the AgentgatewayBackend.

```sh
kubectl get AgentgatewayBackend mcp -o jsonpath='{.status.conditions}' | jq
```

Example output for a condition that is missing its right operand:

```json
[
  {
    "lastTransitionTime": "2026-10-23T19:34:16Z",
    "message": "failed to translate backend: MCP target condition is not a valid CEL expression: request.headers[\"x-include-fetcher\"] ==",
    "observedGeneration": 2,
    "reason": "PartiallyValid",
    "status": "True",
    "type": "Accepted"
  }
]
```

## Capabilities and change notifications

For sessions with multiple targets, agentgateway merges their capabilities into one `initialize` result. Tools, prompts, and resources are always enabled.

Each of the following capabilities is advertised only if at least one session target offers it:

* `tools.listChanged`
* `prompts.listChanged`
* `resources.listChanged`
* `resources.subscribe`

When you set `sessionRouting: Stateless`, `initialize` omits these capabilities, even for a single target. Stateless sessions have no notification stream.

Clients using `server/discover` get the same merged capabilities, regardless of `sessionRouting`. They receive notifications through `subscriptions/listen`.

Agentgateway skips targets that do not support `subscriptions/listen` without failing the stream.

If no target offers a capability, the result omits it. For example, a backend whose targets offer none of these capabilities returns `"tools": {}`, `"prompts": {}`, and `"resources": {}`.

In this guide, the `mcp-server-everything` target advertises all of these capabilities, and the `mcp-website-fetcher` target advertises none.

Initialize a session with `x-include-fetcher: true` to include both targets. Review the returned capabilities.

```sh
curl -s $MCP_URL \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "x-include-fetcher: true" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1.0.0"}}}' \
  | sed -n 's/^data: //p' | jq '.result.capabilities'
```

The capabilities come from the `mcp-server-everything` target.

Example output:

```json
{
  "prompts": {
    "listChanged": true
  },
  "resources": {
    "subscribe": true,
    "listChanged": true
  },
  "tools": {
    "listChanged": true
  }
}
```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete Deployment mcp-server-everything mcp-website-fetcher
kubectl delete Service mcp-server-everything mcp-website-fetcher
kubectl delete AgentgatewayBackend mcp
kubectl delete HTTPRoute mcp
```

[Dynamic MCP](dynamic-mcp.md)[Connect via HTTPS](connect-via-https.md)
