# CLI intro

Run the CLI in a project to open the full-screen terminal interface:

{% code title="Terminal" %}
```bash
opencode
```
{% endcode %}

Pass a directory to work in a different project:

{% code title="Terminal" %}
```bash
opencode ~/code/my-project
```
{% endcode %}

Suggested terminals:

* [Ghostty](https://ghostty.org/)
* [WezTerm](https://wezterm.org/)
* [Alacritty](https://alacritty.org/)
* [Kitty](https://sw.kovidgoyal.net/kitty/)

Truecolor support gives themes their most accurate colors; terminals without it use an approximation of the available palette.

## Automation <a href="#automation" id="automation"></a>

Use `opencode run` to submit a prompt without opening the interactive interface. It is designed for scripts, CI jobs, and other workflows that need model output directly in the terminal.

{% code title="Terminal" %}
```bash
opencode run "Explain this repository"
```
{% endcode %}

## Mini <a href="#mini" id="mini"></a>

Use `opencode mini` to start OpenCode’s minimal interactive interface instead of the full-screen TUI.

{% code title="Terminal" %}
```bash
opencode mini
```
{% endcode %}

Run `opencode mini --help` to see its session, model, agent, prompt, and replay options.

## Background service <a href="#background-service" id="background-service"></a>

By default, OpenCode discovers or starts one shared background server for your user account. Every local OpenCode client connects to that server, which owns sessions, configuration, integrations, permissions, and tool execution.

Use `--standalone` to run with a private server, or `--server` to connect to a specific server URL:

{% code title="Terminal" %}
```bash
opencode --standalone
opencode --server http://localhost:4096
```
{% endcode %}

To make private servers the default for CLI commands instead of starting the shared service, disable it:

{% code title="Terminal" %}
```bash
opencode service set disabled true
opencode
```
{% endcode %}

This stops the running background service. `--server` still connects to an explicitly selected server; `opencode service start` can still start the shared service explicitly. To return to automatic service use, run `opencode service unset disabled`. Pairing requires the shared service and is unavailable while it is disabled.

See [Troubleshooting](../../troubleshooting.md) for shared service diagnostics and the [API reference](../server/api.md) for server endpoints.

## Paths <a href="#paths" id="paths"></a>

Print a specific local path for use with other tools:

{% code title="Terminal" %}
```bash
opencode debug paths db
sqlite3 "$(opencode debug paths db)"
```
{% endcode %}

The optional selector accepts `db`, `home`, `data`, `config`, `cache`, `state`, `tmp`, `bin`, `log`, or `repos` and prints only the path and a newline. The database path respects the release channel and `OPENCODE_DB`; relative database overrides resolve under the data directory, and `:memory:` is printed as-is. This command does not start a server or open the database.

Omit the selector to show all paths with labels:

{% code title="Terminal" %}
```bash
opencode debug paths
```
{% endcode %}

## Uninstall <a href="#uninstall" id="uninstall"></a>

Preview the files and installation that will be removed:

{% code title="Terminal" %}
```bash
opencode uninstall --dry-run
```
{% endcode %}

Run `opencode uninstall` to confirm removal. OpenCode stops registered background services and persistent terminals before removing the global cache directory, which is shared by OpenCode versions and channels. Session data, configuration, and state are never removed.

* `--force` (`-f`) skips confirmation; use it for noninteractive removal.
* Package-manager installations use the detected package manager. Curl installations print the final command to remove the executable manually.
