---
description: >-
  Manage GPU workloads on Runpod with coding agents like Claude Code, Codex, and
  Cursor. Review setup steps and core concepts for building on Runpod.
---

# Agent skills for AI coding tools

The Runpod skills plugin teaches your coding agent how to run GPU workloads on Runpod. Once installed, you can ask your agent to create Pods, deploy Serverless endpoints, transfer files, or deploy your own code with Flash, all in natural language. A built-in router sends each request to the right skill, so you don’t need to know which tool applies. It works with <a href="https://code.claude.com/docs" target="_blank">Claude Code</a>, <a href="https://github.com/openai/codex" target="_blank">Codex</a>, <a href="https://cursor.com/" target="_blank">Cursor</a>, <a href="https://github.com/features/copilot" target="_blank">GitHub Copilot</a>, <a href="https://codeium.com/windsurf" target="_blank">Windsurf</a>, <a href="https://github.com/cline/cline" target="_blank">Cline</a>, and <a href="https://www.skills.sh/" target="_blank">many other AI agents</a>.

## Quick start <a href="#quick-start" id="quick-start"></a>

{% hint style="success" %}
**Setting this up from a coding agent?** Point it at <a href="https://agents.runpod.io/" target="_blank">agents.runpod.io</a> (also at [/agent-setup](https://docs.runpod.io/agent-setup)). It’s the single onboarding path for agents, with exact commands for each client.
{% endhint %}

Install the skills. Pass your agent’s id with `--agent` (for example `cursor`, `codex`, or `opencode`) so the installer targets only that agent:

```
npx skills add runpod/runpod-plugins-official --skill '*' --agent <agent-id> --global
```

In Claude Code, install the plugin instead, which also connects the MCP server: `claude plugin marketplace add runpod/runpod-plugins-official`, then `claude plugin install runpod@runpod`. Then connect the hosted MCP server and sign in with Runpod (see [Connecting the MCP server on other agents](agent-skills-for-ai-coding-tools.md#connecting-the-mcp-server-on-other-agents)). Sign-in uses OAuth, so you don’t need an API key to start. You don’t need to install the Runpod CLI or Flash now. The skills install them the first time a task needs them, such as a file transfer, SSH, or a Flash deploy, and ask for a [Runpod API key](../get-started/manage-credentials.md#api-keys) at that point. The same key works for the CLI, Flash, and the MCP server. To set it up ahead of time:

```
curl -fsSL https://cli.runpod.net | sudo bash   # or: brew install runpod/runpodctl/runpodctl
export RUNPOD_API_KEY=<key>               # add to ~/.zshrc or ~/.bashrc to persist
```

That’s it. Restart your agent and [get started](agent-skills-for-ai-coding-tools.md#getting-started).

## Getting started <a href="#getting-started" id="getting-started"></a>

There are no commands to memorize: describe what you want, and the router picks the right skill (prompting you if something like an API key is still missing). Confirm it’s wired up by asking:

* “List my Runpod endpoints”

If your endpoints come back, you’re set. See [What you can do](agent-skills-for-ai-coding-tools.md#what-you-can-do) for more examples.

## What’s included <a href="#whats-included" id="whats-included"></a>

The plugin installs a router and a set of focused skills:

| Skill                     | Description                                                                                                                                                                                        |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **runpod**                | Router and entry point. Reads your task and hands it to the right skill.                                                                                                                           |
| **runpod-mcp**            | Manages Pods, endpoints, templates, network and global volumes, registries, and billing through the Runpod MCP server.                                                                             |
| **runpodctl**             | Manages the same resources from the [Runpod CLI](https://docs.runpod.io/runpodctl/overview), plus Hub deployments, file transfers, SSH keys, and model caching.                                    |
| **runpod-flash**          | Writes and deploys your own Python code to Runpod Serverless using the [Runpod Python SDK](https://docs.runpod.io/sdk/overview), and maintains projects built on the older `runpod-flash` package. |
| **runpod-companion-clis** | Uses supporting CLIs such as Hugging Face, Docker, and the AWS CLI when a task needs them.                                                                                                         |
| **runpod-usage**          | Provides conceptual knowledge about Pods, Serverless, storage, and GPU selection.                                                                                                                  |
| **runpod-templates**      | Picks and configures Runpod’s official Pod templates, such as ComfyUI and PyTorch, and fixes problems with a running template.                                                                     |
| **runpod-build-template** | Builds a complete template project (Dockerfile and app files) for Pods or Serverless from a request, local code, or a GitHub repo.                                                                 |
| **runpod-migrate**        | Migrates a codebase from the GraphQL API or REST v1 to REST v2. It inventories which API each call site uses, rewrites the call sites, and verifies the result.                                    |
| **runpod-cloud-migrate**  | Moves a project to Runpod from another cloud or AI platform. It inventories what the project uses, maps it with a per-platform playbook, plans, ports the code, and verifies the result.           |

The plugin also includes a collection of worked, end-to-end reference tasks, such as deploying a Whisper endpoint or running a model on a Pod, that guide your agent through common workflows.

## What you can do <a href="#what-you-can-do" id="what-you-can-do"></a>

Once installed, you can ask your agent to perform tasks like the following:

| Category          | Example prompt                                    |
| ----------------- | ------------------------------------------------- |
| Create resources  | ”Create a Pod with an RTX 4090”                   |
| List resources    | ”List my Pods” or “Show my Serverless endpoints”  |
| GPU availability  | ”What GPUs are available?”                        |
| Account info      | ”Show my account balance”                         |
| Deploy endpoints  | ”Deploy a Serverless endpoint using my template”  |
| Manage Pods       | ”Stop my Pod” or “SSH into my Pod”                |
| Deploy with Flash | ”Deploy this function to a remote GPU with Flash” |
| Local development | ”Start a local dev server with Flash”             |

## Migrate an existing integration <a href="#migrate-an-existing-integration" id="migrate-an-existing-integration"></a>

If you already have an integration built on the GraphQL API or REST v1, the `/runpod:migrate` command moves it to REST v2. It inventories which API version each part of your code uses, then rewrites the call sites, flags breaking changes, and verifies the result. It migrates one file at a time, with one commit per file. Because it edits and commits your code as it goes, run it on a feature branch and review each commit before you merge or deploy. The command takes an optional scope and path:

```
/runpod:migrate [scope: all | rest | graphql] [path]
```

`scope` defaults to `all`, which covers both REST v1 and GraphQL. Use `rest` to target REST v1 only, or `graphql` to target GraphQL only. `path` defaults to the current directory. For example, to migrate only the REST v1 code under `src/`:

```
/runpod:migrate rest src/
```

Running the command requires the Runpod skills plugin installed in your coding agent (see [Quick start](agent-skills-for-ai-coding-tools.md#quick-start)). For a manual walkthrough of the API changes, see the [migration guide](https://docs.runpod.io/api-reference-v2/migrate-from-v1).

## Migrate from another platform <a href="#migrate-from-another-platform" id="migrate-from-another-platform"></a>

If your workloads run on another cloud or AI platform, the `/runpod:migrate-cloud` command moves them to Runpod. It scans your repository for the platforms it depends on, proposes a plan with a cost estimate, and waits for your approval before it creates anything. It then migrates one workload at a time and verifies each with a real request. See [Migrate to Runpod](https://docs.runpod.io/migrate/overview) for the guide to each platform.

## Native install options <a href="#native-install-options" id="native-install-options"></a>

The `npx skills add` command above works everywhere. If you’d rather install the plugin through your agent’s native marketplace, use the route for your agent below. Each route installs the same router and skills.

### Claude Code <a href="#claude-code" id="claude-code"></a>

Add the marketplace, install the plugin, then reload:

```
/plugin marketplace add runpod/runpod-plugins-official
/plugin install runpod@runpod
/reload-plugins
```

Installing the plugin also wires up the hosted Runpod MCP server. To authenticate it, run `/mcp`, select **runpod**, and choose **Sign in with Runpod**.

### Codex <a href="#codex" id="codex"></a>

```
codex plugin marketplace add https://github.com/runpod/runpod-plugins-official.git
```

Run `codex /plugins`, open the **Runpod** tab, and install (reload if prompted). If the Runpod MCP tools don’t appear, add the hosted server manually:

```
codex mcp add runpod --url https://mcp.runpod.io/
```

### Gemini <a href="#gemini" id="gemini"></a>

Gemini can install the plugin natively through the bundled `gemini-extension.json`. Follow your client’s extension documentation to add it.

## Connecting the MCP server on other agents <a href="#connecting-the-mcp-server-on-other-agents" id="connecting-the-mcp-server-on-other-agents"></a>

The hosted Runpod MCP server gives your agent structured control-plane tools for managing Pods, endpoints, and other resources. Claude Code and Codex set it up automatically when you install the plugin. On other agents, run the installer with your agent’s id. It writes the config without prompts:

```
npx @runpod/mcp-server@latest add --client <id>
```

Run `npx @runpod/mcp-server@latest add --list` to see the supported ids (Cursor, Windsurf, VS Code, opencode, Pi, and Claude Desktop). For other agents, see [Onboard your agent to Runpod](https://docs.runpod.io/agent-setup#2-register-the-mcp-server). You sign in with Runpod in the browser the first time the agent calls a Runpod tool. To use an API key instead, pass it as a bearer header when you add the server. For example, in Claude Code:

```
claude mcp add --transport http runpod -s user https://mcp.runpod.io/ \
  --header "Authorization: Bearer $RUNPOD_API_KEY"
```

## Update and uninstall <a href="#update-and-uninstall" id="update-and-uninstall"></a>

To update the plugin to the latest version:

```
# Claude Code:
/plugin marketplace update runpod

# Codex:
codex plugin marketplace upgrade runpod

# skills.sh:
npx skills add runpod/runpod-plugins-official
```

In Claude Code, run `/reload-plugins` after updating. To uninstall:

```
# Claude Code:
/plugin uninstall runpod@runpod

# Codex:
codex plugin marketplace remove runpod

# skills.sh:
npx skills remove runpod
```

If a command reports a name mismatch, list what’s installed first with `/plugin marketplace list` (Claude Code), `codex plugin marketplace list` (Codex), or `npx skills list` (skills.sh), then use the name shown.

## Learn more <a href="#learn-more" id="learn-more"></a>

## Runpod skills repository <a href="#r_faimndq6lkn4t9" id="r_faimndq6lkn4t9"></a>

Source code and full skill definitions.

## skills.sh <a href="#r_naimndq6lkn4t9" id="r_naimndq6lkn4t9"></a>

The skills platform with the full list of compatible AI agents.

## Runpod CLI reference <a href="#r_vaimndq6lkn4t9" id="r_vaimndq6lkn4t9"></a>

Full runpodctl documentation.

## MCP servers <a href="#r_17aimndq6lkn4t9" id="r_17aimndq6lkn4t9"></a>

Another way to integrate AI tools with Runpod.Last modified on December 7, 2026<a href="https://github.com/runpod/docs/edit/main/get-started/agent-skills.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/get-started/agent-skills" target="_blank">Raise issue</a>
