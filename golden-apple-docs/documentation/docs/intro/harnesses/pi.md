# Pi

[Pi](https://pi.dev/) includes OpenCode providers for pay-as-you-go and Go. It picks the right API for each paid or Go model. Free-tier chat models require OpenCode and return HTTP `403` from Pi.

**Note**

The [Console CLI](harnesses.md#console-cli) sets up Pi with one command, including the workspace’s policies, MCP servers, skills and instructions. Run `npx @opencode/console setup pi`. The steps below set it up by hand.

| Provider      | Plan          |
| ------------- | ------------- |
| `opencode`    | Pay-as-you-go |
| `opencode-go` | Go            |

## Configure <a href="#configure" id="configure"></a>

Both providers read the key from `OPENCODE_API_KEY`. Create a [personal API key](harnesses.md#get-an-api-key).

{% code title="Terminal" %}
```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```
{% endcode %}

You can also run `/login` in Pi and select the provider. Pi stores the key in `~/.pi/agent/auth.json`.

```
/login opencode
```

## Go <a href="#go" id="go"></a>

Use the `opencode-go` provider with a key from a workspace with a [Go](../go.md) subscription.

{% code title="Terminal" %}
```bash
pi --model opencode-go/kimi-k3
```
{% endcode %}

## Models <a href="#models" id="models"></a>

Select a model as `<provider>/<model-id>`, using IDs from the [Console](../console-models.md#endpoints) or [Go](../go.md#endpoints) table. List the models Pi knows about with `--list-models`.

{% code title="Terminal" %}
```bash
pi --list-models opencode-go
```
{% endcode %}

Set a default in `~/.pi/agent/settings.json`, or press `Ctrl+S` in the `/model` picker.

{% code title="~/.pi/agent/settings.json" %}
```json
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```
{% endcode %}

Run `pi update --models` when a new Console model doesn’t appear yet.

## Console MCP <a href="#console-mcp" id="console-mcp"></a>

Pi v0.99.0 and later support MCP. Add the [Console MCP](harnesses.md#console-mcp) server, then sign in from the browser.

{% code title="Terminal" %}
```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```
{% endcode %}
