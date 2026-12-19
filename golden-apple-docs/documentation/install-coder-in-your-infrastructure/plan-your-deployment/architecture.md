# Architecture

<details>

<summary>On this page</summary>



</details>

The Coder deployment model is flexible and offers various components that platform administrators can deploy and scale depending on their use case. This page describes possible deployments, challenges, and risks associated with them.

{% tabs %}
{% tab title="Community and Premium editions" %}
<img src="https://coder.com/docs/images/single-region-architecture.png" alt="Single Region Architecture Diagram" height="920" width="1227">
{% endtab %}

{% tab title="Multi-Region Premium edition" %}
<img src="../../.gitbook/assets/architecture multi region.png" alt="Multi Region Architecture Diagram" height="7730" width="5780">
{% endtab %}
{% endtabs %}

## Primary components <a href="#primary-components" id="primary-components"></a>

### coderd <a href="#coderd" id="coderd"></a>

`coderd` is the process that runs the control plane, started with `coder server`. It is a thin API that connects workspaces, provisioners and users. `coderd` stores its state in Postgres and is the only component that communicates with Postgres.

It offers:

* Dashboard (UI)
* HTTP API
* Dev URLs (HTTP reverse proxy to workspaces)
* Workspace Web Applications (for example, for easy access to `code-server`)
* Agent registration

### provisionerd <a href="#provisionerd" id="provisionerd"></a>

_provisionerd_ is the execution context for infrastructure modifying providers. At the moment, the only provider is Terraform (running `terraform`).

By default, the control plane runs multiple provisioner daemons. [External provisioners](../operate-and-maintain/external-provisioners.md) can be added for security or scalability purposes.

### Workspaces <a href="#workspaces" id="workspaces"></a>

At the highest level, a workspace is a set of cloud resources. These resources can be VMs, Kubernetes clusters, storage buckets, or whatever else Terraform lets you dream up.

The resources that run the workspace agent are described as _computational resources_, while those that don't are called _peripheral resources_.

Each resource can also be _persistent_ or _ephemeral_ depending on whether they're destroyed on workspace stop.

### Agents <a href="#agents" id="agents"></a>

A workspace agent is the Coder process that runs within a user's remote workspace. It provides a consistent interface for `coderd` and clients to communicate with workspaces regardless of operating system, architecture, or cloud.

It offers the following services along with much more:

* SSH
* Port forwarding
* Liveness checks
* `startup_script` automation

Templates are responsible for [creating and running agents](../../templates/extend-templates/#workspace-agents) within workspaces.

## Service Bundling <a href="#service-bundling" id="service-bundling"></a>

While `coderd` and Postgres can be orchestrated independently, our default installation paths bundle them all together into one system service. It's perfectly fine to run a production deployment this way, but there are certain situations that necessitate decomposition:

* Reducing global client latency (distribute `coderd` and centralize database)
* Achieving greater availability and efficiency (horizontally scale individual services)

## Data Layer <a href="#data-layer" id="data-layer"></a>

### PostgreSQL (Recommended) <a href="#postgresql-recommended" id="postgresql-recommended"></a>

While `coderd` runs a bundled version of PostgreSQL, we recommend running an external PostgreSQL 13+ database for production deployments.

A managed PostgreSQL database, with daily backups, is recommended:

* For AWS: Amazon Relational Database Service (RDS) for PostgreSQL (preferably using [RDS Identity and Access Management (IAM) authentication](../../reference/command-line/coder-server.md#--postgres-auth)).
* For Azure: Azure Database for PostgreSQL
* Flexible Server For GCP: Cloud SQL for PostgreSQL

Learn more about database requirements: [Database Health](../../administration/monitor-coder/deployment-health.md#database)

### Git Providers (Recommended) <a href="#git-providers-recommended" id="git-providers-recommended"></a>

Users will likely need to pull source code and other artifacts from a git provider. The Coder control plane and workspaces will need network connectivity to the git provider.

* [GitHub Enterprise](../../administration/external-authentication.md#github-enterprise)
* [GitLab](../../administration/external-authentication.md#gitlab-self-managed)
* [BitBucket](../../administration/external-authentication.md#bitbucket-server)
* [Other Providers](../../administration/external-authentication.md#self-managed-git-providers)

### Artifact Manager (Optional) <a href="#artifact-manager-optional" id="artifact-manager-optional"></a>

Workspaces and templates can pull artifacts from an artifact manager, such as JFrog Artifactory. This can be configured on the infrastructure level, or in some cases within Coder:

* Tutorial: [JFrog Artifactory and Coder](/broken/pages/d63f653f3a9922869c1da4dc4427ce63555de3d3)

### Container Registry (Optional) <a href="#container-registry-optional" id="container-registry-optional"></a>

If you prefer not to pull container images for the control plane (`coderd`, `provisionerd`) and workspaces from public container registry (Docker Hub, GitHub Container Registry) you can run your own container registry with Coder.

To shorten the provisioning time, it is recommended to deploy registry mirrors in the same region as the workspace nodes.

## Governance Layer <a href="#governance-layer" id="governance-layer"></a>

The governance layer provides centralized oversight and policy enforcement for AI-powered development within Coder workspaces.

### AI Gateway <a href="#ai-gateway" id="ai-gateway"></a>

AI Gateway is a centralized feature that sits between coding agents and large language model (LLM) providers such as OpenAI and Anthropic. Users authenticate through Coder instead of managing separate provider API keys. All prompts, token usage, and tool invocations are recorded for compliance and cost tracking.

AI Gateway supports 2 deployment topologies:

* **Embedded:** `coderd` runs the AI Gateway data plane in the same process.
* **Standalone:** gateway replicas run outside `coderd`, serve AI traffic, and send requests directly to upstream providers.

Standalone replicas have no authoritative database state. They keep ephemeral provider snapshots, caches, and metrics in memory, and can optionally write API dumps to local disk. `coderd` is the source of truth and the only component that writes AI Gateway state to the database. Each replica maintains a control connection to `coderd` for Coder API key validation, provider configuration, and AI session recording, and becomes unready when that connection is unavailable.

Refer to [AI Gateway](../../ai-governance/ai-gateway/) and [standalone deployment](/broken/pages/b0668693160a9d89ea974fae65c52208eaf07da5) for configuration and operational guidance.

### Agent Firewall <a href="#agent-firewall" id="agent-firewall"></a>

Agent Firewall is a process-level firewall that restricts and audits network access for AI agents running in workspaces. It enforces allowlist-based policies controlling which domains, HTTP methods, and URL paths agents can reach, while streaming audit logs to the Coder control plane for centralized monitoring.

Learn more: [Agent Firewall](../../ai-governance/ai-gateway/agent-firewall/)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/plan/architecture.md" target="_blank">Edit on GitHub</a>
