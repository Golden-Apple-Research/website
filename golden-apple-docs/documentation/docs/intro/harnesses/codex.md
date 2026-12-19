# Codex

Codex speaks the OpenAI Responses API. Point it at Console and use any paid or Go model, including Claude, Gemini, and open models. Console translates the request for models that don’t accept Responses.

**Note**

The [Console CLI](harnesses.md#console-cli) sets up Codex with one command, including the workspace’s policies, MCP servers, skills and instructions. Run `npx @opencode/console setup codex`. The steps below set it up by hand.

## Configure <a href="#configure" id="configure"></a>

Add Console as a model provider in `~/.codex/config.toml` and make it the default.

{% code title="~/.codex/config.toml" %}
```toml
model = "gpt-6.1-sol"
model_provider = "opencode"

[model_providers.opencode]
name = "OpenCode Console"
base_url = "https://opencode.ai/inference/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```
{% endcode %}

Codex appends `/responses` to the base URL and reads the key from `env_key`. Create a [personal API key](harnesses.md#get-an-api-key), then export it.

{% code title="Terminal" %}
```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```
{% endcode %}

**Note**

Codex only reads model providers from `~/.codex/config.toml`. A project’s `.codex/config.toml` cannot set them.

## Go <a href="#go" id="go"></a>

Use the Go base URL and a key from a workspace with a [Go](../go.md) subscription.

{% code title="~/.codex/config.toml" %}
```toml
model = "kimi-k3"
model_provider = "opencode-go"

[model_providers.opencode-go]
name = "OpenCode Go"
base_url = "https://opencode.ai/inference/go/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```
{% endcode %}

## Models <a href="#models" id="models"></a>

Set `model` to any model ID from the [Console](../console-models.md#endpoints) or [Go](../go.md#endpoints) table. Override it for one run with `--model`.

{% code title="Terminal" %}
```bash
codex --model claude-sonnet-5-5
```
{% endcode %}

Codex doesn’t know the context window or reasoning settings of models outside its own catalog. It uses generic defaults for them and prints a warning, which you can ignore.

## Profiles <a href="#profiles" id="profiles"></a>

Keep pay-as-you-go and Go side by side with a profile. Define both providers in `~/.codex/config.toml`, then add a profile file that switches to Go.

{% code title="~/.codex/go.config.toml" %}
```toml
model = "kimi-k3"
model_provider = "opencode-go"
```
{% endcode %}

{% code title="Terminal" %}
```bash
codex --profile go
```
{% endcode %}

## Console MCP <a href="#console-mcp" id="console-mcp"></a>

Add the [Console MCP](harnesses.md#console-mcp) server and sign in from the browser.

{% code title="Terminal" %}
```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```
{% endcode %}

If the sign-in doesn’t start automatically, run it yourself.

{% code title="Terminal" %}
```bash
codex mcp login opencode-console
```
{% endcode %}
