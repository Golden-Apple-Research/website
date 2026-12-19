# Building plugins

Plugins modify OpenCode’s behavior and add new features. A plugin is one package with a server part, a TUI part, a GUI part, or any combination.

{% code title=".opencode/plugins/example/index.ts" %}
```ts
import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "example",
  async setup(ctx) {
    await ctx.storage.set("loaded", true)
  },
})
```
{% endcode %}

Migrating an existing OpenCode 1 plugin? Follow the [V1 plugin migration guide](../migrate-plugins-from-v1.md).

## Parts <a href="#parts" id="parts"></a>

Each part is an export of the package. Every part’s SDK comes from the one `@opencode/plugin` dependency.

{% code title="package.json" %}
```json
{
  "name": "opencode-acme-plugin",
  "version": "1.0.0",
  "type": "module",
  "exports": {
    ".": "./src/index.ts",
    "./tui": "./src/tui.tsx",
    "./gui-experimental": "./gui/plugin.toml",
    "./rpc": "./src/rpc.ts"
  },
  "files": ["src", "gui"],
  "dependencies": {
    "@opencode/plugin": "latest"
  }
}
```
{% endcode %}

* **Server** (`.` or `./server`) runs in the OpenCode server with `@opencode/plugin`. It adds tools, hooks, integrations, commands, and agents. See [Server](../server.md), or [Effect plugins](../../effect/effect-plugins/) for the Effect API.
* **TUI** (`./tui`) runs in the terminal UI with `@opencode/plugin/tui`. See [TUI](../building-tui-plugins.md).
* **GUI** (`./gui-experimental`) is a `plugin.toml` manifest and `.js`, `.jsx`, `.ts`, or `.tsx` source that OpenCode Desktop loads. See [GUI](../gui.md).
* **RPC** (`./rpc`) is a typed contract that the server part implements and the other parts and clients call. See [RPC](../plugin-rpc.md).

The plugin’s `id` comes from its server part’s `Plugin.define`. A package with a GUI part and no server part takes its package name (or a local directory’s name) as its `id`. A TUI part declares its own `id`, and a GUI part declares one in its `plugin.toml`.

## Load <a href="#load" id="load"></a>

Plugins under `.opencode/plugins/` load automatically, like the local example above. To load published packages or plugin directories from other locations, add them to `plugins` in `opencode.json(c)`:

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "opencode-acme-plugin",
    "opencode-acme-plugin@1.2.0",
    "@acme/opencode-plugin",
    "./plugins/local",
    "../shared/plugin",
    "/absolute/path/plugin",
    "file:///home/me/plugins/local",
    {
      "package": "@acme/opencode-plugin",
      "options": {
        "agent": "reviewer",
        "strict": true,
      },
    },
  ],
}
```
{% endcode %}

* One entry loads every part. The TUI loads the TUI parts of the plugins its server loads, and OpenCode Desktop loads the GUI parts of plugins in your global or active local project `opencode.json(c)`, asking for confirmation first.
* A package with only a TUI part goes in [`cli.json`](../../cli-plugins.md) instead.
* A local plugin directory with a `package.json` `name` and `exports` loads its parts through them, like the published package. Without them, it uses file names at its root: `server` (else `index`), `tui`, and `rpc` with a `.ts`, `.tsx`, or `.js` extension, and `plugin.toml` for the GUI part.
* See [Configure plugins](../../../configure/plugins.md) for more loading and configuration options.

## Publish <a href="#publish" id="publish"></a>

A published plugin is an npm package with the `package.json` above. Its parts use the same default exports as a local plugin.

{% code title="Terminal" %}
```bash
npm publish
```
{% endcode %}

* Export `./rpc` when other plugins and clients should import your [RPC contract](../plugin-rpc.md) without loading your implementation.
* Include the GUI folder through `files`. See [Package](../gui.md#package).
* Use versions compatible with the OpenCode release you target, and test the installed package, not only a workspace-linked copy. Publish a compatible plugin update when you adopt a newer API contract.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Server</strong></td><td>Add tools, hooks, integrations, commands, and agents in the OpenCode server.</td><td><a href="../server.md">server.md</a></td></tr><tr><td><strong>TUI</strong></td><td>Add commands, routes, slots, and Markdown renderers to the terminal UI.</td><td><a href="../building-tui-plugins.md">building-tui-plugins.md</a></td></tr><tr><td><strong>GUI</strong></td><td>Add panels, commands, settings pages, and native integrations to OpenCode Desktop.</td><td><a href="../gui.md">gui.md</a></td></tr><tr><td><strong>RPC</strong></td><td>Expose typed methods and events from the server part to the other parts and to clients.</td><td><a href="../plugin-rpc.md">plugin-rpc.md</a></td></tr></tbody></table>
