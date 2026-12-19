# Version support

Review what a kagent release includes, which Kubernetes version it is tested against, and which upgrades are supported.

Only the latest kagent release is supported. The versions on this page apply to that release.

## What a kagent release includes

A kagent release depends on Agent Substrate**Agent Substrate**The runtime that kagent runs agents on. It multiplexes many sandboxed Actors onto a smaller pool of pre-started Workers, suspending idle ones to snapshots.[Learn more](../overview/agent-substrate-architecture.md) and on the kagent-tools subchart, each on its own release cadence. Because a kagent release pins one version of each, the pinned versions are the combination that kagent is built and tested against.

| Component       | Version | What it provides                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| kagent          | 1.1.0   | The controller, the gRPC API, and the agent runtimes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Agent Substrate | 1.1.0   | The Actor**Actor**The sandboxed unit of compute, provided by Agent Substrate, that runs a Session's conversation loop. Every Session is backed by one.[Learn more](../overview/core-concepts.md#actor) runtime that every agent runs on, including sandboxing, snapshots, and the WorkerPool**WorkerPool**A Kubernetes custom resource declaring how many Workers to keep running and which sandbox class they use. An operator must provision one before any Agent can compile.[Learn more](../overview/agent-substrate-architecture.md#workers-and-workerpools). |
| kagent-tools    | 0.3.0   | The bundled tool server that the built-in RemoteMCPServer points at.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

{% hint style="warning" %}
Do not upgrade Agent Substrate independently of kagent. Substrate folds schema changes into a single baseline migration before its own release, so an existing database keeps its recorded schema version and never applies the change. The cluster then looks healthy, agents answer normally, and every checkpoint operation fails at runtime against a table that was renamed. Install the substrate version that your kagent release pins.
{% endhint %}

## Kubernetes versions

kagent’s CI tests one Kubernetes minor version at a time rather than a matrix, so there is a single tested version rather than a supported range.

kagent’s CI tests against Kubernetes 1.37 today. That version is sourced from `KIND_IMAGE_VERSION` in the <a href="https://github.com/kagent-dev/kagent/blob/main/Makefile" target="_blank">kagent Makefile</a>, which pins the <a href="https://hub.docker.com/r/kindest/node" target="_blank">kindest/node</a> image that <a href="https://github.com/kagent-dev/kagent/blob/main/.github/workflows/ci.yaml" target="_blank">CI</a> uses.

Other Kubernetes versions are not exercised in CI and are not guaranteed to work. kagent’s Kubernetes client libraries generally follow the <a href="https://github.com/kubernetes/client-go#compatibility-matrix" target="_blank">client-go version skew policy</a>.

## Release support and compatibility

kagent 1.0 is a deliberate clean break from the 0.10.x line, and the compatibility promises start rather than continue at 1.0.

| Upgrade path                         | Supported                                                                                                                     |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| 0.10.x to 1.0 in place               | No. An existing 0.10.x database requires a new PostgreSQL database, because there is no migration bridge.                     |
| 1.0 back to 0.10.x                   | No. Downgrade across the 1.0 boundary is unsupported.                                                                         |
| 1.0 forward to a later minor release | Yes. From 1.0 onward, migrations are append-only and each minor release retains compatibility with the previous release line. |

Moving from 0.10.x therefore means standing up a new installation and recreating your resources on it, rather than running `helm upgrade`. For the procedure, see [Upgrade from 0.x](../operations/run-and-maintain/upgrade-from-0.x.md#in-place-upgrade-blockers). For the resources that 1.0 replaces or removes, see [Release notes](../release-notes/1.0.md#removed-and-replaced-resources).

[FAQs](frequently-asked-questions.md)[Community and contributing](community-and-contributing.md)
