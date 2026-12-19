# Claude Code

Claude Code speaks the Anthropic Messages API. Point it at Console with two environment variables and use any paid or Go model, including GPT, Gemini, and open models. Console translates the request for models that don’t accept Anthropic Messages.

**Note**

The [Console CLI](harnesses.md#console-cli) sets up Claude Code with one command, including the workspace’s policies, MCP servers, skills and instructions. Run `npx @opencode/console setup claude-code`, adding `--go` on a Go workspace so every alias stays in Go. The steps below set it up by hand.

{% code title="Terminal" %}
```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```
{% endcode %}

Replace `oc_sk_...` with a [personal API key](harnesses.md#get-an-api-key).

## Configure <a href="#configure" id="configure"></a>

Set the variables in `~/.claude/settings.json` to use Console in every session. Map the `opus`, `sonnet`, and `haiku` aliases to Console models so `/model` and background tasks use them.

{% code title="~/.claude/settings.json" %}
```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```
{% endcode %}

Claude Code appends `/v1/messages` to the base URL, so leave that path off. Run `/status` to confirm the base URL and token are active.

**Note**

Use `ANTHROPIC_AUTH_TOKEN`, not `ANTHROPIC_API_KEY`. If you are signed in to a Claude account, run `/logout` first so Claude Code doesn’t send that login to Console.

## Go <a href="#go" id="go"></a>

Use the Go base URL and a key from a workspace with a [Go](../go.md) subscription, and keep every alias on [Go’s models](../go.md#models). Claude Code runs background tasks on the `haiku` alias, so give it a Go model with a large allowance. Once a model’s monthly Go allowance is spent, its requests are refused, or with [Use balance](../go.md) on they bill your balance.

{% code title="~/.claude/settings.json" %}
```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_MODEL": "glm-5.3",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.3",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "kimi-k3.1-pro",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "hy4-flash"
  }
}
```
{% endcode %}

The [Console CLI](harnesses.md#console-cli) sets the same aliases with `npx @opencode/console setup claude-code --go`.

## Models <a href="#models" id="models"></a>

Use any model ID from the [Console](../console-models.md#endpoints) or [Go](../go.md#endpoints) table. Switch models in a session with `/model`, or pick one for a single run.

{% code title="Terminal" %}
```bash
claude --model kimi-k3
```
{% endcode %}

## Console MCP <a href="#console-mcp" id="console-mcp"></a>

Add the [Console MCP](harnesses.md#console-mcp) server for all your projects.

{% code title="Terminal" %}
```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```
{% endcode %}

Run `/mcp` in Claude Code, select `opencode-console`, and sign in from the browser.
