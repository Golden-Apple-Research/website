# Your first MCP tool

## Your first MCP tool

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Give an agent a Model Context Protocol tool by binding an MCP server to its AgentTemplate.

## Your first MCP tool

Give an agent a Model Context Protocol tool by binding an MCP server to its AgentTemplate.

A system prompt tells an agent how to behave. Tools tell it what it can do. This guide binds a Model Context Protocol**Model Context Protocol**An open protocol for exposing tools and resources to a model. kagent reaches an MCP server through a RemoteMCPServer resource, and an AgentTemplate binds individual tools from it.[Learn more](../../features/skills-and-mcp/about-tools.md#mcp-tools) (MCP) tool to the agent that you built in [Your first agent](../build-and-configure/your-first-agent.md), so that the agent can read live data out of your cluster instead of answering from the model alone. For the full tool binding**Tool binding**One entry in an AgentTemplate's spec.tools list. Each binding connects the agent to one source: tools from a Model Context Protocol server, or another AgentTemplate that takes work from it.[Learn more](../../features/skills-and-mcp/about-tools.md) schema, including binding one AgentTemplate as another agent’s subagent, see [About tools](../../features/skills-and-mcp/about-tools.md).

### Before you begin

1. Complete [Your first agent](../build-and-configure/your-first-agent.md). This guide edits the `my-first-template` AgentTemplate that the agent guide creates, so keep that AgentTemplate, the `my-first-harness` Harness, and the `my-first-agent` Agent in place.
2. Confirm that you have the kagent CLI and <a href="https://jqlang.org/download/" target="_blank">`jq`</a> installed.

### Bind the tool to your AgentTemplate

kagent ships an MCP server of its own, and installs a `RemoteMCPServer` that points at it, so the built-in server is the shortest path to a working tool. An AgentTemplate**AgentTemplate**A Kubernetes custom resource defining what an agent does: its model, system prompt, tools, skills, and plugins. It runs only once an Agent pairs it with a Harness.[Learn more](../../overview/core-concepts.md#agenttemplate) takes tools through an `mcp` binding, which names one server and, optionally, the tools to take from it. This guide names the tools specifically, so that the agent gets only the two tools it needs rather than the server’s whole catalog.

kagent records what it discovered on the server’s status, so the tool names come from the cluster. This guide binds `k8s_get_resources` and `k8s_get_pod_logs`. For the full catalog that the built-in server serves, see the [tools ecosystem reference](../../reference/tools-ecosystem.md).

1.  List the RemoteMCPServers**RemoteMCPServer**A Kubernetes custom resource pointing at a Model Context Protocol server that the cluster can reach. It is the only server kind that an AgentTemplate tool binding accepts.[Learn more](../../features/skills-and-mcp/about-tools.md#mcp-tools) in the `kagent` namespace.

    ```bash
    kubectl get remotemcpserver -n kagent
    ```

    Example output: The `ACCEPTED` column reports whether kagent reached the server and read its catalog. No tool can be bound from a server that is not `True`.

    ```console
    NAME                 PROTOCOL          URL                                                     ACCEPTED
    kagent-tool-server   STREAMABLE_HTTP   http://kagent-tools.kagent.svc.cluster.local:8084/mcp   True
    ```

    To see the tools that the server offers, read the discovered set from its status.

    ```bash
    kubectl get remotemcpserver kagent-tool-server -n kagent \
      -o jsonpath='{range .status.discoveredTools[*]}{.name}{"\t"}{.description}{"\n"}{end}'
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>The built-in server is installed only when the <code>kagent-tools.enabled</code> Helm value is <code>true</code>, which is the default. If the command does not return any resources, either re-install with that value enabled, or use your own server as described in <a href="your-first-mcp-tool.md#bind-your-own-mcp-server">Bind your own MCP server</a>.</p></div>
2.  Re-apply the `my-first-template` AgentTemplate with a `spec.tools` list and a system prompt that tells the model what the tools are for.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: AgentTemplate
    metadata:
      name: my-first-template
      namespace: kagent
    spec:
      description: My first kagent agent
      modelConfig:
        name: default-model-config
      systemPrompt: |-
        You are a concise, helpful assistant with read access to a Kubernetes cluster.
        Use your tools to answer questions about what is running in the cluster.
        When a question cannot be answered from the tools that you have, say so.
      tools:
        - mcp:
            server:
              kind: RemoteMCPServer
              name: kagent-tool-server
            tools:
              - k8s_get_resources
              - k8s_get_pod_logs
    EOF
    ```

    | Field             | Description                                                                                                                                                                                     |
    | ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `mcp.server.kind` | The kind of server resource. `RemoteMCPServer` is the only accepted value.                                                                                                                      |
    | `mcp.server.name` | The server’s name. kagent looks up the server in the AgentTemplate’s namespace. To bind a server in another namespace, see [MCP tools](../../features/skills-and-mcp/about-tools.md#mcp-tools). |
    | `mcp.tools`       | Optional. The names of the tools to bind, up to 50. An omitted or empty list exposes every tool on the server. An AgentTemplate takes at most 50 bindings in total.                             |
3.  Confirm that kagent compiled a new revision**Revision**The compiled, immutable output of one Agent, identified by a content digest. Editing the Agent leaves existing Sessions on their revision. for the Agent that uses the edited template. Every edit produces a new desired revision, and the Agent is current when the latest successful revision matches it.

    ```bash
    kubectl get agent my-first-agent -n kagent \
      -o jsonpath='{.status.desiredRevision}{"\t"}{.status.latestSuccessfulRevision}{"\n"}'
    ```

    Example output:

    ```console
    7c1f9a2b4e8d3f60a5b7c9e1d2f4a6b8c0d2e4f68a9b1c3d5e7f9a1b3c5d7e9f	7c1f9a2b4e8d3f60a5b7c9e1d2f4a6b8c0d2e4f68a9b1c3d5e7f9a1b3c5d7e9f
    ```

    When the two values differ, kagent is still compiling, or compilation failed. A binding that names a RemoteMCPServer that does not exist in the namespace fails at the `ResolvedRefs` condition with the reason `ReferenceResolutionFailed`.

    kagent resolves the server, but it does not check the tool names against the tools that the server actually serves. A misspelled tool name compiles into a ready revision, and the only symptom is an agent that never calls the tool that you expected. If a bound tool appears to be missing, check the spelling against the server’s catalog.

### Create a Session that has the tool

A Session**Session**A running conversation with one Agent. Unlike the resources it is built from, a Session is not a Kubernetes resource: kagent's gRPC API creates it and its PostgreSQL database tracks it.[Learn more](../../overview/core-concepts.md#session) runs the revision that it was created from until you <a href="../../operations/run-and-maintain/operational-considerations.md#upgrade-a-session" target="_blank">upgrade it</a>.

The session from the agent guide still runs the revision without tools, so create a second session to pick up the binding.

1.  Create a second Session against the same Agent, and save its ID to an environment variable. The Agent has a newer revision now, so this session picks up the tools.

    ```bash
    export TOOL_SESSION_ID=$(kagent agent session create --agent my-first-agent -o json | jq -r '.session.id')
    echo $TOOL_SESSION_ID
    ```

    Run the command without `-o json` to see the table instead:

    ```console
    +--------------------------------------+----------------+-------+----------------------+
    | ID                                   | AGENT          | STATE | CREATED              |
    +--------------------------------------+----------------+-------+----------------------+
    | 0198c4e2-8b3f-7d45-a1c6-9e2f4b8d6a03 | my-first-agent | READY | 2026-08-31T16:20:38Z |
    +--------------------------------------+----------------+-------+----------------------+
    ```
2.  Ask the agent something that it can answer only by calling a tool.

    ```bash
    kagent agent invoke --session $TOOL_SESSION_ID --task "Which pods are running in the kagent namespace?"
    ```

    The agent calls `k8s_get_resources` and answers from the result rather than from the model’s own knowledge.
3.  Ask a follow-up question that uses the second tool. The Session holds the transcript**Transcript**The record of a Session's conversation, held server-side and append-only. It survives the Actor suspending between turns, and a resumed runtime cannot shrink it. of the conversation, so the agent can act on the pods that it just listed.

    ```bash
    kagent agent invoke --session $TOOL_SESSION_ID --task "Show me the last few log lines from the kagent controller pod."
    ```

### Bind your own MCP server

A `RemoteMCPServer` points at any MCP server that the cluster can reach, whether it runs in the cluster or outside it. Create one, then bind it in the same way that you bound the built-in server.

1.  Apply a `RemoteMCPServer` for your own server.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: RemoteMCPServer
    metadata:
      name: my-mcp-server
      namespace: kagent
    spec:
      description: An MCP server of my own.
      url: http://my-mcp-server.my-namespace.svc.cluster.local:3000/mcp
      protocol: STREAMABLE_HTTP
      timeout: 30s
    EOF
    ```

    | Field               | Description                                                                                                                                                                                                                                                       |
    | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `description`       | A short description of the server. This field is required.                                                                                                                                                                                                        |
    | `url`               | The address of the server’s MCP endpoint. The agent sandbox cannot resolve a short Service name, such as `my-mcp-server.my-namespace`. For a server in the cluster, use the fully qualified Service name, such as `my-mcp-server.my-namespace.svc.cluster.local`. |
    | `protocol`          | The transport to use, either `STREAMABLE_HTTP` or `SSE`. Defaults to `STREAMABLE_HTTP`.                                                                                                                                                                           |
    | `timeout`           | How long to wait on a request to the server. Defaults to `30s`.                                                                                                                                                                                                   |
    | `headersFrom`       | Headers to send with each request, sourced from a Secret or ConfigMap. Use this field for a server that requires an API key.                                                                                                                                      |
    | `allowedNamespaces` | Which namespaces may reference this server. Defaults to the server’s own namespace.                                                                                                                                                                               |
    | `tls`               | Trust settings for an HTTPS upstream whose certificate the agent does not already trust. Setting this field alongside an `http://` URL is rejected.                                                                                                               |
2.  Add a second binding to the AgentTemplate’s `spec.tools` list, naming the new server and the tools to take from it.

    ```yaml
    tools:
      - mcp:
          server:
            kind: RemoteMCPServer
            name: kagent-tool-server
          tools:
            - k8s_get_resources
            - k8s_get_pod_logs
      - mcp:
          server:
            kind: RemoteMCPServer
            name: my-mcp-server
          tools:
            - my_tool
    ```
3. Create another Session to run the revision that includes the new binding.

### Clean up

{% hint style="warning" %}
Leave the Harness, AgentTemplate, Agent, and Sessions in place. Other guides build on them, and [Your first agent](../build-and-configure/your-first-agent.md#optional-clean-up) covers removing them when you are finished with the kagent guides. Leave `kagent-tool-server` in place as well, because the kagent installation owns it.
{% endhint %}

If you created a RemoteMCPServer of your own in [Bind your own MCP server](your-first-mcp-tool.md#bind-your-own-mcp-server), delete it.

```bash
kubectl delete remotemcpserver my-mcp-server -n kagent
```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>About tools</strong></td><td>Read the full tool binding schema, including binding one AgentTemplate as another agent’s subagent.</td><td><a href="../../features/skills-and-mcp/about-tools.md">about-tools.md</a></td></tr><tr><td><strong>Skills</strong></td><td>Give your agent capabilities that no MCP server provides.</td><td><a href="../../features/skills-and-mcp/skills.md">skills.md</a></td></tr><tr><td><strong>Agent Substrate</strong></td><td>Watch your agent’s Actor suspend between turns, then checkpoint the conversation.</td><td><a href="../run-agents-safely/agent-substrate.md">agent-substrate.md</a></td></tr></tbody></table>

[Skills in depth](add-a-skill-to-an-agent.md)
