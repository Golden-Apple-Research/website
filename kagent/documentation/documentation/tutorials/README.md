# Tutorials

## Tutorials

Learn kagent by building, with use cases to follow from start to finish, short tutorials for single tasks, and examples that put several features together.

## Learn kagent by building

Pick a use case and follow it from an empty installation to a working agent, or go straight to the one task that you need.

[Start with a personal AI assistant](use-cases/build-a-personal-ai-assistant.md)

### Use cases

Real agents, each built from start to finish. Pick any one. If you are new to kagent, start with the personal AI assistant. To look up how a feature works rather than build with it, see [Features](../features/).

[Build a personal AI assistantAn assistant with a personality of its own, a weather tool, and a morning routine that runs without you asking.Best place to start ](use-cases/build-a-personal-ai-assistant.md)[Build a K8s SREAn agent that reads the cluster on its own to find out what is wrong, and asks for your approval before it changes anything.You learn: tool selection and approval ](use-cases/build-a-k8s-sre.md)[Build a sandbox coding agentAn agent that writes Python, runs it in an isolated Sandbox, reports the output, and cleans up after itself.You learn: sandbox templates and tools ](use-cases/build-a-sandbox-coding-agent.md)[Build a scheduled agentAn agent that writes a cluster health report every day and leaves it for you to read.You learn: schedules and run history ](use-cases/build-a-scheduled-agent.md)[Build a CVE agentAn agent that reads the CISA catalog of exploited vulnerabilities and reports the newest entries.You learn: built-in tools and outside access ](use-cases/build-a-cve-agent.md)[Build a documentation agentAn agent that searches your own documentation, crawled into a vector database and served over MCP.You learn: retrieval over MCP, from the command line](use-cases/build-a-documentation-agent.md)

Each tutorial in the following sections covers one task and takes a few minutes. Examples go further: each puts several features together, mostly from the command line.

### Build and configure

Create an agent, then change how and when it runs.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Build your first agent</strong></td><td>Create an agent, talk to it, move it to another model, and share its behavior.</td><td><a href="../../get-started/build-your-first-agent.md">build-your-first-agent.md</a></td></tr><tr><td><strong>Create a prompt library</strong></td><td>Keep reusable prompt text in one place.</td><td><a href="build-and-configure/create-a-prompt-library.md">create-a-prompt-library.md</a></td></tr><tr><td><strong>Schedule an agent</strong></td><td>Run an agent automatically.</td><td><a href="build-and-configure/schedule-an-agent.md">schedule-an-agent.md</a></td></tr><tr><td><strong>Human in the loop</strong></td><td>Make an agent ask before it runs a tool.</td><td><a href="build-and-configure/human-in-the-loop.md">human-in-the-loop.md</a></td></tr></tbody></table>

### Add tools and skills

Give an agent tools from an MCP server, and know-how that it can reuse.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Add an MCP server</strong></td><td>Register a server and give its tools to an agent.</td><td><a href="add-tools-and-skills/add-an-mcp-server.md">add-an-mcp-server.md</a></td></tr><tr><td><strong>Add a skill</strong></td><td>Package know-how as a skill and attach it.</td><td><a href="add-tools-and-skills/add-a-skill.md">add-a-skill.md</a></td></tr><tr><td><strong>Add a plugin</strong></td><td>Ship several skills together as one plugin.</td><td><a href="add-tools-and-skills/add-a-plugin.md">add-a-plugin.md</a></td></tr><tr><td><strong>Skills in depth</strong></td><td>Example: how skills load at run time, new versions, plugins, and troubleshooting.</td><td><a href="add-tools-and-skills/add-a-skill-to-an-agent.md">add-a-skill-to-an-agent.md</a></td></tr></tbody></table>

### Connect agents

Have agents hand work to each other, and call any agent over the Agent2Agent (A2A) protocol.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Delegate work to another agent</strong></td><td>Example: bind one AgentTemplate to another as a subagent tool.</td><td><a href="connect-agents/delegate-work-to-another-agent.md">delegate-work-to-another-agent.md</a></td></tr><tr><td><strong>Call an agent over A2A</strong></td><td>Example: read an Agent’s card, send it a message, and stream a reply.</td><td><a href="connect-agents/call-an-agent-over-a2a.md">call-an-agent-over-a2a.md</a></td></tr><tr><td><strong>Run your own agent image</strong></td><td>Example: run a BYO agent image on a byo Harness.</td><td><a href="connect-agents/run-your-own-agent-image.md">run-your-own-agent-image.md</a></td></tr></tbody></table>

### Run agents safely

Run code in isolation, see how Agent Substrate suspends and forks a Session, and control what an agent can reach.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Set up a sandbox template</strong></td><td>Create a template and run a command in a Sandbox.</td><td><a href="run-agents-safely/set-up-a-sandbox-template.md">set-up-a-sandbox-template.md</a></td></tr><tr><td><strong>Agent Substrate</strong></td><td>Example: suspend an Actor, checkpoint its state, and fork a Session.</td><td><a href="run-agents-safely/agent-substrate.md">agent-substrate.md</a></td></tr><tr><td><strong>Create a policy</strong></td><td>Create an egress policy and attach it.</td><td><a href="run-agents-safely/create-a-policy.md">create-a-policy.md</a></td></tr><tr><td><strong>Block PII in model requests</strong></td><td>Example: add an agentgateway prompt guard in front of a model.</td><td><a href="run-agents-safely/block-pii-in-an-agents-model-requests.md">block-pii-in-an-agents-model-requests.md</a></td></tr></tbody></table>

[Quickstart](../../get-started/quickstart.md)[Overview](../overview/)
