# MCP Apps

Serve interactive MCP Apps (UI resources) through agentgateway, including across federated MCP servers.

**MCP Apps** (the `io.modelcontextprotocol/ui` extension) let MCP tools return interactive user-interface (UI) resources that an MCP host can render, rather than plain text. A tool can return a UI resource identified by a `ui://` URI, and the host displays it to the user. Agentgateway supports MCP Apps automatically, including when you federate multiple MCP servers.

## How agentgateway handles MCP Apps

You do not need to configure anything to use MCP Apps through agentgateway. UI resources pass through the gateway like any other MCP resource, with a few behaviors worth knowing about:

* **Multiplexing**: When you federate multiple MCP servers into one endpoint, agentgateway adds the target name to the authority of each `ui://` resource URI, so that the URIs still route to the correct upstream target while remaining valid `ui://` URIs that hosts can render. For example, the `ui://system-monitor/mcp-app.html` resource of the `monitor` target becomes `ui://monitor+system-monitor/mcp-app.html`, both in the `_meta` field of the tools and in `resources/list` responses. A read of the rewritten URI reaches the `monitor` target. The original URI names no target, so a read of the original URI through the federated endpoint fails. For more information, see the [Virtual MCP](virtual-mcp.md) guide.
* **URI delimiter**: Multiplexed `ui://` resource URIs use `+` by default between the target name and the upstream resource path, such as `ui://weather+dashboard.html`. If your MCP host, such as GitHub Copilot, rejects `+` in UI resource URIs, set `AGENTGATEWAY_MCP_UI_URI_DELIMITER` to `_`, `-`, `.`, or `~` before you start the proxy. You can also set `+` explicitly. Choose a delimiter that does not appear in your target names because the URI is split at the first delimiter. For example, with `-` as the delimiter, a target named `weather-api` does not work. If the value is empty, has more than one character, or is not one of the allowed symbols, agentgateway logs a warning and uses `+`. To set the variable on a gateway proxy, add it to the `spec.env` section of an AgentgatewayParameters resource. For an example, see [Add environment variables](../gateway-setup/customize-the-gateway/example-configs.md#env-vars).
* **Authorization**: Any authorization rules that you configure also apply to UI resources. A rule matches a UI resource by the URI that the target declares, not by the rewritten URI. When a rule denies a UI resource, agentgateway leaves the resource out of `resources/list` responses, refuses to read the resource, and removes the `resourceUri` from the `_meta` field of the tool that declares the resource. The tool stays listed, with its other `_meta.ui` fields, such as `visibility`. For more information, see [Tool access](tool-access.md).

## MCP Apps and tool name prefixing

MCP Apps can call tools from within the rendered UI. By default, agentgateway prefixes tool names with the target name when you federate multiple MCP servers, which can interfere with app-originated tool calls that use the tool’s plain name. To expose unprefixed tool names, adjust the tool name prefixing behavior on the MCP backend. For more information, see the [Virtual MCP](virtual-mcp.md) guide.

[Connect via HTTPS](connect-via-https.md)[MCP guardrails](mcp-guardrails/)
