# Connect via HTTPS

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Configure agentgateway to connect to an MCP server over HTTPS for encrypted transport.

Configure your agentgateway proxy to connect to an MCP server by using the HTTPS protocol.

## About this guide

In this guide, you configure your agentgateway proxy to connect to the remote <a href="https://github.com/github/github-mcp-server" target="_blank">GitHub MCP server</a> by using the HTTPS protocol. The server allows you to interact with GitHub repositories, issues, pull requests, and more. All connections to the server must be secured via HTTPS and a GitHub access token must be provided for authentication.

## Before you begin

1. Follow the [Get started guide](../get-started/install-agentgateway.md) to install agentgateway.
2. Follow the [Sample app guide](../install/sample-app.md) to create a gateway proxy with an HTTP listener and deploy the httpbin sample app.
3. Get the external address of the gateway and save it in an environment variable.

## Connect to the MCP server

1.  Create a personal access token in GitHub and save it in an environment variable. For more information, see the <a href="https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens" target="_blank">GitHub docs</a>.

    ```sh
    export GH_PAT=<personal-access-token>
    ```
2.  Create the AgentgatewayBackend for the remote GitHub MCP server. The server requires you to connect to it by using the HTTPS protocol. Because of that, you set the `mcp.targets.static.port` field to 443.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: github-mcp-backend
      namespace: agentgateway-system
    spec:
      mcp:
        targets:
        - name: mcp-target
          static:
            host: api.githubcopilot.com
            port: 443
            path: /mcp/
            policies:  
              tls:
                sni: api.githubcopilot.com       
    EOF
    ```
3.  Create an HTTPRoute that routes traffic to the GitHub MCP server along the `/mcp-github` path. To properly connect to the MCP server, you must allow traffic from `http://localhost:8080`, which is the domain and port you expose your agentgateway proxy on later. If you expose the proxy under a different domain, make sure to add this domain to the allowed origins. Because the MCP server also requires a GitHub access token to connect, you set the `Authorization` header to the token that you created earlier.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: mcp-github
      namespace: agentgateway-system
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /mcp-github
          filters:
            - type: CORS
              cors:
                allowHeaders:
                  - "*"               
                allowMethods:            
                  - "*"              
                allowOrigins:
                  - "http://localhost:8080"
            - type: RequestHeaderModifier
              requestHeaderModifier:
                set: 
                  - name: Authorization
                    value: "Bearer ${GH_PAT}"
          backendRefs:
          - name: github-mcp-backend
            group: agentgateway.dev
            kind: AgentgatewayBackend
    EOF
    ```

## Verify the connection

Use the <a href="https://modelcontextprotocol.io/docs/tools/inspector" target="_blank">MCP Inspector tool</a> to verify that you can connect to your sample MCP server through agentgateway.

1. Get the agentgateway address.
2.  From your terminal, run the MCP Inspector. The MCP Inspector opens in your browser. If the browser does not open, open the URL that the command prints, including the `MCP_INSPECTOR_API_TOKEN` query parameter. The MCP Inspector requires Node.js 22.23.4 or a later 22.x release, 24.22.1 or a later 24.x release, or 26.12.1 or later. To check your version, run `node -v`.

    ```sh
    npx @modelcontextprotocol/[email protected]
    ```
3. Add your agentgateway address as a server, and connect to it.
   1. Click **Add Servers** > **+ Add manually**.
   2. Enter the following details, and click **Add**.
      * **Server ID**: Enter a name for the server, such as `agentgateway`.
      * **Transport**: Select `streamable-http`.
      * **URL**: Enter the agentgateway address, port, and the `/mcp-github` path. If your agentgateway proxy is exposed with a LoadBalancer server, use `http://<lb-address>/mcp-github`. In local test setups where you port-forwarded the agentgateway proxy on your local machine, use `http://localhost:8080/mcp-github`.
   3. On the `agentgateway` server card, click the toggle. Verify that the card shows **Connected**.
4. From the menu bar, click **Tools**. From the list of tools, select the `get_me` tool.
5. Click **Execute Tool**.
6.  Verify that the **Results** pane shows information about your GitHub user.

    <figure><img src="../../.gitbook/assets/mcp inspector gh.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/mcp inspector gh dark.png" alt=""><figcaption></figcaption></figure>

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayBackend github-mcp-backend -n agentgateway-system
kubectl delete HTTPRoute mcp-github -n agentgateway-system 
```

[Virtual MCP](virtual-mcp.md)[MCP Apps](mcp-apps.md)
