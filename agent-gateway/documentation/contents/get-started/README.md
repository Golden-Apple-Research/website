# Get started

Install and run agentgateway, or route traffic to MCP, LLM, or HTTP backends.

Get started with agentgateway on Kubernetes. Install the control plane, or jump to a quick start that routes traffic to the backend you need.

{% hint style="success" %}
Want your AI coding assistant to set up agentgateway for you? Install the [skill for AI assistants](skill-for-ai-assistants.md), which teaches Claude Code, Codex, and other assistants how to install, configure, and verify agentgateway.
{% endhint %}

## Before you begin

These guides assume you have a Kubernetes cluster, `kubectl`, and `helm`. For quick testing, you can use <a href="https://kind.sigs.k8s.io/" target="_blank">Kind</a>.

```sh
kind create cluster
```

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Skill for AI assistants</strong></td><td>Install a skill that teaches your AI coding assistant, such as Claude Code or Codex, to set up, …</td><td><a href="skill-for-ai-assistants.md">skill-for-ai-assistants.md</a></td></tr><tr><td><strong>Install agentgateway</strong></td><td>Install the agentgateway control plane in your Kubernetes cluster.</td><td><a href="install-agentgateway.md">install-agentgateway.md</a></td></tr><tr><td><strong>LLM (OpenAI)</strong></td><td>Expose OpenAI models through agentgateway on Kubernetes and send a chat completion request.</td><td><a href="llm-openai.md">llm-openai.md</a></td></tr><tr><td><strong>MCP servers</strong></td><td>Connect to an MCP server and try tools with agentgateway on Kubernetes.</td><td><a href="mcp-servers.md">mcp-servers.md</a></td></tr><tr><td><strong>Non-agentic HTTP</strong></td><td>Route HTTP traffic to a backend such as httpbin with agentgateway on Kubernetes.</td><td><a href="non-agentic-http.md">non-agentic-http.md</a></td></tr></tbody></table>

[About](../about/)
