# Frequently asked questions

Find answers to common questions about kagent, its core resources, and what changed in the 1.0 release.

## How do I get started with kagent?

Install kagent first, with a WorkerPool**WorkerPool**A Kubernetes custom resource declaring how many Workers to keep running and which sandbox class they use. An operator must provision one before any Agent can compile.[Learn more](../overview/agent-substrate-architecture.md#workers-and-workerpools) provisioned, by following [Install kagent](../install-kagent/). Then work through [Your first agent](../tutorials/build-and-configure/your-first-agent.md). That guide applies a Harness, an AgentTemplate, and an Agent, then holds a conversation with that Agent. Those three resources and that conversation are the model that the rest of these docs assume. [Your first MCP tool](../tutorials/add-tools-and-skills/your-first-mcp-tool.md) then gives that agent a tool.

## What makes kagent different from other agent frameworks?

kagent is declarative and Kubernetes-native. You author an agent’s runtime and behavior as custom resources and let the controller reconcile them, rather than writing code that drives a model through each step. Those resources are then governed by the same role-based access control (RBAC), GitOps, and observability as your other workloads. [What is kagent?](../overview/what-is-kagent.md) covers the platform in full.

## What is the difference between a Harness and an AgentTemplate?

A Harness**Harness**A Kubernetes custom resource defining how an agent is allowed to run: which harness executes the agent, its workload image, and its WorkerPool and snapshot storage. An Agent pairs it with the AgentTemplate that it runs.[Learn more](../overview/core-concepts.md#harness) defines how an agent is allowed to run: its runtime, workload image, WorkerPool**WorkerPool**A Kubernetes custom resource declaring how many Workers to keep running and which sandbox class they use. An operator must provision one before any Agent can compile.[Learn more](../overview/agent-substrate-architecture.md#workers-and-workerpools), snapshot storage, and which templates it accepts. An AgentTemplate**AgentTemplate**A Kubernetes custom resource defining what an agent does: its model, system prompt, tools, skills, and plugins. It runs only once an Agent pairs it with a Harness.[Learn more](../overview/core-concepts.md#agenttemplate) defines what an agent does: its model, system prompt, tools, skills, and plugins. Separating the two lets a platform team own the runtime while an application team owns the behavior. Neither resource runs anything on its own, because an agent exists only once a Harness accepts a template. For the full definition of each resource and the fields that it carries, see [Core concepts](../overview/core-concepts.md#harness).

## Is a Harness the same as 0.x’s AgentHarness?

No. The two share part of a name and nothing else. 0.x’s `AgentHarness` provisions OpenClaw or Hermes coding-agent sandboxes, while 1.0’s `Harness` governs how any agent is allowed to run. Read `Harness` as a new resource rather than a renamed one.

## What is a Session?

A Session**Session**A running conversation with one Agent. Unlike the resources it is built from, a Session is not a Kubernetes resource: kagent's gRPC API creates it and its PostgreSQL database tracks it.[Learn more](../overview/core-concepts.md#session) is one running conversation with an Agent**Agent**A Kubernetes custom resource that pairs one AgentTemplate with one Harness. Each side takes either an inline spec or a reference to an existing resource, and the controller compiles the pair into a revision.[Learn more](../overview/core-concepts.md#agent). Unlike the three resources it is built from, a Session is not a Kubernetes custom resource. kagent’s gRPC API creates it, kagent’s database tracks it, and an Actor**Actor**The sandboxed unit of compute, provided by Agent Substrate, that runs a Session's conversation loop. Every Session is backed by one.[Learn more](../overview/core-concepts.md#actor) on Agent Substrate**Agent Substrate**The runtime that kagent runs agents on. It multiplexes many sandboxed Actors onto a smaller pool of pre-started Workers, suspending idle ones to snapshots.[Learn more](../overview/agent-substrate-architecture.md) runs it. One Agent can back many concurrent Sessions, each with its own transcript**Transcript**The record of a Session's conversation, held server-side and append-only. It survives the Actor suspending between turns, and a resumed runtime cannot shrink it..

## How does suspend and resume work?

Agent conversations are mostly idle, so Agent Substrate does not hold a pod open between turns. When a turn ends, it writes the Actor’s memory and filesystem to a snapshot**Snapshot**The stored state that an Actor suspends to, held in object storage. Resuming restores the Actor from its most recent snapshot, which is what makes suspending idle agents cheap.[Learn more](../operations/substrate-runtime/suspend-and-resume.md#what-a-snapshot-captures) and releases the capacity that it held on its Worker**Worker**A pre-started, sandboxed pod that hosts at most one Actor at a time. Actors are multiplexed across a pool of Workers over time.[Learn more](../overview/agent-substrate-architecture.md#workers-and-workerpools). The next message restores that snapshot onto whichever Worker has room, and the conversation continues where it stopped. [Suspend and resume](../operations/substrate-runtime/suspend-and-resume.md) covers the lifecycle, what a snapshot captures, and how checkpoints**Checkpoint**A durable pin on the snapshot that a Session most recently suspended to, and a record of how far its transcript had advanced. Not a new state: tagging copies the snapshot so that Agent Substrate does not collect it, and a second Session can be forked from it.[Learn more](../operations/substrate-runtime/suspend-and-resume.md#checkpoints) pin one.

## How is 1.0 different from 0.x?

1.0 changes how agents run and how you declare them. Agents no longer run as long-lived Deployments; each conversation runs as a sandboxed Actor on Agent Substrate that suspends between turns. The single 0.x `Agent` resource is replaced by an AgentTemplate, a Harness, and a new `Agent` that pairs them. `ToolServer` is replaced by RemoteMCPServer**RemoteMCPServer**A Kubernetes custom resource pointing at a Model Context Protocol server that the cluster can reach. It is the only server kind that an AgentTemplate tool binding accepts.[Learn more](../features/skills-and-mcp/about-tools.md#mcp-tools). The API group moves from `kagent.dev/v1alpha2` to `api.kagent.dev/v1alpha3`.

1.0 has no in-place upgrade path. An existing 0.10.x installation has no migration bridge to 1.0, so moving to 1.0 means standing up a new installation and recreating your resources on it. For the procedure, see [Upgrade from 0.x](../operations/run-and-maintain/upgrade-from-0.x.md). [Version support](version-support.md#release-support-and-compatibility) records which upgrade paths are supported, and the <a href="../release-notes/1.0.md#removed-and-replaced-resources" target="_blank">release notes</a> list the breaking changes.

## How do I report a bug or request a feature?

Open an issue on the <a href="https://github.com/kagent-dev/kagent/issues" target="_blank">kagent GitHub repository</a>. For a bug, include your kagent version, the resources that reproduce it, and the controller logs. [Debug](../operations/run-and-maintain/debug.md#collect-logs) covers how to collect those.

## How do I contribute to kagent?

Start with the <a href="https://github.com/kagent-dev/kagent/blob/main/CONTRIBUTING.md" target="_blank">contribution guide</a>, then open a pull request. [Community and contributing](community-and-contributing.md) collects the repository, the roadmap, and the project’s Discord.

[Tools ecosystem](tools-ecosystem.md)[Version support](version-support.md)
