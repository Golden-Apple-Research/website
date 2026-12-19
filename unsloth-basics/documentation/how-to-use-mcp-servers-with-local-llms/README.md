---
description: Learn how to connect MCP Servers to open AI models with screenshots.
---

# How to Use MCP Servers with Local LLMs

This step-by-step guide shows you how to connect **Model Context Protocol (MCP)** servers to local LLMs like [Qwen](https://unsloth.ai/docs/models/qwen3.6) or [Gemma](https://unsloth.ai/docs/models/gemma-4), so any model you run can call external tools and services via MCP. Connecting MCP to a local model lets it securely use your local files, apps, databases, and tools instead of only chatting from memory, to build a more useful, private, and interchangeable AI assistant that can act on your real environment.

We'll use the open-source repos <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth</a> and [llama.cpp](./#llama.cpp-guide) as they are popular frameworks for local model inference/deployment. MCP works for local GGUF models and cloud [provider models](https://unsloth.ai/docs/integrations/connections). **We'll also show how** [**multiple MCP Servers**](./#using-multiple-mcp-servers) **can be utilized.**

MCP tools work alongside other model capabilities such as [code execution](https://unsloth.ai/docs/new/studio/chat#code-execution) and [web search](https://unsloth.ai/docs/new/studio/chat#advanced-web-search), so a single model can search the web, run code, and call your connected services in the same thread.

### Use Cases <a href="#use-cases" id="use-cases"></a>

Once an MCP server is connected, you can ask your local model to do many automated tasks. A few examples:

* **Search docs:** “Find the relevant docs and summarize the setup steps.” - Context7 can be used.
* **Analyze a codebase:** “Map out this repo and explain where authentication, billing, and data access happen.” - The GitHub official MCP and GitMCP can be used to analyze repos.
* **Search the web with embeddings** - Exa's MCP Server can be used for semantic web searches with contextual embedding support.
* **Debug websites UIs** - The Playwright and Chrome DevTools MCP Servers can be used to drive websites to find fixes to issues.

### Quickstart <a href="#quickstart" id="quickstart"></a>

We'll be using two ways to connect your local model on your device to MCP Servers. Both use open-source packages: <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth</a> and <a href="https://llama.cpphttps/github.com/ggml-org/llama.cpp" target="_blank">llama.cpp</a> to run, serve and deploy your model.

<a href="./#unsloth-guide" class="button primary">Unsloth MCP Guide</a> <a href="./#llama.cpp-guide" class="button primary">Llama.cpp MCP Guide</a>

### 🦥 Unsloth Guide <a href="#unsloth-guide" id="unsloth-guide"></a>

In this example we'll use Unsloth to connect any local model like [Qwen3.6](https://unsloth.ai/docs/models/qwen3.6) or [Gemma 4](https://unsloth.ai/docs/models/gemma-4) with the MCP Servers: <a href="https://mcp.vercel.com/" target="_blank">Vercel</a>, <a href="https://context7.com/" target="_blank">Context7</a>, <a href="https://exa.ai/" target="_blank">Exa</a> and <a href="https://huggingface.co/docs/hub/en/agents-mcp" target="_blank">Hugging Face</a>. We'll then ask a model what it can do with it. The same steps work for any MCP server.

1

#### Setup Unsloth <a href="#setup-unsloth" id="setup-unsloth"></a>

The easiest way to get started is by installing the [Unsloth Desktop](https://unsloth.ai/docs/desktop) app. It supports [MacOS](https://unsloth.ai/docs/get-started/install/mac), Linux, [Windows](https://unsloth.ai/docs/get-started/install/windows-installation), [NVIDIA](https://unsloth.ai/docs/get-started/install/pip-install), [AMD](https://unsloth.ai/docs/get-started/install/amd), Intel and CPU setups.

<a href="https://unsloth.ai/download" class="button primary">Download Unsloth</a>

* <a href="https://unsloth.ai/download/mac" target="_blank">Download for macOS</a>
* <a href="https://unsloth.ai/download/windows" target="_blank">Download for Windows</a>
* <a href="https://unsloth.ai/download/linux" target="_blank">Download for Linux</a>

Or, if you prefer manual installation:

**MacOS, Linux, WSL:**

```
curl -fsSL https://unsloth.ai/install.sh | sh
```

**Windows PowerShell:**

```
irm https://unsloth.ai/install.ps1 | iex
```

[See here](https://unsloth.ai/docs/desktop#get-started) for detailed instructions.

2

#### **Enable MCP** <a href="#enable-mcp" id="enable-mcp"></a>

Click on "MCP" in the chat toolbar.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FqNVeCtCvYRMqKT9sSZey%252Fimage.png%3Falt%3Dmedia%26token%3D9755a1cc-8118-40ba-ba1f-3b9ac0ef773d&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=43cc699445183eff95cb9a3e9879cc78&#x26;sv=3" alt="" height="1413" width="2880">

Unsloth Studio by default has MCP support for Context7, Exa and Hugging Face. Turning on Exa [web search](https://unsloth.ai/docs/new/studio/chat#advanced-web-search) will disable the default search tool which we have.

3

#### **Adding custom MCP servers** <a href="#adding-custom-mcp-servers" id="adding-custom-mcp-servers"></a>

To add the Vercel MCP server, click on "Add custom MCP", and you will get a pop-up:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FaO9zf15MX1jWL7nOmdyK%252Fimage.png%3Falt%3Dmedia%26token%3D8ae977f0-8388-414c-9fbd-ae1efff464f2&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=c980e2ddd8f5196bcc236a7649fe6f1b&#x26;sv=3" alt="" height="1413" width="2880">

Fill in the server details:

1. **Display name**: a friendly label, e.g. `Vercel`.
2. **URL**: the server's base endpoint, e.g. `https://mcp.vercel.com`.
3. Choose an authentication method below.

{% tabs %}
{% tab title="OAuth sign-in" %}
For servers that require browser-based authentication (GitHub, Linear, Vercel, etc.), turn on **Use OAuth sign-in**. A browser window will open on first connect so you can authorize Unsloth.
{% endtab %}

{% tab title="Custom header" %}
For servers that authenticate with a token, leave OAuth off and click **Add header** under **Custom headers**. Add an `Authorization` header with your token:
{% endtab %}
{% endtabs %}

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FbgCzTby2rF3qgleWLNXA%252Fmcp-server-added.png%3Falt%3Dmedia%26token%3D8095e37e-a4fa-4857-a5aa-0562af526eca&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=38ba48a04c673c5f22916412f00282f7&#x26;sv=3" alt="" height="1530" width="2936">

4

#### **Test & add** <a href="#test-and-add" id="test-and-add"></a>

Click **Test connection** to confirm Unsloth can reach the server. Once it succeeds, click **Add server** to save it.

If **Test connection** fails, check that the URL is the server's base endpoint (not a docs page) and that your authentication method is correct. See Troubleshooting below.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FJeR2x79EkJaG4jYuOiBt%252Fmcp-add-server.png%3Falt%3Dmedia%26token%3D38c4fdee-130f-415b-8c5d-e906f13c1555&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=cab6fe2d07bd6c42a4084ab47d67666c&#x26;sv=3" alt="" height="1530" width="2936">

5

#### **Verify tools loaded** <a href="#verify-tools-loaded" id="verify-tools-loaded"></a>

The server now appears in the MCP Servers list. Unsloth fetches its tools automatically and shows a confirmation, e.g. _Refreshed "Vercel" (18 tools)_.

Each server has controls to **toggle** it on/off, **refresh** its tools, **edit** it, or **delete** it. Make sure both the server's toggle and the **Use MCP Servers** master toggle are on, then close the dialog.

It'll be highlighted if enabled. You can also disable them by simply clicking on them again.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FgunafFRR6EdrF0xXjIuG%252Fimage.png%3Falt%3Dmedia%26token%3D3a91e79f-33d0-44da-a7a3-ded37a34b594&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=c2f4acf7a2508cb90a79f7050309d1f2&#x26;sv=3" alt="" height="1413" width="2880">

6

#### **Use it in chat** <a href="#use-it-in-chat" id="use-it-in-chat"></a>

Pick any model from the **Select model** dropdown and start chatting. The model can now call the server's tools on its own when your request calls for it.

Above, a local `gemma-4-E2B-it-GGUF` was asked _"Can you use Vercel MCP server?"_ and reported the actions it can take: managing projects, analysing logs, listing teams, generating access links, checking domains, and searching Vercel's documentation.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FoenMZ3aZx2yUX9ueAbmy%252Fmcp-chat-usecase.png%3Falt%3Dmedia%26token%3D4284a8da-e77f-4961-8154-742cd75e4b01&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=85b27362445069a89e5b2d88d5f9451d&#x26;sv=3" alt="" height="1530" width="2936">

#### Using multiple MCP servers <a href="#using-multiple-mcp-servers" id="using-multiple-mcp-servers"></a>

How about calling multiple MCP servers like 3? We'll use Unsloth Studio's default Exa, Context7 & Hugging Face provided MCP servers and enable all 3.

If you ask "Can Unsloth support Qwen finetuning", Exa will provide great details on it:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FbqfXsWpuNJksyX2cLgfz%252Fimage.png%3Falt%3Dmedia%26token%3D9f66e3e9-0e78-4016-853d-a7a8b63c4d25&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d4f29413f8a4906b2b63e5faf630ba70&#x26;sv=3" alt="" height="1413" width="2880">

Then as a follow up "Search Unsloth docs on how to do this", and Context7 is used for docs:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FrPFQ90O4o8SIydVhDndx%252Fimage.png%3Falt%3Dmedia%26token%3D35a48ee5-974b-45de-aba9-e9fb1e7833dd&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4de2e580b8084ef335ea759a12c385e0&#x26;sv=3" alt="" height="1413" width="2880">

Then type "Search Hugging Face for unsloth/Qwen models", and Hugging Face's MCP Server will be called:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F9KPBtO3VFxC6Y9e4Hl0d%252Fimage.png%3Falt%3Dmedia%26token%3D1c1757dc-4ccb-424f-b98b-29ae173df757&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=f5bdc010e3f08dd718e97301081a3ecf&#x26;sv=3" alt="" height="1413" width="2880">

#### Another Specific Use case Example <a href="#another-specific-use-case-example" id="another-specific-use-case-example"></a>

Once a server is connected, ask the model to do real work in plain language. A few examples with the Vercel server:

* **Debug a failing build**: _"Pull the build logs for my latest deployment and tell me why it failed."_
* **Check deployment status**: _"List my most recent deployments and their status."_
* **Search the docs**: _"Search the Vercel docs for how to set up a custom domain."_
* **Domain research**: _"Is `myproject.dev` available, and how much would it cost?"_

### 🦙 Llama.cpp Guide <a href="#llama.cpp-guide" id="llama.cpp-guide"></a>

1

#### Install or build llama.cpp <a href="#install-or-build-llama.cpp" id="install-or-build-llama.cpp"></a>

**macOS:**

Or for **Linux, Windows, WSL** build from source:

A source build does not install llama-server on PATH. From the directory where you ran git clone, add the build output directory to PATH in the terminal that will run the server. On Linux or WSL (Bash):

On native Windows with the default Visual Studio generator, Release executables are in llama.cpp\build\bin\Release. In PowerShell:

With a single-configuration generator such as Ninja on Windows, use .\llama.cpp\build\bin instead. Repeat the PATH setup in each new server terminal, using the absolute path to your checkout if you have changed directories. The following multiline command examples use Bash syntax; on native PowerShell, put each command on one line or replace Bash line-continuation backslashes with PowerShell backticks. Homebrew users can keep using llama-server directly.

2

#### Start llama-server with a GGUF <a href="#start-llama-server-with-a-gguf" id="start-llama-server-with-a-gguf"></a>

We are using [Gemma 4](https://unsloth.ai/docs/models/gemma-4) E4B GGUF in this example:

For the bigger Gemma 4 26B-A4B model:

For more inference parameter adjustments, see our [Gemma 4 guide](https://unsloth.ai/docs/models/gemma-4).

You can test the server:

3

#### Create an MCP filesystem sandbox <a href="#create-an-mcp-filesystem-sandbox" id="create-an-mcp-filesystem-sandbox"></a>

Copy the absolute path. Create a separate project folder for your MCP host:

Create `server_config.json`:

Replace the path with your real workspace path. IBM’s `mcp-cli` docs use this same `server_config.json` shape and the same `npx -y @modelcontextprotocol/server-filesystem /path/to/allowed/files` filesystem configuration.

4

#### Run a terminal MCP host against llama.cpp <a href="#run-a-terminal-mcp-host-against-llama.cpp" id="run-a-terminal-mcp-host-against-llama.cpp"></a>

Use IBM’s `mcp-cli`; it is a command-line MCP client/host with chat mode, tool discovery, and custom OpenAI-compatible provider support. Its docs recommend `uvx mcp-cli --help`, support project `server_config.json`, and support runtime custom OpenAI-compatible providers via `--api-base` and `--api-key`.

`mcp-cli` needs a config file to start up. So it's necessary to add a step to create it. For example:

Then run:

Then try:

Then:

`mcp-cli` has tool-call confirmation enabled by default, so you should see prompts before tool execution.

**Full code example:**

### Game engines and 3D apps <a href="#game-engines-and-3d-apps" id="game-engines-and-3d-apps"></a>

Unsloth has one-click MCP entries for **Blender**, **Unity**, **Unreal Engine**, **Godot**, **Figma** and **Roblox Studio**. See [Game Engines and 3D Apps](blender-unreal-engine-unity-godot-roblox-with-local-models.md) for step-by-step setup and demos.

Qwen3.8-27B building a village in Unreal Engine 5.8 from Unsloth chat.

### Local MCP servers with Remote access or LAN access <a href="#local-mcp-servers-with-remote-access-or-lan-access" id="local-mcp-servers-with-remote-access-or-lan-access"></a>

Besides `http(s)://` URLs, the **URL or executable** field also accepts a local command such as `npx`, `uvx` or the path to a server binary, with its arguments in the **Arguments** rows. These local (stdio) servers run as a program on your computer.

While **Remote access** or **LAN access** is on in Settings (or Unsloth was started with `--secure`), Unsloth is reachable from other devices, so local commands are turned off and saving one shows:

You can still use local MCP servers in two ways:

1.  **Run the server over HTTP on your own machine (recommended).** Many MCP servers can serve HTTP themselves. Start it bound to `127.0.0.1` so only this computer can reach it, then add its address as the URL. For example, for <a href="https://github.com/nervsystems/osmmcp" target="_blank">osmmcp</a>:

    Then add `http://127.0.0.1:7082/mcp` in the MCP dialog. This works in Unsloth Desktop and Studio with Remote access on. Run the MCP server on the computer running Unsloth, not on the device you browse from; with [Docker](https://unsloth.ai/docs/get-started/install/docker), `127.0.0.1` is the container itself, so start the server inside the container (`docker exec`). For a server that only speaks stdio, an stdio-to-HTTP bridge such as <a href="https://github.com/sparfenyuk/mcp-proxy" target="_blank">mcp-proxy</a> does the same job, e.g. `mcp-proxy --port=8099 uvx mcp-server-fetch`, then add `http://127.0.0.1:8099/mcp`.
2.  **Allow local commands explicitly (Studio).** Start Studio with the variable set yourself, and local commands stay enabled while Remote access or LAN access is on:

    On Windows PowerShell: `$env:UNSLOTH_STUDIO_ALLOW_STDIO_MCP = "1"; unsloth studio`.

{% hint style="warning" %}
With option 2, anyone who can sign in to your Studio over the network can run programs on your computer through an MCP server. Only use it with a strong password on networks you trust, and prefer option 1.
{% endhint %}

### Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

If a server fails to connect or its tools don't appear, check the URL is the server's base endpoint (e.g. `https://mcp.vercel.com`), not a docs or dashboard page. For OAuth servers, complete the browser sign-in when it opens; for token-based servers, verify the `Authorization` header and that the token is valid.

If saving a local command fails with "Local commands are disabled while Remote Access is on", see [Local MCP servers with Remote access or LAN access](./#local-mcp-servers-with-remote-access-or-lan-access).

Click **Refresh** if tools don't show up after connecting, and make sure both the individual server toggle and the **Use MCP Servers** master toggle are on.

### Security notes <a href="#security-notes" id="security-notes"></a>

Only connect MCP servers you trust. Review requested permissions and keep human confirmation enabled for actions that read private data, change deployments, purchase domains, or modify projects. Be especially careful when combining MCP servers with web search or other tools, because prompt-injected content can try to trigger unwanted tool calls.

### Popular MCP Servers <a href="#popular-mcp-servers" id="popular-mcp-servers"></a>

Here is a list of some popular and useful MCP Servers you can connect to:

MCP serverBest forWhy it’s useful

**GitHub MCP**

Repos, issues, PRs, code search, Actions

Official GitHub MCP with remote and local setup, covering repos, issues, pull requests, Actions, code security, and more. (<a href="https://github.com/github/github-mcp-server" target="_blank">GitHub</a>)

**Context7**

Fresh library docs and examples

Pulls current, version-specific docs for coding assistants instead of relying on stale training data. Uses `https://mcp.context7.com/mcp`. (<a href="https://github.com/upstash/context7" target="_blank">GitHub</a>)

**Notion MCP**

Docs, notes, tasks, project knowledge

Good for teams using Notion for specs, PRDs, roadmaps, or notes. Hosted MCP can read and write workspace content. (<a href="https://developers.notion.com/guides/mcp/overview" target="_blank">Notion Developers</a>)

**Slack MCP**

Team conversation search

Lets AI tools query Slack messages, channels, files, threads, and member info; actions depend on permissions. (<a href="https://slack.com/help/articles/48855576908307-Guide-to-the-Slack-MCP-server" target="_blank">Slack</a>)

**Linear MCP**

Issues, projects, product workflows

Official remote MCP for finding, creating, and updating Linear issues, projects, comments, and related objects. (<a href="https://linear.app/changelog/2025-05-01-mcp" target="_blank">Linear</a>)

**Vercel MCP**

Deployments, logs, docs, domains

Useful for frontend/web workflows: inspect deployments, logs, docs, and project context. Check client compatibility first. (<a href="https://vercel.com/docs/agent-resources/vercel-mcp?utm_source=chatgpt.com" target="_blank">Vercel</a>)

**Sentry MCP**

Production debugging

Helps agents inspect Sentry issues, traces, errors, and performance data in human-in-the-loop dev workflows. (<a href="https://github.com/getsentry/sentry-mcp" target="_blank">GitHub</a>)

**Filesystem / local files MCP**

Local project files

Useful for local LLM setups, usually via `stdio`. Reference servers are best treated as examples or starting points. (<a href="https://github.com/modelcontextprotocol/servers" target="_blank">GitHub</a>)

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>AMD</td><td><a href="../train-and-run-models-on-amd-gpus-with-unsloth.md">train-and-run-models-on-amd-gpus-with-unsloth.md</a></td></tr><tr><td><strong>Next</strong></td><td>Blender, Unreal Engine, Unity with Local Models</td><td><a href="blender-unreal-engine-unity-godot-roblox-with-local-models.md">blender-unreal-engine-unity-godot-roblox-with-local-models.md</a></td></tr></tbody></table>

Last updated 1 month ago
