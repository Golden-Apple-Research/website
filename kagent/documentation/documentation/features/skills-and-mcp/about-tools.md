# About tools

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Give an agent tools by binding Model Context Protocol servers or other agents to an AgentTemplate.

An AgentTemplate**AgentTemplate**A Kubernetes custom resource defining what an agent does: its model, system prompt, tools, skills, and plugins. It runs only once an Agent pairs it with a Harness.[Learn more](../../overview/core-concepts.md#agenttemplate)’s `spec.tools` list defines what an agent can do beyond its system prompt. Each entry is a **tool bindingTool bindingOne entry in an AgentTemplate's spec.tools list. Each binding connects the agent to one source: tools from a Model Context Protocol server, or another AgentTemplate that takes work from it.**[**Learn more**](about-tools.md), and each binding connects the agent to one source.

* `mcp`: Tools from a Model Context Protocol**Model Context Protocol**An open protocol for exposing tools and resources to a model. kagent reaches an MCP server through a RemoteMCPServer resource, and an AgentTemplate binds individual tools from it.[Learn more](about-tools.md#mcp-tools) (MCP) server.
* `subAgent`: Another AgentTemplate that takes work from the agent that you are configuring.

You must set exactly one of these fields on a binding. An `mcp` binding can reference a RemoteMCPServer in another namespace when the server admits the AgentTemplate’s namespace. A `subAgent` binding always resolves in the AgentTemplate’s own namespace.

## MCP tools

An `mcp` binding references an MCP server. The optional `tools` list limits which of that server’s tools the agent gets. On the kagent and Codex harnesses, a list narrows the binding to the tools that you name. To give the agent every tool that the server offers, omit the list or leave it empty.

```yaml
tools:
  - mcp:
      server:
        kind: RemoteMCPServer
        name: my-mcp-server
      tools:
        - search_docs
        - fetch_page
      requireApproval: true
```

| Field                  | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `mcp.server.kind`      | Required. The kind of server resource. `RemoteMCPServer` is the only accepted value.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `mcp.server.name`      | Required. The server’s name.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `mcp.server.namespace` | Optional. The server’s namespace. Defaults to the AgentTemplate’s namespace. For the conditions that a server in another namespace must meet, see [Share an MCP server across namespaces](about-tools.md#share-an-mcp-server-across-namespaces).                                                                                                                                                                                                                                                                                                                                                          |
| `mcp.tools`            | Optional. The names of the tools to bind, up to 50. Duplicates are collapsed. Omit the list, or leave it empty, to expose every tool on the server. On the Claude Harness**Harness**A Kubernetes custom resource defining how an agent is allowed to run: which harness executes the agent, its workload image, and its WorkerPool and snapshot storage. An Agent pairs it with the AgentTemplate that it runs.[Learn more](../../overview/core-concepts.md#harness), a list does not narrow the server. See [Tool selection on the Claude harness](about-tools.md#tool-selection-on-the-claude-harness). |
| `mcp.requireApproval`  | Optional. Pauses the agent for a person’s approval before each call to a tool that this binding exposes. On the Claude harness, the pause covers every tool on the server, because Claude approves one server at a time rather than one tool at a time. Omit the field to run the bound tools without approval. For more information, see [Human in the loop](../agents/human-in-the-loop.md#require-approval-for-a-tool).                                                                                                                                                                                |

### Runtime tool discovery

On the kagent harness, an agent discovers MCP tools when it prepares an invocation. Startup, readiness checks, and Session resume do not wait for HTTP or Server-Sent Events (SSE) connections. These paths do not start `stdio` MCP processes.

Runtime discovery applies the `mcp.tools` list before the model sees the catalog. If one server’s catalog cannot be listed, that server’s tools are omitted for the current Agent2Agent (A2A) execution. Tools from other MCP servers remain available. The next execution retries the omitted server, and the agent logs a warning each time it omits one. To find a server that the agent skipped, see [An agent is missing tools from an MCP server](../../operations/run-and-maintain/debug.md#missing-mcp-tools). When the server publishes cache metadata, the cached catalog stays filtered. The cached catalog is refreshed when the server’s cache expires or when the server sends a tool-list change notification.

This runtime discovery is separate from controller-side discovery. Controller-side discovery records `status.discoveredTools` on the RemoteMCPServer and fills UI tool pickers, as described in [Tools ecosystem](../../reference/tools-ecosystem.md#read-the-tools-that-a-server-serves).

### Tool selection on the Claude harness

Claude’s MCP configuration does not have a per-tool allowlist. On the Claude harness, the `tools` list does not narrow a server, and the agent reaches every tool that the server serves. kagent admits the revision**Revision**The compiled, immutable output of one Agent, identified by a content digest. Editing the Agent leaves existing Sessions on their revision. either way. Unless the list exactly matches the tools that kagent currently discovers on the server, kagent also records a warning on the Agent.

```sh
kubectl get agent <name> -n <namespace> -o jsonpath='{.status.warnings}'
```

To keep an agent on the Claude harness away from a tool, limit what the server exposes rather than what the binding selects. Give the agent its own RemoteMCPServer that serves only the tools that you intend. Where you do not control what the server serves, put the MCP server behind agentgateway and apply <a href="https://agentgateway.dev/docs/kubernetes/latest/documentation/mcp/tool-access/" target="_blank">tool access</a> rules to the route. Those rules filter a disallowed tool out of the `tools/list` response, so the agent never sees it. Then set the RemoteMCPServer’s `url` field to that route. To put more than one MCP server behind one route, see <a href="https://agentgateway.dev/docs/kubernetes/latest/documentation/mcp/virtual/" target="_blank">Virtual MCP</a>.

For the bundled tool server, see the installation-level settings that drop providers and write tools in [Tools ecosystem](../../reference/tools-ecosystem.md#narrow-what-kagent-tool-server-serves).

### Caller token passthrough

An MCP server that authorizes each user individually needs the caller’s token. For the authorizing server, set `tokenPassthrough: true` on its RemoteMCPServer resource. The agent sends the bearer token from the incoming A2A request to the server as its `Authorization` header. When the incoming request does not present a bearer token, runtime discovery omits the server’s tools for the current execution.

```yaml
apiVersion: api.kagent.dev/v1alpha3
kind: RemoteMCPServer
metadata:
  name: user-mcp-server
  namespace: kagent
  labels:
    kagent.dev/discovery: disabled
spec:
  description: An MCP server that authenticates each caller.
  url: https://mcp.example.com/mcp
  protocol: STREAMABLE_HTTP
  tokenPassthrough: true
```

| Field                        | Description                                                                                                                                                                                                                                                                                                                                  |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `kagent.dev/discovery` label | The controller does not have a caller token, so controller-side tool discovery against this server fails. Set the label to `disabled` to turn discovery off. For more information, see [Turn tool discovery off for a server](../../reference/tools-ecosystem.md#turn-tool-discovery-off-for-a-server).                                      |
| `tokenPassthrough`           | Sends the caller’s bearer token as `Authorization: Bearer <token>`. The RemoteMCPServer cannot also set an `Authorization` header in `headersFrom`. The `codex` and `claude` harnesses reject a RemoteMCPServer that sets this field. For more information, see [Tool and skill support](../agents/agent-harness.md#tool-and-skill-support). |

Every model and MCP server that an agent reaches at the server’s origin must also forward the caller’s token. Otherwise, the Agent reports the `Compatible` condition as `False`. For more information, see [Forward the caller’s token](../../install-kagent/configure-model-providers/about-model-providers.md#forward-the-callers-token).

### Actor token authentication

A Secret-backed header is the same for every agent that binds the server, so the MCP server cannot tell the agents apart. [Caller token passthrough](about-tools.md#caller-token-passthrough) identifies the user who started the Session, and an unattended run has no user. When an MCP server must authorize or audit each agent, send a token that identifies the calling Actor**Actor**The sandboxed unit of compute, provided by Agent Substrate, that runs a Session's conversation loop. Every Session is backed by one.[Learn more](../../overview/core-concepts.md#actor) instead.

Set `actorJwt` on the RemoteMCPServer, and the egress gateway sends a newly issued Actor token as `Authorization: Bearer <token>` on each call. The gateway mints, injects, and refreshes the token, so the RemoteMCPServer needs no Secret, and you have no credential to rotate.

```yaml
apiVersion: api.kagent.dev/v1alpha3
kind: RemoteMCPServer
metadata:
  name: agent-mcp-server
  namespace: kagent
spec:
  description: An MCP server that authenticates each Actor.
  url: https://mcp.example.com/mcp
  protocol: STREAMABLE_HTTP
  actorJwt:
    audiences: [agent-mcp]
    expirationSeconds: 900
```

The following fields set the token that the server receives. For the token’s claims and how the server validates it, see <a href="../../operations/substrate-runtime/identity.md#actor-tokens-for-other-services" target="_blank">Actor tokens for other services</a>.

| Field                        | Description                                                                                                                                                         |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `actorJwt.audiences`         | The services that can accept the token, between 1 and 16 values. The server checks that its own audience is in the list. `kagent-runtime` is reserved and rejected. |
| `actorJwt.expirationSeconds` | Optional. The token lifetime, between 300 and 3600 seconds. Defaults to 900.                                                                                        |

A RemoteMCPServer sets at most one of `actorJwt` and `tokenPassthrough`, and `headersFrom` cannot set an `Authorization` header alongside `actorJwt`. Because the controller does not have an Actor token, kagent turns off controller-side tool discovery for this server automatically. The server does not need a `kagent.dev/discovery` label. The server’s tools do not appear in the UI tool picker, and the agent discovers them at runtime. To bind specific tools, name them in the binding’s `tools` list.

### Share an MCP server across namespaces

A platform team can run one RemoteMCPServer in a shared namespace and let agents in other namespaces bind it. Sharing works only when every one of the following conditions is met:

* The binding’s `mcp.server.namespace` field names the server’s namespace.
* The server’s `allowedNamespaces` field admits the AgentTemplate’s namespace.
* The controller watches both namespaces. A reference cannot extend the controller’s watch scope.
* When the server sends a Secret-backed header through `headersFrom`, Agent Substrate lets the Agent’s namespace read Secrets in the server’s namespace. To add this grant, set `credentialProvider.namespacePolicies` on the Agent Substrate release, as described in [Share a ModelConfig across namespaces](../../install-kagent/configure-model-providers/about-model-providers.md#share-a-modelconfig-across-namespaces). A server without a Secret-backed header does not need this grant.

The following RemoteMCPServer admits every watched namespace and sends a header from a Secret in its own namespace.

```yaml
apiVersion: api.kagent.dev/v1alpha3
kind: RemoteMCPServer
metadata:
  name: shared-tools
  namespace: shared-config
spec:
  description: Shared tools for every team
  url: https://tools.example.com/mcp
  protocol: STREAMABLE_HTTP
  headersFrom:
    - name: X-Api-Key
      valueFrom:
        type: Secret
        name: mcp-auth
        key: token
  allowedNamespaces:
    from: All
```

An AgentTemplate in another namespace binds the server by name and namespace.

```yaml
tools:
  - mcp:
      server:
        kind: RemoteMCPServer
        name: shared-tools
        namespace: shared-config
```

The following fields control which namespaces can bind the server.

| Field                        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `allowedNamespaces.from`     | `Same` admits the server’s own namespace and is the default. `All` admits every namespace that the controller watches. `Selector` admits the namespaces whose labels match `selector`. Admission lets a namespace bind the server. It does not let users in that namespace list, read, or edit the RemoteMCPServer.                                                                                                                                     |
| `allowedNamespaces.selector` | A label selector over namespaces, with `matchLabels` and `matchExpressions`. Required when `from` is set to `Selector`. On an installation that you restrict to specific namespaces, `Selector` requires a Namespace grant for the controller. For more information, see [Grant Namespace access for selector-based sharing](../../operations/run-and-maintain/run-agents-in-multiple-namespaces.md#grant-namespace-access-for-selector-based-sharing). |

For the bundled `kagent-tool-server`, see [Reach kagent-tool-server from another namespace](../../reference/tools-ecosystem.md#reach-kagent-tool-server-from-another-namespace).

### Images in tool results

On the kagent harness, the conversation view in the kagent UI shows images from a successful MCP tool result inline with the result. PNG, JPEG, GIF, and WebP images render, up to 2 MiB each, encoded as base64. Images of other types, images from a failed tool result, and images over a size limit appear in the text result as placeholders.

## Subagents as tools

A `subAgent` binding references another AgentTemplate in the same namespace so that one agent can route work to another agent. The model reads the `description` when it decides whether to route work here. A description that states plainly what the bound agent is for therefore matters more than the detail of its configuration.

```yaml
tools:
  - subAgent:
      name: log-searcher
      description: Search application logs for a time range and a query string.
      templateRef:
        name: log-search-agent
      mode: Handoff
```

Every field except `mode` is required. For the complete schema, see the [API reference](../../reference/api-reference.md#subagenttoolbinding).

| Field                       | Description                                                                                                                                                                    |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `subAgent.name`             | The name that the model sees for this binding.                                                                                                                                 |
| `subAgent.description`      | The text that tells the parent agent when to route work here.                                                                                                                  |
| `subAgent.templateRef.name` | The AgentTemplate to bind, in the same namespace.                                                                                                                              |
| `subAgent.mode`             | Optional. How the parent runs the bound agent. `Handoff`, the default, transfers the conversation to the bound agent. `AsTool` returns the bound agent’s result to the parent. |

kagent compiles the bound template into the parent agent’s own configuration and runs it inside the parent’s Actor**Actor**The sandboxed unit of compute, provided by Agent Substrate, that runs a Session's conversation loop. Every Session is backed by one.[Learn more](../../overview/core-concepts.md#actor), so the two agents share one sandbox. A bound template is not an MCP server and does not have an endpoint of its own. A bound template also does not need an Agent**Agent**A Kubernetes custom resource that pairs one AgentTemplate with one Harness. Each side takes either an inline spec or a reference to an existing resource, and the controller compiles the pair into a revision.[Learn more](../../overview/core-concepts.md#agent) resource because the parent’s Agent runs it.

By default, a subagent binding hands over the conversation rather than returning an answer. The parent’s model transfers the turn to the bound agent, which then answers it and keeps answering the turns that follow in the same conversation. The parent does not receive the bound agent’s output. For a worked example, see <a href="../../tutorials/connect-agents/delegate-work-to-another-agent.md" target="_blank">Agent delegation</a>.

To have the parent collect results instead, set `mode` to `AsTool`. Each call then runs the bound agent inside the parent’s Actor with no history from the parent’s conversation, and returns its result to the parent. The parent can summarize that result or combine it with another agent’s result. The bound agent cannot ask a person for input or approval, so kagent rejects an `AsTool` binding whose agent binds an MCP server that sets `requireApproval`. The `kagent` harness implements `AsTool`, and a BYO image must implement the binding itself. The `codex` and `claude` harnesses do not support `AsTool`, and kagent rejects the binding. An `AsTool` binding also cannot be combined with in-process STS token exchange. In the UI, `AsTool` appears as **Return result to parent**.

{% hint style="info" %}
Dedicated subagents, which would give a bound agent its own Harness, Session, and Actor, are not part of the served API. The `subAgent.agentRef` field that would select one is unavailable, so `templateRef` is the only binding that you can write.
{% endhint %}

### Subagent tree rules

A bound agent runs inside its parent, so kagent constrains the shape of the resulting tree. kagent rejects a violation while it compiles the Agent, before any revision exists.

* **One level of nesting.** A bound agent cannot bind another agent.
* **No cycles.** An AgentTemplate cannot reach itself through a chain of bindings.
* **No reuse within one tree.** The same AgentTemplate cannot appear twice in the same tree.
* **Unique binding names.** Two bindings on one AgentTemplate cannot share a `name`.

When kagent rejects a tree, the Agent’s `Compatible` condition becomes `False`. The condition reports the reason `UnsupportedConfiguration`, and its message identifies the rule that failed. A binding that names an AgentTemplate that does not exist fails before any rule is checked, so the Agent’s `ResolvedRefs` condition reports `ReferenceResolutionFailed` instead. Read the conditions in the output of the following command.

```sh
kubectl get agent <name> -n <namespace> \
  -o jsonpath='{range .status.conditions[*]}{.type}{"="}{.status}{" "}{.reason}{": "}{.message}{"\n"}{end}'
```

The Claude and Codex harnesses add restrictions. A bound agent cannot have tools, skills, or plugins of its own, and must use the same model provider and authentication as its parent. A tree that compiles on the kagent harness can therefore fail after you move it to a Harness that runs Claude or Codex.

[Skills](skills.md)
