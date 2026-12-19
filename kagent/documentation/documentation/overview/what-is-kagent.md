# What is kagent?

## What is kagent?

Understand what the kagent platform is and its core purpose.

## What is kagent?

Understand what the kagent platform is and its core purpose.

Agent Substrate

kagent is an open-source, Kubernetes-native platform for running AI agents. It defines an agent’s runtime and behavior as ordinary Kubernetes custom resources, governed by the same GitOps and observability that you already use for your other workloads, and runs each agent’s conversation inside [Agent Substrate](agent-substrate-architecture.md), a sandboxed, suspend-and-resume compute layer built for bursty, mostly idle agent workloads. kagent works with every major large language model (LLM) provider. Agents run on kagent’s own Go and Python engines, which build on Google’s Agent Development Kit (ADK), on the Codex or Claude coding agents, or on an image of your own.

kagent was created at <a href="https://www.solo.io/" target="_blank">Solo.io</a> in 2025 and is a <a href="https://www.cncf.io/" target="_blank">Cloud Native Computing Foundation</a> sandbox project.

### How kagent works

Unlike a traditional chatbot, kagent uses advanced reasoning and iterative planning to autonomously handle multi-step problems in cloud-native environments. It turns AI insight into concrete action, helping teams tackle common operational challenges such as:

* Diagnosing connectivity issues across multiple service hops
* Troubleshooting application performance degradation
* Automating alert generation from Prometheus metrics
* Debugging Gateway and HTTPRoute configurations
* Managing progressive rollouts with Argo Rollouts

### Core model

kagent 1.0 separates an agent’s capabilities from its runtime, then runs the two together as a conversation:

* A **Harness** and an **AgentTemplate** are the Kubernetes custom resources you author. Together they say how an agent is allowed to run and what it can do.
* An **Agent** pairs one of each, and a **Session** is a running conversation with that Agent, backed by an **Actor** on Agent Substrate.

[Core concepts](core-concepts.md) define each of these in detail, and the [architecture](kagent-architecture.md) walks through how they connect end to end.

Kubernetes role-based access control (RBAC) governs who can author these resources with `kubectl`. The kagent gRPC API reaches the same resources by a second path, and the open source build authorizes every caller that reaches that endpoint. For what each path establishes, see [Identity](../operations/substrate-runtime/identity.md#the-kagent-control-plane).

### Benefits

kagent addresses the growing complexity of cloud-native operations by:

* Automating routine troubleshooting and operational tasks.
* Reducing the need for specialist intervention in common scenarios.
* Enabling teams to formalize and share their operational expertise.
* Providing a platform for building and sharing custom AI agents.

### Platform features

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><strong>Agent lifecycle via CRDs</strong></td><td>Define, version, and roll out Harnesses and AgentTemplates with kubectl and GitOps, the same workflow as every other workload.</td></tr><tr><td><strong>Sandboxed by default</strong></td><td>Every Session runs on a Substrate Actor, isolated from the host kernel by a gVisor sandbox. Run untrusted, model-directed code safely.</td></tr><tr><td><strong>Suspend and resume</strong></td><td>Idle Sessions suspend and free their compute, then resume on demand. Run far more agents than you have capacity for at any one moment.</td></tr><tr><td><strong>Checkpoints</strong></td><td>Pin a snapshot of a conversation at a turn boundary so that Agent Substrate keeps the state for inspection and retention.</td></tr><tr><td><strong>Pluggable agent runtimes</strong></td><td>A Harness selects the engine behind an agent: kagent's own Go engine, Codex, Claude, or any image of your own that speaks kagent's A2A contract.</td></tr><tr><td><strong>Tools over MCP</strong></td><td>Bind an agent to any Model Context Protocol (MCP) server with a RemoteMCPServer resource. An installation registers two servers already, including 124 tools for Kubernetes, Helm, Istio, and Argo Rollouts.</td></tr><tr><td><strong>Agent tools</strong></td><td>Bind another AgentTemplate as a tool, so an agent can hand work to a specialist. A Shared binding nests that agent inside its parent's Actor, one level deep.</td></tr><tr><td><strong>Long-term memory</strong></td><td>Persistent, vector-backed memory across sessions. Agents remember context, not just the last prompt.</td></tr><tr><td><strong>Human-in-the-loop</strong></td><td>Tool approval gates and agent-initiated questions keep a person in control of consequential actions.</td></tr><tr><td><strong>Agent2Agent (A2A)</strong></td><td>Agents talk to callers, and to each other, over the A2A protocol.</td></tr><tr><td><strong>Skills and plugins</strong></td><td>Load skills and plugins from an Open Container Initiative (OCI) registry, Git, or S3 at startup.</td></tr><tr><td><strong>Prompt templates</strong></td><td>Reusable prompt fragments stored as ConfigMaps. Keep system prompts consistent across agents.</td></tr><tr><td><strong>Observability</strong></td><td>OpenTelemetry tracing, structured logs, and an optional Prometheus metrics endpoint, with control plane traces carrying the Actor that they belong to.</td></tr></tbody></table>

### Enterprise distributions

Check out <a href="https://www.solo.io/products/kagent" target="_blank">Solo Enterprise for kagent</a>, a comprehensive agent management interface for creating, validating, debugging, deploying, and monitoring AI agents across federated Kubernetes clusters. Solo Enterprise for kagent adds enterprise-grade capabilities on top of the kagent open source project, including advanced management features, observability tools, and multicluster federation support.

### Getting started

To start using kagent, follow the [Quickstart](../../get-started/quickstart.md). It installs kagent on a local kind cluster in a few commands. Then [build your first agent](../../get-started/build-your-first-agent.md). For a deeper understanding of how the pieces fit together, see [kagent architecture](kagent-architecture.md).

Ready to contribute? Visit the <a href="https://github.com/kagent-dev" target="_blank">GitHub repository</a> to learn how you can help expand the ecosystem of cloud-native AI agents.

### Community

Join the kagent community!

* Explore the repositories on <a href="https://github.com/kagent-dev" target="_blank">GitHub</a>.
* Join the discussion in the #kagent channel on CNCF Slack.
* Check the [FAQ](../reference/frequently-asked-questions.md) for common questions.
* Follow the <a href="https://github.com/kagent-dev/kagent/blob/main/README.md#roadmap" target="_blank">feature roadmap</a> for upcoming developments.

[Core concepts](core-concepts.md)
