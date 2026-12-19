# CLI plugins

Plugins configured in `opencode.json(c)` that expose a TUI component are loaded automatically by the CLI. To learn how to build plugins, see [Building plugins](plugins/building-plugins/). You do not need to add the same package to `cli.json`. The CLI gets the active plugin list from the connected OpenCode server, so this also works when the server is remote.

Use `cli.json` for CLI-only plugins. These plugins run locally in the terminal and remain active when the CLI connects to a remote server:

{% code title="cli.json" %}
```json
{
  "plugins": [
    "opencode.example",
    "opencode.example@1.0.0",
    "@example/opencode-tui",
    "@example/opencode-tui@1.0.0",
    "./plugins/status",
    "../plugins/status",
    "/home/user/plugins/status",
    "file:///home/user/plugins/status"
  ]
}
```
{% endcode %}

Entries are processed in order. Prefix an ID or wildcard with `-` to disable matching plugins:

{% code title="cli.json" %}
```json
{
  "plugins": ["*", "-opencode.notifications", "-team.*"]
}
```
{% endcode %}

Pass plugin options with the object form:

{% code title="cli.json" %}
```json
{
  "plugins": [
    {
      "package": "@example/opencode-tui",
      "options": {
        "compact": true
      }
    }
  ]
}
```
{% endcode %}

OpenCode also discovers plugins under the global config directory and project `.opencode` directories. Each plugin uses the same layout as a published package, with server and TUI entrypoints kept together.

{% code title="Plugin discovery paths" %}
```
<global-config>/plugins/status/index.ts
<global-config>/plugins/status/tui.ts
<project>/.opencode/plugins/status/index.ts
<project>/.opencode/plugins/status/tui.ts
```
{% endcode %}

Discovered plugins can import `@opencode/plugin/tui` directly; OpenCode resolves the package at runtime. See [Building TUI plugins](plugins/building-tui-plugins.md) for examples.
