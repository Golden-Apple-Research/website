# Glossary

<details>

<summary>On this page</summary>



</details>

This glossary defines the Coder-specific terms and product names you encounter across the documentation. Each entry gives a short definition and, where it helps, links to the page that covers the term in depth.

{% hint style="warning" %}
Several Coder terms share the word "agent" but mean different things:

* [Coder Agents](glossary.md#coder-agents) is the AI product for delegating development work to coding agents.
* [Agent Relay](glossary.md#agent-relay) connects a cloud-hosted AI agent provider's hosted sessions to self-hosted workspaces. It is not Coder Agents.
* A [workspace agent](glossary.md#workspace-agent) is the process that runs inside a workspace to provide SSH, port forwarding, the web terminal, and other services.
* [`coder_agent`](glossary.md#coder_agent) is the Terraform resource in a template that declares a workspace agent.
{% endhint %}

## A <a href="#a" id="a"></a>

### ACP subagent <a href="#acp-subagent" id="acp-subagent"></a>

An external coding agent that receives delegated tasks from a Coder Agents chat. An Agent Client Protocol (ACP) adapter launches its harness inside the workspace and handles communication with Coder. Refer to [ACP subagents](../coder-agents/configure-acp-subagents.md).

### Agent API <a href="#agent-api" id="agent-api"></a>

The API a workspace agent uses to report logs, metrics, and activity. Refer to the [Agent API reference](sections.md).

### Agent Firewall <a href="#agent-firewall" id="agent-firewall"></a>

A process-level firewall that enforces domain and verb allowlists on AI agent processes inside a workspace and streams audit logs to `coderd`. It was previously named Agent Boundaries and uses a sandbox backend, `nsjail` by default or `landjail`. This feature requires a Premium license. Agent Firewall is being phased out. To sandbox AI agents, refer to [Sandbox agents](../templates/extend-templates/sandbox-agents.md). Refer to [Agent Firewall](../ai-governance/ai-gateway/agent-firewall/).

### Agent Relay <a href="#agent-relay" id="agent-relay"></a>

A feature that connects a supported cloud-hosted AI agent provider's hosted sessions to self-hosted [workspaces](glossary.md#workspace). The provider's orchestration and AI inference stay cloud-hosted. A worker process inside the workspace executes the agent's tool calls. In [beta](feature-stages.md#beta). This feature requires a Premium license. Refer to [Agent Relay](../agent-relay/).

### AI Gateway <a href="#ai-gateway" id="ai-gateway"></a>

A large language model (LLM) gateway in `coderd` that authenticates users, forwards traffic to providers such as OpenAI and Anthropic, audits prompts and tool invocations, and centralizes Model Context Protocol (MCP) administration. It was previously named AI Bridge and runs the `aibridged` component in memory inside `coderd`. This feature requires a Premium license. Refer to [AI Gateway](../ai-governance/ai-gateway/).

### AI Gateway Proxy <a href="#ai-gateway-proxy" id="ai-gateway-proxy"></a>

An HTTP proxy component, `aibridgeproxyd`, for AI clients that cannot override their base URL, such as GitHub Copilot. This feature requires a Premium license. Refer to [AI Gateway Proxy](/broken/pages/2d136f03e7287d2bc0e73a057c2a8cddffc04aca).

### AI Governance <a href="#ai-governance" id="ai-governance"></a>

Included with a Premium license, AI Governance unlocks AI Gateway and Agent Firewall. Refer to [AI Governance](../ai-governance/).

### Air-gapped deployment <a href="#air-gapped-deployment" id="air-gapped-deployment"></a>

A Coder installation that has no outbound internet access. Refer to [Air-gapped deployments](../install-coder-in-your-infrastructure/prepare-prerequisites/air-gapped-deployments.md).

### Audit logging <a href="#audit-logging" id="audit-logging"></a>

Structured logs of user and admin operations. This is a Premium feature. Refer to [Audit logs](../administration/security/audit-logs.md).

### Autostop requirement <a href="#autostop-requirement" id="autostop-requirement"></a>

A template or deployment setting that forcibly stops workspaces on a recurring cadence, for example to apply updates. Refer to [Workspace scheduling](/broken/pages/5c3a276e00a39f8ef0b0f47355cef4e3993de263).

## B <a href="#b" id="b"></a>

### Built-in roles <a href="#built-in-roles" id="built-in-roles"></a>

The roles Coder predefines at two scopes. Deployment roles such as Owner, User Admin, Template Admin, and Auditor apply across the deployment, and [organization roles](glossary.md#organization-roles) apply inside one organization. Refer to [Groups and roles](../administration/users/groups-and-roles.md).

## C <a href="#c" id="c"></a>

### CDE <a href="#cde" id="cde"></a>

Cloud development environment, the category of product that hosts development environments on remote infrastructure. A Coder workspace is a cloud development environment (CDE).

### Change management <a href="#change-management" id="change-management"></a>

The GitOps flow that stores templates in Git and pushes them through continuous integration and continuous delivery (CI/CD) with `coder templates push`. Refer to [Change management](../templates/work-with-templates/template-change-management.md).

### code-server <a href="#code-server" id="code-server"></a>

The Coder-maintained build of VS Code that runs in the browser. Refer to [code-server](../user-guides/access-your-workspace/code-server.md).

### Coder <a href="#coder" id="coder"></a>

The self-hosted platform that provisions and manages remote development environments, called workspaces, as code. `Coder`, the company and the product, is always capitalized.

### Coder Agents <a href="#coder-agents" id="coder-agents"></a>

The native, self-hosted AI product for delegating development work and research to coding agents. The agent loop runs in the control plane, and developers work through the dashboard or the Representational State Transfer (REST) API. Not to be confused with a [workspace agent](glossary.md#workspace-agent) or the [`coder_agent`](glossary.md#coder_agent) resource. Refer to [Coder Agents](../coder-agents/).

### Coder CLI <a href="#coder-cli" id="coder-cli"></a>

The single `coder` binary used for admin and user operations. The same binary runs inside a workspace as the workspace agent through `coder agent`. Refer to the [CLI reference](command-line/).

### Coder Connect <a href="#coder-connect" id="coder-connect"></a>

The Coder Desktop feature that runs a local tunnel so workspaces are reachable at `workspace-name.coder` hostnames. Refer to [Coder Desktop](../user-guides/coder-desktop/).

### Coder Desktop <a href="#coder-desktop" id="coder-desktop"></a>

A native desktop application that connects your machine to your workspaces so you can reach them by hostname and launch apps without configuring the CLI. Refer to [Coder Desktop](../user-guides/coder-desktop/).

### Coder extension for VS Code <a href="#coder-extension-for-vs-code" id="coder-extension-for-vs-code"></a>

The editor extension that connects VS Code, and forks such as Cursor and Devin Desktop (formerly Windsurf), to workspaces. Refer to [VS Code](../user-guides/access-your-workspace/visual-studio-code.md).

### Coder Validated Architecture <a href="#coder-validated-architecture" id="coder-validated-architecture"></a>

Coder's reference designs for sizing and deploying a control plane, known as the Coder Validated Architecture (CVA). Each design covers a user count, from 1,000 to 10,000, and prescribes a Kubernetes-based deployment with tested component sizes, so a deployment is easier to operate and troubleshoot. A CVA is guidance rather than a certification: it recommends an architecture, but it doesn't approve yours. Refer to [Coder Validated Architecture](../install-coder-in-your-infrastructure/plan-your-deployment/coder-validated-architecture.md).

### Coder Workspaces <a href="#coder-workspaces" id="coder-workspaces"></a>

The self-hosted platform capability for running cloud development environments, defined with Terraform, on infrastructure you control. Not to be confused with a [workspace](glossary.md#workspace), the individual on-demand development environment a developer creates from a template. Refer to [About Coder](https://coder.com/docs#coder-workspaces).

### `coder server` <a href="#coder-server" id="coder-server"></a>

The CLI command that starts [`coderd`](glossary.md#coderd). Use this name only for the command a reader runs, not as a name for the [control plane](glossary.md#control-plane) itself. Refer to the [`coder server` reference](command-line/coder-server.md).

### `coder_agent` <a href="#coder_agent" id="coder_agent"></a>

The Terraform resource that declares a [workspace agent](glossary.md#workspace-agent) inside a template. Refer to the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent" target="_blank">`coder_agent` resource</a>.

### `coder_app` <a href="#coder_app" id="coder_app"></a>

The Terraform resource that declares an app, IDE, or URL entry surfaced on the workspace page, such as VS Code Web, JupyterLab, or code-server. Refer to the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/app" target="_blank">`coder_app` resource</a>.

### `coder_metadata` <a href="#coder_metadata" id="coder_metadata"></a>

The Terraform resource that surfaces static resource information in the dashboard. Refer to the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/metadata" target="_blank">`coder_metadata` resource</a>.

### `coder_script` <a href="#coder_script" id="coder_script"></a>

The Terraform resource that runs a shell script inside the workspace on start or stop, or on demand. Refer to the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/script" target="_blank">`coder_script` resource</a>.

### `coder_script_order` <a href="#coder_script_order" id="coder_script_order"></a>

The Terraform data source that declares dependencies between startup or shutdown scripts within one workspace agent or dev container sub-agent. Refer to [Order startup and shutdown scripts](../templates/extend-templates/order-startup-and-shutdown-scripts.md).

### `coderd` <a href="#coderd" id="coderd"></a>

The process that runs the [control plane](glossary.md#control-plane), started with [`coder server`](glossary.md#coder-server). Use `coderd` for the process itself, such as in metric names, log output, configuration flags, and troubleshooting steps. Introduce it on first use in a page as "`coderd`, the process that runs the control plane". Refer to [Architecture](../install-coder-in-your-infrastructure/plan-your-deployment/architecture.md).

### codersdk <a href="#codersdk" id="codersdk"></a>

The Go SDK that the CLI and dashboard use and that you can use for automation. Refer to the <a href="https://pkg.go.dev/github.com/coder/coder/v2/codersdk" target="_blank">`codersdk` package</a>.

### Coding agent <a href="#coding-agent" id="coding-agent"></a>

An AI agent that reads and writes code on a developer's behalf, such as Claude Code or Coder Agents. Refer to [Coder Agents](../coder-agents/).

### Community <a href="#community" id="community"></a>

The free, open-source tier of Coder.

### Computational resource <a href="#computational-resource" id="computational-resource"></a>

A resource that provides compute for the workspace, such as a virtual machine or container, and typically runs the workspace agent.

### Connection logs <a href="#connection-logs" id="connection-logs"></a>

Structured logs of connections to workspaces, such as SSH and application sessions. This is a Premium feature. Refer to [Connection logs](../administration/monitor-coder/connection-logs.md).

### Control plane <a href="#control-plane" id="control-plane"></a>

The component that serves the Coder API and dashboard, brokers connections to workspaces, and coordinates provisioners. It is implemented by the [`coderd`](glossary.md#coderd) process and also runs the agent loop for [Coder Agents](glossary.md#coder-agents). Use _control plane_ in prose, diagrams, and any planning, sizing, architecture, or security discussion. Do not call it "the Coder server", and do not describe it generically as "a service".

### Custom roles <a href="#custom-roles" id="custom-roles"></a>

Roles an administrator defines inside an organization from a chosen set of permissions. This is a Premium feature. Refer to [Groups and roles](../administration/users/groups-and-roles.md).

### CVA <a href="#cva" id="cva"></a>

Refer to [Coder Validated Architecture](glossary.md#coder-validated-architecture).

## D <a href="#d" id="d"></a>

### Deployment <a href="#deployment" id="deployment"></a>

A single installation of Coder, comprising the control plane, its provisioners, and its database.

### Deployment ID <a href="#deployment-id" id="deployment-id"></a>

The unique identifier for a Coder deployment. You provide it when you request a trial or a license.

### DERP <a href="#derp" id="derp"></a>

Designated Encrypted Relay for Packets. The Tailnet uses Designated Encrypted Relay for Packets (DERP) relays to carry traffic when a direct peer-to-peer connection between two nodes is not possible. Refer to [Networking](../administration/networking/).

### Dev container <a href="#dev-container" id="dev-container"></a>

An environment that conforms to the <a href="https://containers.dev/" target="_blank">Development Container Specification</a> and is defined by a `devcontainer.json` file. `Dev Containers` is the Coder feature that runs dev containers inside a workspace. Refer to [Dev containers](../templates/extend-templates/dev-containers.md).

### `display_apps` <a href="#display_apps" id="display_apps"></a>

A field on `coder_agent` that toggles the built-in agent apps, such as `vscode`, `vscode_insiders`, `web_terminal`, `ssh_helper`, and `port_forwarding_helper`. The enabled apps appear as buttons in the row on the workspace page. Refer to [Web IDEs](../templates/extend-templates/web-ides-in-templates.md).

### Dormancy <a href="#dormancy" id="dormancy"></a>

Automatic cleanup of workspaces that stay inactive past a threshold, up to and including deletion. This is a Premium feature. Refer to [Workspace scheduling](/broken/pages/5c3a276e00a39f8ef0b0f47355cef4e3993de263).

### Dotfiles <a href="#dotfiles" id="dotfiles"></a>

Personal shell and editor configuration loaded into a workspace with `coder dotfiles`. Refer to [Dotfiles](../user-guides/dotfiles.md).

### Dynamic parameters <a href="#dynamic-parameters" id="dynamic-parameters"></a>

Refer to [Parameters](glossary.md#parameters).

## E <a href="#e" id="e"></a>

### Envbuilder <a href="#envbuilder" id="envbuilder"></a>

{% hint style="warning" %}
Envbuilder is in **maintenance mode** with no new features planned.

The recommended way to use dev containers in Coder is the built-in [Dev Containers Integration](../administration/integrations/dev-containers/configure-a-template-for-dev-containers/). To find the best approach for your deployment, ask in the <a href="https://discord.gg/coder" target="_blank">Coder Discord server</a>.
{% endhint %}

The Coder-built tool that constructs a workspace image from a `devcontainer.json` file without requiring Docker inside the workspace. Refer to [Envbuilder](../administration/integrations/dev-containers/configure-a-template-for-dev-containers/envbuilder.md) and the <a href="https://github.com/coder/envbuilder" target="_blank">`envbuilder` repository</a>.

### Ephemeral resource <a href="#ephemeral-resource" id="ephemeral-resource"></a>

A resource that is destroyed when the workspace stops and recreated on the next start. Refer to [Resource persistence](../templates/extend-templates/resource-persistence.md).

### External authentication <a href="#external-authentication" id="external-authentication"></a>

In-workspace OAuth to Git providers, artifact registries, and similar services, configured with `CODER_EXTERNAL_AUTH_*` variables. Refer to [External authentication](../administration/external-authentication.md).

### External provisioner <a href="#external-provisioner" id="external-provisioner"></a>

A `provisionerd` that runs outside `coderd`, tagged so specific templates route to it, for example to reach an isolated network or to scale build throughput. Refer to [External provisioners](../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

### External workspace <a href="#external-workspace" id="external-workspace"></a>

A workspace that runs on infrastructure Coder did not provision, connected to Coder through an agent. This is a Premium feature in early access. Refer to [External workspaces](../templates/work-with-templates/external-workspaces.md).

## F <a href="#f" id="f"></a>

### Feature stages <a href="#feature-stages" id="feature-stages"></a>

The Early Access, Beta, and General Availability labels that describe how production-ready a feature is. Refer to [Feature stages](feature-stages.md).

## G <a href="#g" id="g"></a>

### Group <a href="#group" id="group"></a>

A collection of users used to grant template and workspace permissions and to apply quotas. Refer to [Groups and roles](../administration/users/groups-and-roles.md).

## H <a href="#h" id="h"></a>

### Headless authentication <a href="#headless-authentication" id="headless-authentication"></a>

Authentication for automated users and service accounts that cannot complete an interactive browser login. Refer to [Headless authentication](../administration/users/headless-authentication.md).

### High availability <a href="#high-availability" id="high-availability"></a>

Running multiple `coderd` replicas behind a load balancer for redundancy and scale. This is a Premium feature. Refer to [High availability](/broken/pages/c359286f28d5d5f748e41ec430e07609a337b750).

## I <a href="#i" id="i"></a>

### IDE agent <a href="#ide-agent" id="ide-agent"></a>

A coding agent embedded in an editor or IDE, such as Cursor, connected to a Coder workspace. Refer to [Access your workspace](../user-guides/access-your-workspace/).

### IdP sync <a href="#idp-sync" id="idp-sync"></a>

Automatic mapping of identity-provider claims to Coder groups, roles, and organizations. This is a Premium feature. Refer to [IdP sync](../administration/users/idp-sync.md).

### Infrastructure as code <a href="#infrastructure-as-code" id="infrastructure-as-code"></a>

The practice of defining infrastructure in version-controlled configuration files. Coder templates are infrastructure as code, written in Terraform.

## L <a href="#l" id="l"></a>

### License key <a href="#license-key" id="license-key"></a>

A signed token applied through the dashboard or with `coder licenses add`. Coder validates the key locally, so it works in air-gapped deployments. Refer to [Licensing](../install-coder-in-your-infrastructure/prepare-prerequisites/licensing.md).

## M <a href="#m" id="m"></a>

### MCP <a href="#mcp" id="mcp"></a>

Model Context Protocol, the standard for exposing tools and servers to LLM agents. Coder ships an MCP server and lets admins centrally manage approved MCP servers through AI Gateway. Refer to [MCP server](../mcp-server.md).

### Module <a href="#module" id="module"></a>

A reusable Terraform building block that a template composes in. Coder publishes modules in the <a href="https://registry.coder.com/" target="_blank">Coder Registry</a>. Refer to [Modules](../templates/extend-templates/reuse-template-code.md).

## O <a href="#o" id="o"></a>

### OIDC <a href="#oidc" id="oidc"></a>

OpenID Connect. Coder supports any specification-compliant OpenID Connect (OIDC) provider for single sign-on. Refer to [OIDC authentication](../administration/users/openid-connect/).

### OpenTofu <a href="#opentofu" id="opentofu"></a>

An open-source alternative to Terraform. Coder deployments can run a custom Terraform binary such as OpenTofu, though custom Terraform binaries are not officially supported.

### Organization <a href="#organization" id="organization"></a>

An isolation boundary for members, templates, provisioners, and quotas. Multi-organization support is a Premium feature. Refer to [Organizations](../administration/users/organizations.md).

### Organization roles <a href="#organization-roles" id="organization-roles"></a>

The [built-in roles](glossary.md#built-in-roles) that apply inside a single organization, such as Organization Admin and Organization Template Admin. A user can hold different organization roles in each organization they belong to. Refer to [Organization roles](../administration/users/groups-and-roles.md#organization-roles).

### Owner <a href="#owner" id="owner"></a>

The top-level administrator role, with full access to the deployment and every organization. Refer to [Groups and roles](../administration/users/groups-and-roles.md).

## P <a href="#p" id="p"></a>

### Parameters <a href="#parameters" id="parameters"></a>

Template inputs that a user sets when they create or update a workspace, with conditional visibility, identity-aware values, and validation. Previously, the conditional and identity-aware capabilities were called dynamic parameters. Refer to [Parameters](../templates/extend-templates/parameters/).

### Peripheral resource <a href="#peripheral-resource" id="peripheral-resource"></a>

A supporting resource, such as a disk or network object, that a computational resource depends on.

### Persistent resource <a href="#persistent-resource" id="persistent-resource"></a>

A resource that stays provisioned when the workspace stops, so its state survives a restart. Refer to [Resource persistence](../templates/extend-templates/resource-persistence.md).

### Personal access token <a href="#personal-access-token" id="personal-access-token"></a>

An API token, often called a personal access token (PAT), that a user creates to authenticate CLI and API requests. Refer to [Sessions and tokens](../administration/users/api-and-session-tokens.md).

### Port forwarding <a href="#port-forwarding" id="port-forwarding"></a>

Access to arbitrary workspace ports through the CLI, SSH, or subdomain apps. Refer to [Port forwarding](../user-guides/access-your-workspace/workspace-ports.md).

### Prebuilt workspaces <a href="#prebuilt-workspaces" id="prebuilt-workspaces"></a>

A pool of workspaces provisioned ahead of time and ready to claim, which cuts the time to first launch. This is a Premium feature. Refer to [Prebuilt workspaces](../templates/extend-templates/prebuilt-workspaces.md).

### Premium <a href="#premium" id="premium"></a>

The paid license tier, which unlocks features such as multi-organization support, high availability, workspace proxies, audit logs, quotas, custom roles, System for Cross-domain Identity Management (SCIM), and IdP sync. Visit <a href="https://coder.com/pricing" target="_blank">Pricing</a>.

### Prometheus metrics <a href="#prometheus-metrics" id="prometheus-metrics"></a>

Deployment metrics exposed on a `/metrics` endpoint for Prometheus to scrape. Refer to [Prometheus](/broken/pages/1f6e6a2c12205f474768eac60bc664631f48b128).

### Provisioner <a href="#provisioner" id="provisioner"></a>

A `provisionerd` instance that executes template builds. Refer to [External provisioners](../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

### Provisioner tags <a href="#provisioner-tags" id="provisioner-tags"></a>

Key-value tags on templates and provisioner daemons that route a build to a matching provisioner. Refer to [External provisioners](../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

### `provisionerd` <a href="#provisionerd" id="provisionerd"></a>

The daemon that runs Terraform to create, update, and destroy workspace resources. It runs bundled with `coderd` by default and can also run externally. Refer to [External provisioners](../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

## Q <a href="#q" id="q"></a>

### Quiet hours <a href="#quiet-hours" id="quiet-hours"></a>

A daily time, from the user's own schedule or the deployment default, when Coder runs the forced stops that a template's autostop requirement calls for. Forced stops run at the start of the user's quiet hours, so that they do not interrupt a developer who is working. Refer to [Workspace scheduling](../user-guides/manage-workspace-schedules.md).

## R <a href="#r" id="r"></a>

### RBAC <a href="#rbac" id="rbac"></a>

Role-based access control, the model Coder uses to grant permissions through roles. Refer to [Groups and roles](../administration/users/groups-and-roles.md).

### Registry <a href="#registry" id="registry"></a>

The <a href="https://registry.coder.com/" target="_blank">Coder Registry</a>, where Coder publishes reusable templates and modules.

### Release channels <a href="#release-channels" id="release-channels"></a>

Coder's supported release lines: mainline, stable, and Extended Support Release. Refer to [Releases](releases.md).

### Resource <a href="#resource" id="resource"></a>

Any Terraform resource created by a template build, whether or not it runs a workspace agent. Refer to [Resource persistence](../templates/extend-templates/resource-persistence.md).

### Resource quota <a href="#resource-quota" id="resource-quota"></a>

A per-user or per-organization cap on the cost of workspace resources. This is a Premium feature. Refer to [Quotas](../administration/users/quotas.md).

### REST API <a href="#rest-api" id="rest-api"></a>

Coder's HTTP API, served under `/api/v2/*`. Refer to the [API reference](rest-api/).

## S <a href="#s" id="s"></a>

### SCIM <a href="#scim" id="scim"></a>

Automated user provisioning and deprovisioning driven by your identity provider. This is a Premium feature. Refer to [IdP sync](../administration/users/idp-sync.md).

### Service account <a href="#service-account" id="service-account"></a>

A non-human user intended for automation. You can filter for one in the users list with the `service_account:true` query. Refer to [Users](../administration/users/).

### Sessions and tokens <a href="#sessions-and-tokens" id="sessions-and-tokens"></a>

Session cookies authenticate the web dashboard, and API tokens authenticate programmatic access. Refer to [Sessions and tokens](../administration/users/api-and-session-tokens.md).

### SSH <a href="#ssh" id="ssh"></a>

Optimized SSH access to a workspace over Coder's Tailnet routing, available through `coder ssh`. Refer to [Workspace access](../user-guides/access-your-workspace/).

### SSO <a href="#sso" id="sso"></a>

Single sign-on, the pattern of authenticating to Coder through an external identity provider, typically over OIDC. Refer to [OIDC authentication](../administration/users/openid-connect/).

### Starter template <a href="#starter-template" id="starter-template"></a>

A curated example template that ships with Coder for a common platform, such as Docker, Kubernetes, AWS, GCP, or Azure. Refer to [Create templates](../templates/creating-templates.md).

### STUN <a href="#stun" id="stun"></a>

Session Traversal Utilities for Network Address Translation (STUN), a protocol that lets peers behind network address translation (NAT) learn their public address and port. Coder uses STUN to set up direct connections between clients and workspaces, and falls back to [DERP](glossary.md#derp) relays when a direct connection isn't possible. Refer to [STUN and NAT](/broken/pages/ffacfb48336bb09424bc1ad9110c24689e7a1c61).

### Sub-agent (Coder Agents) <a href="#sub-agent-coder-agents" id="sub-agent-coder-agents"></a>

A delegated child chat that a parent Coder Agents chat spawns to perform a sub-task, with its own tool allowlist. Not to be confused with a [dev container sub-agent](glossary.md#sub-agent-dev-containers). Refer to [Coder Agents architecture](../coder-agents/architecture.md).

### Sub-agent (dev containers) <a href="#sub-agent-dev-containers" id="sub-agent-dev-containers"></a>

The nested workspace agent that Coder runs for a dev container inside a parent workspace, so you can connect to the dev container directly. This is a Coder term, not part of the Development Container Specification. Not to be confused with a [Coder Agents sub-agent](glossary.md#sub-agent-coder-agents). Refer to [Dev containers](../administration/integrations/dev-containers/configure-a-template-for-dev-containers/).

### Subdomain apps <a href="#subdomain-apps" id="subdomain-apps"></a>

Wildcard-hosted URLs that expose a workspace's HTTP services on their own subdomain. Refer to [Port forwarding](../user-guides/access-your-workspace/workspace-ports.md).

### Support bundle <a href="#support-bundle" id="support-bundle"></a>

A diagnostic archive generated with `coder support bundle` to help debug a deployment. Refer to [Support bundle](../support/generate-a-support-bundle.md).

### Supported editors and IDEs <a href="#supported-editors-and-ides" id="supported-editors-and-ides"></a>

The editors and IDEs that connect to Coder workspaces, including [VS Code](../user-guides/access-your-workspace/visual-studio-code.md), [code-server](../user-guides/access-your-workspace/code-server.md), [Cursor](../user-guides/access-your-workspace/cursor.md), [Devin Desktop](../user-guides/access-your-workspace/devin-desktop.md), [Antigravity](../user-guides/access-your-workspace/antigravity.md), [Claude Desktop](../user-guides/access-your-workspace/claude-desktop.md), [Zed](../user-guides/access-your-workspace/zed.md), and JetBrains IDEs through [Gateway](/broken/pages/f7a4fe70b4ac719929bbf88cd926353232564607) and [Toolbox](/broken/pages/b64bc8cd511cae32b0838b64a9a70fb238fb5936).

### Swagger <a href="#swagger" id="swagger"></a>

An optional OpenAPI endpoint that `coderd` can expose for the REST API. Refer to the [API reference](rest-api/).

## T <a href="#t" id="t"></a>

### Tailnet <a href="#tailnet" id="tailnet"></a>

The WireGuard-based mesh that connects the control plane, workspace proxies, and workspaces. Refer to [Networking](../administration/networking/).

### Template <a href="#template" id="template"></a>

The Terraform configuration that defines the infrastructure and Coder resources, such as the agent, apps, and parameters, that produce a workspace. Refer to [Templates](../templates/).

### Template hardening <a href="#template-hardening" id="template-hardening"></a>

Terraform patterns, such as `prevent_destroy` and `ignore_changes`, that protect persistent resources from accidental destruction. Refer to [Resource persistence](../templates/extend-templates/resource-persistence.md).

### Template usage insights <a href="#template-usage-insights" id="template-usage-insights"></a>

Dashboard views and `GET /api/v2/insights/*` endpoints that report active users, app usage, and parameter usage for templates. Refer to the [Insights API](/broken/pages/f7bb847f056054a926695544125aa5b09cec1493).

### Template version <a href="#template-version" id="template-version"></a>

An immutable snapshot of a template. Workspaces are pinned to a version, and admins can push new versions. Refer to [Manage templates](../templates/work-with-templates/).

### Terraform <a href="#terraform" id="terraform"></a>

The HashiCorp tool Coder uses to define and provision workspace infrastructure. Visit the <a href="https://developer.hashicorp.com/terraform" target="_blank">Terraform documentation</a>.

## W <a href="#w" id="w"></a>

### Web terminal <a href="#web-terminal" id="web-terminal"></a>

A browser terminal served by the workspace agent. Refer to [Web terminal](../user-guides/access-your-workspace/web-terminal.md).

### Workspace <a href="#workspace" id="workspace"></a>

A developer's on-demand development environment, such as a virtual machine, container, or Kubernetes pod, provisioned from a template. Not to be confused with [Coder Workspaces](glossary.md#coder-workspaces), the platform capability. Refer to [Workspace management](../user-guides/manage-workspaces.md).

### Workspace agent <a href="#workspace-agent" id="workspace-agent"></a>

The `coder agent` process that runs inside a workspace to provide SSH, port forwarding, the web terminal, IDE connections, liveness checks, metadata, logs, and startup scripts. A template declares it with the [`coder_agent`](glossary.md#coder_agent) Terraform resource. Not to be confused with [Coder Agents](glossary.md#coder-agents), the AI product.

### Workspace app <a href="#workspace-app" id="workspace-app"></a>

An application, IDE, or URL surfaced on the workspace page, declared with the [`coder_app`](glossary.md#coder_app) resource or enabled through [`display_apps`](glossary.md#display_apps). Refer to [Web IDEs](../user-guides/access-your-workspace/web-ides.md).

### Workspace autostart and autostop <a href="#workspace-autostart-and-autostop" id="workspace-autostart-and-autostop"></a>

Scheduled policies that start a workspace on a set schedule and stop it after a period of inactivity. Refer to [Workspace scheduling](../user-guides/manage-workspace-schedules.md).

### Workspace process logging <a href="#workspace-process-logging" id="workspace-process-logging"></a>

A record of the processes executed inside workspaces. This is a Premium feature. Refer to [Process logging](../templates/extend-templates/workspace-process-logging.md).

### Workspace proxy <a href="#workspace-proxy" id="workspace-proxy"></a>

A regional proxy that terminates user connections closer to the developer to lower latency. This is a Premium feature. Refer to [Workspace proxies](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7).

## Learn more <a href="#learn-more" id="learn-more"></a>

* [Architecture](../install-coder-in-your-infrastructure/plan-your-deployment/architecture.md)
* [Coder Agents](../coder-agents/)
* [Templates](../templates/)
* [API reference](rest-api/)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/reference/glossary.md" target="_blank">Edit on GitHub</a>
