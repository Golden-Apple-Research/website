# Harnesses

Console works with coding agents other than OpenCode. Point a harness at the Console gateway with an API key to use any paid or Go model, and usage is billed to your workspace like any other request.

| Harness                       | Pay-as-you-go | Go        | MCP |
| ----------------------------- | ------------- | --------- | --- |
| [Claude Code](claude-code.md) | Yes           | Yes       | Yes |
| [Codex](codex.md)             | Yes           | Yes       | Yes |
| [Hermes](hermes.md)           | Built in      | Built in  | Yes |
| [OpenClaw](openclaw.md)       | Plugin        | Built in  | Yes |
| [Pi](pi.md)                   | Built in      | Built in  | Yes |
| [Raycast](raycast.md)         | Extension     | Extension | Yes |

Free-tier chat models are only available from within OpenCode. Other harnesses receive HTTP `403` for those models, even with a Console API key. Use paid models or a Go subscription.

## Console CLI <a href="#console-cli" id="console-cli"></a>

The [Console CLI](https://github.com/anomalyco/opencode-console-cli) connects a harness to your workspace with one command. It needs Node.js 22 or later.

| Harness          | Command                                        |
| ---------------- | ---------------------------------------------- |
| Claude Code      | `npx @opencode/console setup claude-code`      |
| Codex            | `npx @opencode/console setup codex`            |
| Hermes           | `npx @opencode/console setup hermes`           |
| OpenClaw         | `npx @opencode/console setup openclaw`         |
| Pi               | `npx @opencode/console setup pi`               |
| DeepSeek Harness | `npx @opencode/console setup deepseek-harness` |

Your browser opens Console, where you approve the sign-in and pick the workspace. The harness then gets

* the workspace’s models, through Console
* the workspace’s policies, checked before every tool call
* the workspace’s MCP servers, skills and instructions

The CLI keeps the harness in sync with the workspace and updates itself.

To keep a harness’s own sign-in and models, such as a Claude or ChatGPT subscription, add `--keep-provider`. The harness still gets the workspace’s policies, MCP servers, skills and instructions. It works with Claude Code, Codex, Hermes and OpenClaw.

{% code title="Terminal" %}
```bash
npx @opencode/console setup codex --keep-provider
```
{% endcode %}

To set up a harness by hand, or one the CLI doesn’t cover, use an API key and the base URLs below.

## Get an API key <a href="#get-an-api-key" id="get-an-api-key"></a>

Harnesses authenticate with a Console API key. The quickest option is a [personal API key](../api/api-overview.md#personal-api-keys), which calls models as you.

1. Select the workspace in the [Console](https://opencode.ai/console) and choose **API keys** from the account menu.
2. Click **Create API key** and name the key. If you see **For**, leave **Me** selected.
3. Click **Create** and copy the key. It is shown only once.

```
oc_sk_1a2b3c4d5e6f_...
```

Usage counts toward your [member budget](../workspace/budgets.md#member-budgets). Use a key from a workspace with credits for pay-as-you-go, or from a workspace subscribed to [Go](../go.md) for Go.

For shared machines or CI, owners and admins can create a [service account](../api/api-overview.md#service-accounts) key instead, so usage isn’t tied to one person.

## Base URLs <a href="#base-urls" id="base-urls"></a>

Pay-as-you-go and Go are served from different base URLs. Use the one that matches your plan.

| Plan          | Base URL                           |
| ------------- | ---------------------------------- |
| Pay-as-you-go | `https://opencode.ai/inference`    |
| Go            | `https://opencode.ai/inference/go` |

Append the path for the API your harness speaks. Every API serves every paid and Go text model: Console sends a request to the model’s own endpoint when it speaks that API, and translates it otherwise.

| API                     | Path                                            |
| ----------------------- | ----------------------------------------------- |
| OpenAI Responses        | `/openai/v1/responses`                          |
| OpenAI Chat Completions | `/openai/v1/chat/completions`                   |
| Anthropic Messages      | `/anthropic/v1/messages`                        |
| Gemini                  | `/google/v1beta/models/<model>:generateContent` |

```
https://opencode.ai/inference/go/openai/v1/chat/completions
```

## Sessions <a href="#sessions" id="sessions"></a>

Send a stable session ID with every request so Console can route a conversation consistently and reuse its prompt cache. Go [requires it](../go.md#where-can-i-use-it).

```
x-opencode-session: ses_...
```

Console also recognizes the native session headers sent by Claude Code, Codex, Hermes, and Pi, and OpenClaw sends `x-opencode-session` itself, so none of them need extra configuration.

## Console MCP <a href="#console-mcp" id="console-mcp"></a>

Harnesses with MCP support can manage your workspace through the Console MCP server. It uses OAuth with dynamic client registration, so you sign in from the browser instead of pasting a key.

```
https://opencode.ai/console/mcp
```

Each harness page shows how to add it. OpenCode adds the server automatically as `opencode_console` when your workspace enables it, and asks you to sign in from the browser the first time it uses it.
