# CLI commands

Every command accepts `--help` for its full flag list, for example `opencode run --help`. Some server-backed commands accept `--standalone` to run a private server or `--server <url>` to target a specific one; check the command’s help for its supported flags.

## run <a href="#run" id="run"></a>

Sends a message and prints the reply without opening the interactive interface.

{% code title="Terminal" %}
```bash
$ opencode run "Explain this repository"
```
{% endcode %}

### CI <a href="#ci" id="ci"></a>

In CI, pass a provider API key as a secret and use standalone mode so the private server receives it. For example, this GitHub Actions job reviews the checked-out repository:

```yaml
name: OpenCode review
on: [pull_request]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm install --global @opencode/cli
      - run: opencode run --standalone --model anthropic/claude-sonnet-5-5 "Review this repository for correctness and summarize any issues."
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
```

Choose a model.

{% code title="Terminal" %}
```bash
$ opencode run --model anthropic/claude-sonnet-5-5 "Refactor parseToken"
```
{% endcode %}

Continue the last session.

{% code title="Terminal" %}
```bash
$ opencode run --continue "Now handle the expired case"
```
{% endcode %}

Emit newline-delimited JSON for scripts.

{% code title="Terminal" %}
```bash
$ opencode run --format json "List the TODO comments"
```
{% endcode %}

Attach files to the message.

{% code title="Terminal" %}
```bash
$ opencode run --file src/server.ts --file src/client.ts "Review these for bugs"
```
{% endcode %}

Run with a specific agent.

{% code title="Terminal" %}
```bash
$ opencode run --agent build "Fix the failing test"
```
{% endcode %}

Continue a specific session.

{% code title="Terminal" %}
```bash
$ opencode run --session ses_4f2a1c "Check edge cases"
```
{% endcode %}

Auto-approve permissions that are not explicitly denied.

{% code title="Terminal" %}
```bash
$ opencode run --auto "Fix the failing test"
```
{% endcode %}

Create the session archived so scripted or CI runs stay out of session lists and the inbox. The session still exists: `opencode session list` includes it, and you can open it by ID.

{% code title="Terminal" %}
```bash
$ opencode run --archived "Review this diff"
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode run --help
```
{% endcode %}

## mini <a href="#mini" id="mini"></a>

Starts the minimal interactive interface instead of the full-screen TUI.

{% code title="Terminal" %}
```bash
$ opencode mini
```
{% endcode %}

Continue the last session.

{% code title="Terminal" %}
```bash
$ opencode mini --continue
```
{% endcode %}

Start with a model and an initial prompt.

{% code title="Terminal" %}
```bash
$ opencode mini --model anthropic/claude-sonnet-5-5 --prompt "Summarize this repository"
```
{% endcode %}

Continue a specific session.

{% code title="Terminal" %}
```bash
$ opencode mini --session ses_4f2a1c
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode mini --help
```
{% endcode %}

## session <a href="#session" id="session"></a>

Manages sessions.

{% code title="Terminal" %}
```bash
$ opencode session list
```
{% endcode %}

Limit the list and print JSON.

{% code title="Terminal" %}
```bash
$ opencode session list --max-count 20 --format json
```
{% endcode %}

Delete a session and its child sessions.

{% code title="Terminal" %}
```bash
$ opencode session delete ses_9c1b08
```
{% endcode %}

Export session data as JSON.

{% code title="Terminal" %}
```bash
$ opencode session export ses_4f2a1c
```
{% endcode %}

Redact sensitive transcript and file data when exporting.

{% code title="Terminal" %}
```bash
$ opencode session export ses_4f2a1c --sanitize
```
{% endcode %}

Import session data from a JSON file or URL.

{% code title="Terminal" %}
```bash
$ opencode session import session.json
```
{% endcode %}

Import into a specific directory.

{% code title="Terminal" %}
```bash
$ opencode session import session.json --directory ~/code/project
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode session --help
```
{% endcode %}

## auth <a href="#auth" id="auth"></a>

Manages AI providers and credentials.

{% code title="Terminal" %}
```bash
$ opencode auth list
```
{% endcode %}

List them as JSON.

{% code title="Terminal" %}
```bash
$ opencode auth list --format json
```
{% endcode %}

Log in to a provider.

{% code title="Terminal" %}
```bash
$ opencode auth login anthropic
```
{% endcode %}

Log in with a specific authentication method.

{% code title="Terminal" %}
```bash
$ opencode auth login anthropic --method key
```
{% endcode %}

Log out of a saved account.

{% code title="Terminal" %}
```bash
$ opencode auth logout anthropic work
```
{% endcode %}

Switch the active account for an integration.

{% code title="Terminal" %}
```bash
$ opencode auth switch anthropic work
```
{% endcode %}

Export saved credentials and import them on another machine. The file contains secrets.

{% code title="Terminal" %}
```bash
$ opencode auth export anthropic > credentials.json
$ opencode auth import credentials.json
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode auth --help
```
{% endcode %}

## models <a href="#models" id="models"></a>

Lists every available model.

{% code title="Terminal" %}
```bash
$ opencode models
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode models --help
```
{% endcode %}

## mcp <a href="#mcp" id="mcp"></a>

Manages MCP (Model Context Protocol) servers.

{% code title="Terminal" %}
```bash
$ opencode mcp list
```
{% endcode %}

Add a remote server.

{% code title="Terminal" %}
```bash
$ opencode mcp add context7 --url https://mcp.context7.com/mcp
```
{% endcode %}

Add a local server to the global config.

{% code title="Terminal" %}
```bash
$ opencode mcp add everything --global -- npx -y @modelcontextprotocol/server-everything
```
{% endcode %}

Add a local server with an environment variable.

{% code title="Terminal" %}
```bash
$ opencode mcp add everything --env LOG_LEVEL=debug -- npx -y @modelcontextprotocol/server-everything
```
{% endcode %}

Add a remote server with a header.

{% code title="Terminal" %}
```bash
$ opencode mcp add context7 --url https://mcp.context7.com/mcp --header CONTEXT7_API_KEY=secret
```
{% endcode %}

Authenticate with an OAuth-capable remote server.

{% code title="Terminal" %}
```bash
$ opencode mcp auth sentry
```
{% endcode %}

Remove stored OAuth credentials for a server.

{% code title="Terminal" %}
```bash
$ opencode mcp logout sentry
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode mcp --help
```
{% endcode %}

## plugin <a href="#plugin" id="plugin"></a>

Manages plugins.

{% code title="Terminal" %}
```bash
$ opencode plugin list
```
{% endcode %}

Include built-in server plugins.

{% code title="Terminal" %}
```bash
$ opencode plugin list --builtin
```
{% endcode %}

Install a plugin and add it to the global configuration.

{% code title="Terminal" %}
```bash
$ opencode plugin add @example/opencode-tui
```
{% endcode %}

Check package plugins for updates.

{% code title="Terminal" %}
```bash
$ opencode plugin check
```
{% endcode %}

Update package plugins.

{% code title="Terminal" %}
```bash
$ opencode plugin update
```
{% endcode %}

Remove a plugin from global configuration.

{% code title="Terminal" %}
```bash
$ opencode plugin remove @example/opencode-tui
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode plugin --help
```
{% endcode %}

## stats <a href="#stats" id="stats"></a>

Shows shareable usage statistics.

{% code title="Terminal" %}
```bash
$ opencode stats
```
{% endcode %}

Show the last 7 days.

{% code title="Terminal" %}
```bash
$ opencode stats --days 7
```
{% endcode %}

Show model usage.

{% code title="Terminal" %}
```bash
$ opencode stats --models
```
{% endcode %}

Show cost and token details.

{% code title="Terminal" %}
```bash
$ opencode stats --cost
```
{% endcode %}

Print JSON instead of a report.

{% code title="Terminal" %}
```bash
$ opencode stats --json
```
{% endcode %}

Show only the current project.

{% code title="Terminal" %}
```bash
$ opencode stats --project .
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode stats --help
```
{% endcode %}

## serve <a href="#serve" id="serve"></a>

Starts the API and web server. See [Web](web.md).

{% code title="Terminal" %}
```bash
$ opencode serve
```
{% endcode %}

Bind to all interfaces on a fixed port.

{% code title="Terminal" %}
```bash
$ opencode serve --hostname 0.0.0.0 --port 4096
```
{% endcode %}

Allow a browser client from another origin.

{% code title="Terminal" %}
```bash
$ opencode serve --cors https://app.example.com
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode serve --help
```
{% endcode %}

## pair <a href="#pair" id="pair"></a>

Prints one-time links, plus a QR code of the first one, that sign a browser or app in to the server. Links expire after 5 minutes and work once.

{% code title="Terminal" %}
```bash
$ opencode pair
```
{% endcode %}

Use an external URL in the links.

{% code title="Terminal" %}
```bash
$ opencode pair --url https://dev.example.com
```
{% endcode %}

Pair from anywhere through an OpenTunnel remote address. This exposes the server to the internet, so the first time it enables remote access it explains this and asks you to accept. See [Remote access](web.md#remote-access).

{% code title="Terminal" %}
```bash
$ opencode pair --remote
```
{% endcode %}

Accept without a prompt, for example in a script without a terminal.

{% code title="Terminal" %}
```bash
$ opencode pair --remote --yes
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode pair --help
```
{% endcode %}

## service <a href="#service" id="service"></a>

Manages the background server. See [Web](web.md).

{% code title="Terminal" %}
```bash
$ opencode service start
```
{% endcode %}

Restart it.

{% code title="Terminal" %}
```bash
$ opencode service restart
```
{% endcode %}

Show its status.

{% code title="Terminal" %}
```bash
$ opencode service status
```
{% endcode %}

Stop it.

{% code title="Terminal" %}
```bash
$ opencode service stop
```
{% endcode %}

Read a setting.

{% code title="Terminal" %}
```bash
$ opencode service get hostname
```
{% endcode %}

Set a setting.

{% code title="Terminal" %}
```bash
$ opencode service set hostname 0.0.0.0
```
{% endcode %}

Allow an extra CORS origin.

{% code title="Terminal" %}
```bash
$ opencode service set cors https://app.example.com
```
{% endcode %}

Pass an environment variable to the server process.

{% code title="Terminal" %}
```bash
$ opencode service set env OPENCODE_LOG_LEVEL DEBUG
```
{% endcode %}

Reset a setting to its default.

{% code title="Terminal" %}
```bash
$ opencode service unset hostname
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode service --help
```
{% endcode %}

## reload <a href="#reload" id="reload"></a>

Reloads configuration without restarting the server. Running sessions continue with fresh services at the next step boundary.

{% code title="Terminal" %}
```bash
$ opencode reload
```
{% endcode %}

## api <a href="#api" id="api"></a>

Makes a request to the running server.

{% code title="Terminal" %}
```bash
$ opencode api GET /api/session
```
{% endcode %}

Call an operation ID with a query parameter.

{% code title="Terminal" %}
```bash
$ opencode api session.list --param limit=10
```
{% endcode %}

Send a JSON body.

{% code title="Terminal" %}
```bash
$ opencode api session.create --data '{"title": "New session"}'
```
{% endcode %}

Add a request header.

{% code title="Terminal" %}
```bash
$ opencode api GET /api/session -H "accept: application/json"
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode api --help
```
{% endcode %}

## acp <a href="#acp" id="acp"></a>

Starts an Agent Client Protocol server over stdin and stdout for editor integrations. It runs until the client closes the connection.

{% code title="Terminal" %}
```bash
$ opencode acp
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode acp --help
```
{% endcode %}

## debug <a href="#debug" id="debug"></a>

Provides debugging and troubleshooting tools.

{% code title="Terminal" %}
```bash
$ opencode debug agents
```
{% endcode %}

List configuration sources.

{% code title="Terminal" %}
```bash
$ opencode debug config
```
{% endcode %}

Write a heap snapshot of the running background server and print its path.

{% code title="Terminal" %}
```bash
$ opencode debug heap-dump
```
{% endcode %}

Write the snapshot into a directory of your choice.

{% code title="Terminal" %}
```bash
$ opencode debug heap-dump --directory ./snapshots
```
{% endcode %}

Show global paths.

{% code title="Terminal" %}
```bash
$ opencode debug paths
```
{% endcode %}

Print a single path.

{% code title="Terminal" %}
```bash
$ opencode debug paths db
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode debug --help
```
{% endcode %}

## upgrade <a href="#upgrade" id="upgrade"></a>

Upgrades OpenCode to the latest or a specific version. Alias: `update`.

{% code title="Terminal" %}
```bash
$ opencode upgrade
```
{% endcode %}

Upgrade to a specific version with a specific package manager.

{% code title="Terminal" %}
```bash
$ opencode upgrade 2.0.21 --method bun
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode upgrade --help
```
{% endcode %}

## uninstall <a href="#uninstall" id="uninstall"></a>

Stops background services, removes the global cache, and uninstalls OpenCode. Session data, configuration, and state are not removed.

{% code title="Terminal" %}
```bash
$ opencode uninstall
```
{% endcode %}

Preview what would be removed.

{% code title="Terminal" %}
```bash
$ opencode uninstall --dry-run
```
{% endcode %}

View all subcommands and flags.

{% code title="Terminal" %}
```bash
$ opencode uninstall --help
```
{% endcode %}
