# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com/) includes OpenCode providers for pay-as-you-go and Go. It picks the right API for each paid or Go model. Free-tier chat models require OpenCode and return HTTP `403` from Hermes.

**Note**

The [Console CLI](harnesses.md#console-cli) sets up Hermes with one command, including the workspace’s policies, MCP servers, skills and instructions. It needs Hermes v0.22.6 or later. Run `npx @opencode/console setup hermes`, then `hermes gateway restart`. The steps below set it up by hand.

| Provider       | Plan          | Key variable           |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Pay-as-you-go | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Configure <a href="#configure" id="configure"></a>

Run the model setup and select **OpenCode Zen** for pay-as-you-go or **OpenCode Go** for Go.

{% code title="Terminal" %}
```bash
hermes model
```
{% endcode %}

Paste a [personal API key](harnesses.md#get-an-api-key), then choose a model. Hermes saves the key to `~/.hermes/.env` and the selection to `~/.hermes/config.yaml`.

{% code title="~/.hermes/config.yaml" %}
```yaml
model:
  provider: opencode-go
  default: kimi-k3
```
{% endcode %}

**Note**Go requires a session ID on every request. Hermes v0.21.6 and later send it automatically.

## Models <a href="#models" id="models"></a>

Use model IDs from the [Console](../console-models.md#endpoints) or [Go](../go.md#endpoints) table without a prefix. Switch models in a session with `/model`, or pick one for a single run.

{% code title="Terminal" %}
```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```
{% endcode %}

## Console MCP <a href="#console-mcp" id="console-mcp"></a>

Add the [Console MCP](harnesses.md#console-mcp) server with OAuth, then sign in from the browser.

{% code title="Terminal" %}
```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```
{% endcode %}

Or add it to `~/.hermes/config.yaml` and run `/reload mcp` in a session.

{% code title="~/.hermes/config.yaml" %}
```yaml
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```
{% endcode %}
