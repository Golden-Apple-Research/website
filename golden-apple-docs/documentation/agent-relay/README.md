# Agent Relay

Premium

<details open>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Agent Relay requires a Premium license. To try it, <a href="https://coder.com/trial" target="_blank">request a Premium trial</a>.
{% endhint %}

Agent Relay connects a cloud-hosted AI coding agent's sessions to self-hosted [Coder workspaces](../user-guides/manage-workspaces.md). Developers keep the cloud agent's client and workflow. Coder provides the workspace where the agent's tool calls run.

This page explains how Agent Relay works and what it does and does not do. To deploy it, refer to [Set up Agent Relay](set-up-agent-relay.md).

<img src="https://coder.com/docs/images/guides/ai-agents/agent-relay-stack.png" alt="Agent Relay architecture diagram" height="808" width="1314">

## How Agent Relay works <a href="#how-agent-relay-works" id="how-agent-relay-works"></a>

Agent Relay is a stateless daemon that runs separately from the Coder control plane. It authenticates to your Coder deployment with a service account and keeps no state of its own. Your Coder deployment is the state store.

1. A developer starts a session in a supported provider's client and targets a self-hosted pool that Agent Relay serves.
2. Agent Relay claims the pending session from the provider and matches the developer to a Coder user.
3. Agent Relay asks the Coder control plane to build a workspace for that user from the pool's mapped template.
4. A provider worker inside the workspace connects to the session and runs the agent's tool calls.
5. When the session ends, Agent Relay deletes the workspace.

Each session gets its own ephemeral workspace. Agent Relay does not build workspaces itself. Coder's provisioners run the `create` and `delete` builds.

<img src="https://coder.com/docs/images/guides/ai-agents/agent-relay-workflow.png" alt="Agent Relay workflow diagram" height="2046" width="1314">

## Key concepts <a href="#key-concepts" id="key-concepts"></a>

* **Pool**: The unit of Agent Relay configuration. Each pool maps one provider pool to exactly one Coder organization and one template. Anthropic calls a Claude Code pool an _environment_ in claude.ai.
* **Worker**: The Coder workspace that serves one session from a pool. Claude Code calls it a _runner_.
* **Service account**: The Coder user that Agent Relay authenticates as. One relay uses exactly one service account.
* **Session owner**: The Coder user who owns a session's workspace. By default, this is the Coder user whose email matches the email the provider reports for the developer.

A developer's choice of pool decides which template their workspace uses.

## What Agent Relay is and isn't <a href="#what-agent-relay-is-and-isnt" id="what-agent-relay-is-and-isnt"></a>

Agent Relay changes where a cloud agent's tool calls run. It doesn't change where the agent's orchestration or AI inference run. Those stay with the cloud provider.

Agent Relay is not:

* A replacement for [Coder Agents](../coder-agents/), Coder's own AI workflow infrastructure that runs its native agent loop inside the Coder control plane and calls out to your configured large language model (LLM) provider for inference.
* A proxy or observability layer for a provider's AI inference. Coder has no access to model selection or token usage for sessions that run through Agent Relay.
* A self-hosted deployment of a cloud provider's control plane. The provider's orchestration stays cloud-hosted.
* A way to make agent sessions air-gapped. Workspaces must reach the provider's API.

## Business value <a href="#business-value" id="business-value"></a>

* Developers keep using the cloud agent client and workflow they already know.
* Platform and security teams control the infrastructure where agent sessions run and which internal resources those sessions can reach.
* Agent sessions run in workspaces built from the same templates, networking, and governance controls as the rest of your Coder deployment.
* Each session's workspace belongs to a Coder user and appears in the Coder [audit log](../administration/security/audit-logs.md).
* Each session gets its own workspace, provisioned on demand and deleted when the session ends.

## Supported providers <a href="#supported-providers" id="supported-providers"></a>

| Provider                                      | Provider feature                                                                                                | Required plan                |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| [Claude Code](agent-relay-for-claude-code.md) | <a href="https://code.claude.com/docs/en/self-hosted-environments" target="_blank">Self-hosted environments</a> | Anthropic Team or Enterprise |
| [Cursor](agent-relay-for-cursor.md)           | <a href="https://cursor.com/docs/cloud-agent/self-hosted" target="_blank">Self-hosted machines</a>              | Cursor Enterprise            |

One Agent Relay process can serve pools for both providers.

## Requirements <a href="#requirements" id="requirements"></a>

Agent Relay requires a Premium license, Coder 2.39 or later, and a plan with a [supported provider](./#supported-providers). For the full list, refer to [Before you begin](set-up-agent-relay.md#before-you-begin). For the minimum version of each component, refer to [Version requirements](set-up-agent-relay.md#version-requirements).

## Known limitations <a href="#known-limitations" id="known-limitations"></a>

* Agent Relay matches users by email. A developer whose provider account email differs from their Coder account email can't be served.
* Agent Relay checks a user's account status and access when a session starts. If you suspend a user or remove their access later, their existing workspace isn't affected.
* Agent Relay extends autostop only for templates that declare the module's session attachment metadata, and never past the template's maximum deadline. Refer to [Keep attached workspaces running](set-up-agent-relay.md#keep-attached-workspaces-running).
* Each pool maps to one template. Agent Relay doesn't select templates by repository.
* When Agent Relay rejects a Claude Code session, the reason appears in Agent Relay's logs but not in the Claude client. Cursor shows the reason in the developer's chat.
* Run only one relay for a given set of pools. Agent Relay doesn't support running more than one replica for the same pools.

## Learn more <a href="#learn-more" id="learn-more"></a>

* [Set up Agent Relay](set-up-agent-relay.md)
* [Agent Relay for Claude Code](agent-relay-for-claude-code.md)
* [Agent Relay for Cursor](agent-relay-for-cursor.md)
* [Configure Slack for Agent Relay](configure-slack-for-agent-relay.md)
* [Monitor Agent Relay](monitor-agent-relay.md)
* [Troubleshoot Agent Relay](troubleshoot-agent-relay.md)
* [Agent Relay configuration reference](agent-relay-configuration-reference.md)
* [Coder Agents](../coder-agents/)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/agent-relay/index.md" target="_blank">Edit on GitHub</a>
