# Claude Desktop

<details open>

<summary>On this page</summary>



</details>

<a href="https://claude.com/download" target="_blank">Claude Desktop</a> is Anthropic's desktop app for Claude. Claude Desktop can list your running Coder workspaces, so you can connect to them from the app.

{% hint style="info" %}
This integration is implemented by Claude Desktop, not by Coder. Anthropic's documentation doesn't currently describe it, and the behavior can change between Claude Desktop versions.
{% endhint %}

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* <a href="https://claude.com/download" target="_blank">Claude Desktop</a> installed on your local machine.
* The [Coder CLI](./#install-the-cli) installed and on your `PATH`.
*   The Coder CLI authenticated with your deployment:

    ```
    coder login <deployment-url>
    ```
* At least one running workspace.

## Set up Claude Desktop <a href="#set-up-claude-desktop" id="set-up-claude-desktop"></a>

1. Install the Coder CLI and confirm `coder version` works in your terminal.
2.  Authenticate the CLI with your deployment:

    ```
    coder login <deployment-url>
    ```
3. Restart Claude Desktop. Your running workspaces appear in Claude Desktop.

## Show workspace status in Claude Code <a href="#show-workspace-status-in-claude-code" id="show-workspace-status-in-claude-code"></a>

The `coder-workspace-status` plugin shows the status of the workspace Claude Code runs in, right above the prompt. The status covers health, startup scripts, autostop, repositories, and ports opened during the session. Run `/coder-workspace-status` for a card with links to the dashboard, a browser terminal, and the workspace's apps.

<img src="https://coder.com/docs/images/user-guides/claude-desktop-coder-workspace-status.png" alt="Coder workspace status line and the /coder-workspace-status card in Claude Desktop" height="1080" width="1552">

The status line above the prompt, and the card that `/coder-workspace-status` draws.

The plugin works with Claude Code only, version 2.1.287 or later. Install it in the workspace, where Claude Code runs:

```
claude plugin marketplace add coder/skills
claude plugin install coder-workspace-status@coder-skills
```

Then start a new session, or run `/reload-plugins` in the current one.

To install the plugin in every workspace a template creates, run the same two commands from a <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/script" target="_blank">`coder_script`</a> that runs after Claude Code is installed. Visit the <a href="https://github.com/coder/skills/tree/main/plugins/coder-workspace-status" target="_blank">plugin's README</a> for everything it shows and the data it reads.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

If your workspaces don't appear in Claude Desktop, check the following:

1. The Coder CLI is installed and on your `PATH`. Run `coder version`.
2. You're logged in. Run `coder login <deployment-url>` if needed.
3. The workspace is running.

## Next steps <a href="#next-steps" id="next-steps"></a>

Claude Desktop connects to workspaces you already have. To explore other ways to use Claude with Coder:

* [Agent Relay for Claude Code](../../agent-relay/agent-relay-for-claude-code.md): run Claude Code's cloud sessions inside self-hosted Coder workspaces. Unlike the Claude Desktop integration, Agent Relay orchestrates the workspaces itself. It creates a workspace from a template for each session and deletes it when the session ends, instead of using your existing workspaces. Visit the [Agent Relay overview](../../agent-relay/) for how it works.
* [Claude Code with AI Gateway](/broken/pages/830f7b7add02b4d5a10b0ff3cb35370de6e7ed36): route Claude Code running in a workspace through AI Gateway.
* [Sign in to Claude Code with a Claude subscription](sign-in-to-claude-code-with-a-claude-subscription.md): authenticate Claude Code in a workspace with your Claude subscription.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-access/claude-desktop.md" target="_blank">Edit on GitHub</a>
