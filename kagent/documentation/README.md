# kagent

## kagent

Explore concepts, guides, and reference docs for running declarative AI agents on Kubernetes with Agent Substrate, from install through day-two operations.

## Run Agent Substrate with kagent

[Quickstart ](get-started/quickstart.md)[Setup ](documentation/install-kagent/)[Tutorials](documentation/tutorials/)

### What is kagent?

kagent and Agent Substrate run AI agents on Kubernetes together. Agent Substrate is the runtime: it gives every agent its own sandbox, puts it to sleep while it waits, and wakes it in less than 500 milliseconds. kagent is the control plane on top, so platform teams get one place to deploy, manage, and govern the agents that Agent Substrate runs.

<a href="documentation/overview/what-is-kagent.md" target="_blank">Learn more →</a>

### Get started

Install kagent with the Quickstart, and build your first agent. From there, give it tools, a schedule, or an approval step.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Quickstart</strong></td><td>Start here. Install kagent and Agent Substrate with one command.</td><td><a href="get-started/quickstart.md">quickstart.md</a></td></tr><tr><td><strong>Build your first agent</strong></td><td>Create an agent, talk to it, move it to another model, and share its behavior.</td><td><a href="get-started/build-your-first-agent.md">build-your-first-agent.md</a></td></tr><tr><td><strong>Add an MCP server</strong></td><td>Give any agent tools from a server.</td><td><a href="documentation/tutorials/add-tools-and-skills/add-an-mcp-server.md">add-an-mcp-server.md</a></td></tr><tr><td><strong>Schedule an agent</strong></td><td>Run an agent automatically.</td><td><a href="documentation/tutorials/build-and-configure/schedule-an-agent.md">schedule-an-agent.md</a></td></tr><tr><td><strong>Human in the loop</strong></td><td>Make an agent ask before it runs a tool.</td><td><a href="documentation/tutorials/build-and-configure/human-in-the-loop.md">human-in-the-loop.md</a></td></tr><tr><td><strong>Tutorials</strong></td><td>Every use case and single-task tutorial.</td><td><a href="documentation/tutorials/">tutorials</a></td></tr></tbody></table>

### Popular use cases

Real agents, each built from start to finish. Each use case takes you from an empty installation to an agent that you can use. For more, see [Use cases](documentation/tutorials/use-cases/).

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Build a sandbox coding agent</strong></td><td>An agent that writes Python, runs it in an isolated Sandbox, reports the output, and cleans up after itself.</td><td><a href="documentation/tutorials/use-cases/build-a-sandbox-coding-agent.md">build-a-sandbox-coding-agent.md</a></td></tr><tr><td><strong>Build a K8s SRE</strong></td><td>An agent that reads the cluster on its own to find out what is wrong, and asks for your approval before it changes anything.</td><td><a href="documentation/tutorials/use-cases/build-a-k8s-sre.md">build-a-k8s-sre.md</a></td></tr><tr><td><strong>Build a personal AI assistant</strong></td><td>An assistant with a personality of its own, a weather tool, and a morning routine that runs without you asking.</td><td><a href="documentation/tutorials/use-cases/build-a-personal-ai-assistant.md">build-a-personal-ai-assistant.md</a></td></tr><tr><td><strong>Build a scheduled agent</strong></td><td>An agent that writes a cluster health report every day and leaves it for you to read.</td><td><a href="documentation/tutorials/use-cases/build-a-scheduled-agent.md">build-a-scheduled-agent.md</a></td></tr><tr><td><strong>Build a CVE agent</strong></td><td>An agent that reads the CISA catalog of exploited vulnerabilities and reports the newest entries.</td><td><a href="documentation/tutorials/use-cases/build-a-cve-agent.md">build-a-cve-agent.md</a></td></tr><tr><td><strong>Build a documentation agent</strong></td><td>An agent that searches your own documentation, crawled into a vector database and served over MCP.</td><td><a href="documentation/tutorials/use-cases/build-a-documentation-agent.md">build-a-documentation-agent.md</a></td></tr></tbody></table>

### What’s new in 1.0?

kagent 1.0 moves the runtime from Kubernetes Deployments to <a href="https://github.com/agent-substrate/substrate" target="_blank">Agent Substrate</a>, introducing Harness, AgentTemplate, and Agent as the new API surface, with a Session for each running conversation. For a summary of what changed in 1.0, see the [Release notes](documentation/release-notes/1.0.md#100).
