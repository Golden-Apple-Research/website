# OpenClaw

[OpenClaw](https://openclaw.ai/) includes OpenCode providers for pay-as-you-go and Go. It picks the right API for each paid or Go model and sends a session ID with every Go request. Free-tier chat models require OpenCode and return HTTP `403` from OpenClaw.

**Note**

The [Console CLI](harnesses.md#console-cli) sets up OpenClaw with one command, including the workspace’s policies, MCP servers, skills and instructions. Run `npx @opencode/console setup openclaw`, then `openclaw gateway restart`. The steps below set it up by hand.

| Provider      | Plan          | Model prefix      |
| ------------- | ------------- | ----------------- |
| `opencode`    | Pay-as-you-go | `opencode/...`    |
| `opencode-go` | Go            | `opencode-go/...` |

The Go provider ships with OpenClaw. The pay-as-you-go provider is a plugin; install it if `openclaw models list` doesn’t show it.

{% code title="Terminal" %}
```bash
openclaw plugins install @openclaw/opencode-provider
```
{% endcode %}

## Sign in <a href="#sign-in" id="sign-in"></a>

Sign in from the browser instead of pasting a key. It needs OpenClaw 2026.11.7 or later.

{% code title="Terminal" %}
```bash
openclaw models auth login --provider opencode-go --method oauth
```
{% endcode %}

Open the link OpenClaw prints, confirm the code in Console, and pick a workspace with a [Go](../go.md) subscription. OpenClaw keeps and refreshes the sign-in itself.

Each provider signs in separately. Sign in to `opencode` too for pay-as-you-go models.

{% code title="Terminal" %}
```bash
openclaw models auth login --provider opencode --method oauth
```
{% endcode %}

You can also choose **OpenCode Go (browser sign-in)** during `openclaw onboard`, with `/login` in chat, or from **Settings › Models › Add account**.

## Use an API key <a href="#use-an-api-key" id="use-an-api-key"></a>

Both providers read the same key from `OPENCODE_API_KEY`. Create a [personal API key](harnesses.md#get-an-api-key) and pass it to onboarding.

{% code title="Terminal" %}
```bash
openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"
```
{% endcode %}

Or set it in `~/.openclaw/openclaw.json`.

{% code title="~/.openclaw/openclaw.json" %}
```json5
{
  env: { vars: { OPENCODE_API_KEY: "oc_sk_..." } },
  agents: { defaults: { model: { primary: "opencode-go/kimi-k3" } } },
}
```
{% endcode %}

A key from a workspace without Go still lists Go’s models, but requests to them fail until the workspace subscribes.

## Models <a href="#models" id="models"></a>

Select a model as `<provider>/<model-id>`, using IDs from the [Console](../console-models.md#endpoints) or [Go](../go.md#endpoints) table. OpenClaw reads the model list from Console, so new models appear without an update.

{% code title="Terminal" %}
```bash
openclaw models list --provider opencode-go
```
{% endcode %}

Set the default model for your agents.

{% code title="Terminal" %}
```bash
openclaw config set agents.defaults.model.primary "opencode-go/kimi-k3"
```
{% endcode %}

## Console MCP <a href="#console-mcp" id="console-mcp"></a>

Add the [Console MCP](harnesses.md#console-mcp) server with OAuth, then sign in from the browser. On OpenClaw 2026.12.1 and later, `openclaw mcp login` runs while the Gateway is running (on older releases, stop the Gateway first and start it again afterwards, or sign in from **Settings › MCP**).

{% code title="Terminal" %}
```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```
{% endcode %}
