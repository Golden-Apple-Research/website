# Configure Slack for Agent Relay

Configure Claude Code and Cursor Slack integrations to run sessions on Agent Relay pools, and choose who owns their workspaces.

<details>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Agent Relay requires a Premium license. To try it, <a href="https://coder.com/trial" target="_blank">request a Premium trial</a>.
{% endhint %}

This page is for Coder administrators who configure the Claude Code and Cursor Slack integrations to run agent sessions on Agent Relay pools. Developers don't need to know that Agent Relay serves their Slack sessions. Claude Code and Cursor handle Slack differently, and the difference decides who owns the workspace.

| Provider    | Slack surface                                       | Workspace owner                                      |
| ----------- | --------------------------------------------------- | ---------------------------------------------------- |
| Claude Code | DM with Claude                                      | The person's matched Coder user (individual)         |
| Claude Code | `@claude` in a channel (Claude Tag channel session) | The pool's `claude_tag_channel_user` (shared)        |
| Cursor      | `@Cursor` in a channel or DM                        | The tagging person's matched Coder user (individual) |

Before you start, deploy Agent Relay with a pool for the provider. Refer to [Set up Agent Relay](set-up-agent-relay.md).

## Claude Tag channel sessions <a href="#claude-tag-channel-sessions" id="claude-tag-channel-sessions"></a>

A <a href="https://claude.com/docs/claude-tag/overview" target="_blank">Claude Tag</a> channel session starts when someone tags `@claude` in a Slack channel. The session runs under your Anthropic organization's agent identity, not a person's account. Anyone in the channel can steer the thread, so Agent Relay doesn't attribute the session to whoever tagged Claude. Instead, the workspace belongs to the pool's `claude_tag_channel_user`.

A Slack DM with Claude isn't a channel session. It runs on the person's own Claude account, and Agent Relay builds the workspace as that person's matched Coder user.

{% hint style="warning" %}
Anyone who can tag `@claude` in a channel that routes to the Tag environment acts with the credentials and access of the `claude_tag_channel_user`. This includes Slack users without a Claude account, unless you restrict who can invoke `@claude`. Give the `claude_tag_channel_user` only the access that the channel's work needs.
{% endhint %}

How channel sessions behave:

* Each channel where Claude works gets a channel session for top-level mentions. Larger tasks get their own thread session. Each active session has its own workspace, so two threads in one channel can run three workspaces at once.
* Claude Tag connections and Access bundles aren't available in self-hosted sessions yet. Credentials must come from the workspace template.
* Without a `claude_tag_channel_user`, Agent Relay rejects channel sessions and doesn't retry them.

### Set up Claude Tag channel sessions <a href="#set-up-claude-tag-channel-sessions" id="set-up-claude-tag-channel-sessions"></a>

{% hint style="warning" %}
You need the Coder `owner` role and an Owner of your Anthropic organization. Claude Tag must already be connected to your Slack workspace.
{% endhint %}

1.  Create a service account for channel sessions:

    ```
    coder users create --service-account --username <tag-user> --org <org>
    ```
2.  Record the service account's UUID:

    ```
    coder users show <tag-user> -c id
    ```
3. On the claude.ai <a href="https://claude.ai/admin-settings/cloud-environments" target="_blank">Cloud environments</a> page, create a self-hosted environment for channel sessions and copy its key. Give it an obvious name, such as `Slack Tag Channels`.
4. Store the key the same way as your other [environment keys](agent-relay-for-claude-code.md#step-3-store-the-environment-key).
5. Create a template for channel sessions based on your Agent Relay template.
6.  In the template, inject channel credentials only when the owner is the `claude_tag_channel_user`:

    ```
    locals {
      is_tag_session = data.coder_workspace_owner.me.id == "<tag-user-uuid>"
    }

    resource "coder_agent" "main" {
      # ...
      env = local.is_tag_session ? tomap({ GITHUB_TOKEN = var.tag_github_token }) : tomap({})
    }
    ```

    The Tag environment appears in every Claude environment picker, so people can select it for their own sessions. This check keeps their workspaces from receiving the channel credentials.
7. Plan [workspace quota](../administration/users/quotas.md) for the `claude_tag_channel_user`. Every channel session's workspace belongs to this one user, so all channel sessions draw on a single quota budget. When the budget runs out, builds fail and Agent Relay deletes the workspaces. Add the `claude_tag_channel_user` to a group whose quota allowance covers your expected concurrent channel sessions.
8.  Add a pool for the Tag environment, with the service account's UUID as its `claude_tag_channel_user`:

    ```
    pools:
      claudeCode:
        - name: slack-tag
          secret_env: SLACK_TAG_ENV_SECRET
          organization: <org>
          template: <tag-template>
          claude_tag_channel_user: "<tag-user-uuid>"
    ```

    For Docker, add the same entry under `claudeCodeRunnerPools` in `config.yaml`.
9. Upgrade the Helm release, or restart the container.
10. In claude.ai, open <a href="https://claude.ai/admin-settings/claude-tag" target="_blank">Claude Tag admin settings</a> and select **Claude's access** > **Channels**.
11. Open the scope to pin: a channel, a Slack workspace, or **Slack** for your whole organization.
12. On the **Advanced** tab, under **Sessions**, select the Tag environment in **Environment**.
13. In a new thread in a pinned channel, tag `@claude` with a task that needs a workspace, such as creating a file.
14. In Coder, confirm that a workspace whose name starts with `cc-` is owned by the `claude_tag_channel_user`.

Claude uses the first environment it finds: the channel's, then the Slack workspace's, then the **Slack** page's, then your organization's default cloud environment. Threads that are already underway keep their original environment, so test in a new thread.

Do not set the Tag environment as your organization's default cloud environment. If you do, every channel without a pinned environment lands on it.

### Restrict who can invoke `@claude` <a href="#restrict-who-can-invoke-claude" id="restrict-who-can-invoke-claude"></a>

By default, anyone in the connected Slack workspace can tag `@claude`. An Owner of your Anthropic organization can restrict this in <a href="https://claude.ai/admin-settings/claude-tag" target="_blank">Claude Tag admin settings</a> under **Claude's access** > **Channels** > **Slack** > **Advanced** > **Access**:

| Plan       | Setting                                      | Who can use `@claude`                                            |
| ---------- | -------------------------------------------- | ---------------------------------------------------------------- |
| Team       | **Restrict to your organization**            | Slack users with a Claude account in your organization           |
| Enterprise | **Restrict to roles with Claude Tag access** | Members whose role grants the **Claude Tag in Slack** capability |

The setting covers every channel and DM in the Slack workspace. Restricting who can invoke `@claude` doesn't change workspace ownership. Refer to <a href="https://claude.com/docs/claude-tag/admins/restrict-access" target="_blank">Anthropic's documentation on restricting Claude Tag</a> for every related control.

In channels pinned to the Tag environment, keep the guest setting at **Restrict**. Guests can read everything Claude posts, including output it produced with the Tag user's credentials.

### Channel session lifecycle <a href="#channel-session-lifecycle" id="channel-session-lifecycle"></a>

* Workspace names start with `cc-`, followed by the session's UUID.
* The pool's `idle_release_timeout`, 1 hour by default, releases a session that goes that long without a user message, and Agent Relay deletes the workspace. The next message resumes the session in a new workspace.
* Claude replaces a channel's session after about an hour without activity, when the channel's configuration changes, or when the session is about a day old. Each replacement gets a new workspace.
* Tagging `@claude !restart` replaces the thread's or channel's session with a new one in a new workspace.
* Deleting a thread's first message closes the session, and Agent Relay deletes its workspace.

To change how long a session can sit idle before release, set `idle_release_timeout` on the pool, as described in [Fields for every pool](agent-relay-configuration-reference.md#fields-for-every-pool). Agent Relay sets the value on every build, so the pool setting overrides the module's `release_idle_session_min` input, which is only a fallback.

To change how long sessions run, set these inputs on the template's `agent-relay-claude-code` module:

| Input                                                         | Default | Effect                                                                                                              |
| ------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------- |
| `additional_args = ["--kill-session-after-min", "<minutes>"]` | Off     | Ends each session after this many minutes. Pair it with idle release, because some sessions never register as idle. |
| `additional_args = ["--push-outcome-on-release"]`             | Off     | Pushes the session's outcome branches before release, so commits survive.                                           |

After an idle release, the next message rebuilds the workspace with the same name on a fresh disk, so unpushed work is lost.

## Cursor in Slack <a href="#cursor-in-slack" id="cursor-in-slack"></a>

Tagging `@Cursor` in a Slack channel or DM starts a cloud agent in a new thread. Agent Relay builds the workspace as the tagging person's matched Coder user, the same as an agent started from the Cursor client.

* Each agent gets its own workspace. Follow-ups in a thread reuse it while the worker is live.
* `@Cursor agent` in a thread starts a new agent with a new workspace.
* If a second person starts an agent in the same thread, that agent's workspace belongs to the second person.
* Workspace names start with `cur-`. Slack workspaces look the same in Coder as workspaces started from the Cursor client.

### Set up Cursor in Slack <a href="#set-up-cursor-in-slack" id="set-up-cursor-in-slack"></a>

{% hint style="warning" %}
The Cursor Slack integration must already be connected to your Slack workspace, and **Allow Self-Hosted Machines** must be on.
{% endhint %}

1. To route mentions to Agent Relay by default for the whole team, have a Cursor team admin run `@Cursor pool set <cursor_pool_name>` in Slack.
2. To route one public channel instead, run `@Cursor pool set <cursor_pool_name> channel` in that channel.
3. In the Cursor Cloud Agents dashboard's security settings, set **Team follow-ups** to **Disabled**.
4. In a channel that routes to your pool, tag `@Cursor` with a task that needs a workspace.
5. In Coder, confirm that a workspace whose name starts with `cur-` is owned by your matched Coder user.

Cursor picks a pool in this order:

1. Options in the message: `pool=<name>`, `worker=` or `machine=`, or `sh=0` for Cursor's managed infrastructure.
2. The person's own default worker for the repository.
3. The channel's default pool.
4. The team's default pool.

Cursor applies channel defaults only in public channels. Private channels and DMs need the team default or `pool=` in the message. Any member of the Cursor team can change a public channel's default pool.

{% hint style="warning" %}
A follow-up runs in the original person's workspace, with their credentials and source control access. With **Team follow-ups** set to **All**, a teammate with less access can direct an agent that holds someone else's credentials. Refer to <a href="https://cursor.com/docs/cloud-agent/settings" target="_blank">Cursor's cloud agent settings</a>.
{% endhint %}

Unless **Require Self-Hosted Machines** is on, people can send a mention to Cursor's managed infrastructure with `sh=0`.

### Cursor in Slack lifecycle <a href="#cursor-in-slack-lifecycle" id="cursor-in-slack-lifecycle"></a>

After each turn, the worker waits for a follow-up for the pool's `idle_release_timeout`, `1h` by default. Then Agent Relay deletes the workspace. A later follow-up rebuilds the workspace on a clean disk, so unpushed work is lost.

## Troubleshoot <a href="#troubleshoot" id="troubleshoot"></a>

Refer to the [Slack section of Troubleshoot Agent Relay](troubleshoot-agent-relay.md#slack).

## Learn more <a href="#learn-more" id="learn-more"></a>

* [Agent Relay for Claude Code](agent-relay-for-claude-code.md)
* [Agent Relay for Cursor](agent-relay-for-cursor.md)
* [Monitor Agent Relay](monitor-agent-relay.md)
* [Troubleshoot Agent Relay](troubleshoot-agent-relay.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/agent-relay/slack.md" target="_blank">Edit on GitHub</a>
