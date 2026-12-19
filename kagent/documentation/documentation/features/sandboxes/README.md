# Sandboxes

## Sandboxes

Run commands and work with files in isolated scratch environments that people, applications, and agents create on demand.

## Sandboxes

Run commands and work with files in isolated scratch environments that people, applications, and agents create on demand.

A kagent Sandbox**Sandbox**A kagent runtime that provides an isolated scratch environment for running commands and working with files. Created from a SandboxTemplate, it belongs to its caller, expires on a timer, and has no outbound network access unless an EgressPolicy allows it.[Learn more](about-sandboxes.md) is an isolated scratch environment that you create on demand, run commands in, and then delete or let expire. Each Sandbox runs on [Agent Substrate](../../overview/agent-substrate-architecture.md) behind the same isolation boundary as an agent, and it has no outbound network access unless you grant it.

Use a Sandbox when something other than an agent’s own harness needs a place to run code. Examples include a model’s generated script, a test that must not change the host, or a tool call that an agent sends from outside the cluster. A person reaches a Sandbox through the `kagent` CLI, an application through gRPC, and an agent through the kagent Model Context Protocol (MCP) server.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>About sandboxes</strong></td><td>Learn what a Sandbox is, when to use one instead of an agent, and how its lifecycle, storage, …</td><td><a href="about-sandboxes.md">about-sandboxes.md</a></td></tr><tr><td><strong>Set up sandbox templates</strong></td><td>Turn on Sandboxes in your installation, choose a tools image, and create the SandboxTemplate that …</td><td><a href="set-up-sandbox-templates.md">set-up-sandbox-templates.md</a></td></tr><tr><td><strong>Run commands with the CLI</strong></td><td>Create a Sandbox, run commands, move files in and out, and suspend, resume, and delete it with the …</td><td><a href="run-commands-with-the-cli.md">run-commands-with-the-cli.md</a></td></tr><tr><td><strong>Give an agent a sandbox</strong></td><td>Bind the kagent MCP server’s sandbox tools to an agent, so that the agent can run the code that it …</td><td><a href="give-an-agent-a-sandbox.md">give-an-agent-a-sandbox.md</a></td></tr><tr><td><strong>Use sandboxes with the gRPC API</strong></td><td>Create a Sandbox, write a file, run a process, and stream its output from your own application by …</td><td><a href="use-sandboxes-with-the-grpc-api.md">use-sandboxes-with-the-grpc-api.md</a></td></tr><tr><td><strong>Host sandboxes for Claude Managed Agents</strong></td><td>Run the code execution sandboxes of Claude Managed Agents on your own cluster, while Anthropic hosts …</td><td><a href="host-sandboxes-for-claude-managed-agents.md">host-sandboxes-for-claude-managed-agents.md</a></td></tr></tbody></table>

[Policies](../egress-policies.md)[UI](../ui/)
