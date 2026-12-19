# GUI

A GUI plugin adds panels, slots, menus, commands, settings pages, graphics, and native integrations to OpenCode Desktop. It is the `./gui-experimental` part of a [plugin package](building-plugins/), alone or beside a [server part](server.md) and a [TUI part](building-tui-plugins.md).

**Note**

The GUI plugin API is experimental and may change between releases. The current target is contract `1.22`.

A plugin is a folder with a `plugin.toml` manifest and JavaScript or TypeScript source (`.js`, `.jsx`, `.ts`, or `.tsx`). On desktop, there is nothing to compile because the app strips types, lowers JSX, and loads the folder directly.

**Warning**

OpenCode Desktop no longer loads legacy Electron `.cjs` bundles built with `@opencode/plugin/gui`. The server ignores them and logs a warning. Rewrite the GUI part and point `./gui-experimental` at `./gui/plugin.toml`. There is no separate export or dual-host mode.

## Package <a href="#package" id="package"></a>

Point `./gui-experimental` at the folder’s `plugin.toml`, and publish the folder through `files`.

{% code title="package.json" %}
```json
{
  "name": "opencode-acme-plugin",
  "type": "module",
  "exports": {
    ".": "./src/index.ts",
    "./tui": "./src/tui.tsx",
    "./gui-experimental": "./gui/plugin.toml"
  },
  "files": ["src", "gui"],
  "dependencies": {
    "@opencode/plugin": "latest"
  }
}
```
{% endcode %}

Users install it like any other plugin, with no separate GUI step.

{% code title="opencode.jsonc" %}
```jsonc
{
  "plugins": ["opencode-acme-plugin"],
}
```
{% endcode %}

* The export must resolve to a file named `plugin.toml`. Anything else is ignored.
* A local plugin directory without `exports` loads the `plugin.toml` at its root.
* OpenCode Desktop picks up GUI plugins from global and active local project `opencode.json(c)` files on its own server, plus `~/.config/opencode/plugins`, `<data>/plugins`, and the shared `rune-opencode/plugins` folder. See [Configure plugins](../../configure/plugins.md#desktop).

## Lay out the folder <a href="#lay-out-the-folder" id="lay-out-the-folder"></a>

Keep the manifest, source files, optional shaders, translations, and SVG icons in one folder.

{% code title="Files" %}
```
gui/
├── plugin.toml
├── init.ts         Window half
├── app.js          App half (optional)
├── helpers.ts      A local module
├── crt.wgsl        A fragment shader (optional)
├── locales/en.json
└── icons/logo.svg
```
{% endcode %}

Describe the plugin in `plugin.toml`.

{% code title="gui/plugin.toml" %}
```toml
#:schema ../node_modules/@opencode/plugin/gui-experimental/plugin.schema.json
id = "acme"
name = "Acme"
version = "1.0.0"
contract = "1.22"
entry = "init.ts"
description = "Search Acme from a session"
capabilities = ["network"]

[[stores]]
name = "show-spend"
```
{% endcode %}

* `id` uses lowercase letters, digits, and hyphens. It prefixes commands as `<id>.<command>`.
* `contract` is the contract version the plugin targets, written as `MAJOR.MINOR`. A 1.x host runs earlier 1.x plugins.
* `entry` is the window half’s module. It defaults to `init.js`.
* `app` is the optional app half’s module, such as `app = "app.js"`.
* `capabilities` lists the privileged capabilities the plugin asks for. See [Capabilities](gui.md#capabilities).
* `os` limits the plugin to specific operating systems. Omit it to run everywhere.
* `channels` limits the plugin to specific release channels. Omit it to run on all channels.
* `[[stores]]` names the persistent stores the plugin keeps. See [Keep state](gui.md#keep-state).
* `#:schema` enables completion and validation in TOML editors.

The app reads only `plugin.toml`, `*.js`, `*.jsx`, `*.ts`, `*.tsx`, `*.json`, `*.html`, `*.css`, `*.wgsl`, and `icons/**/*.svg` up to three folders deep. It never loads native binaries from a plugin folder. Refer to custom icons as `<id>:<name>`, or just `<name>` inside your own plugin.

{% code title="TypeScript" %}
```ts
ui.icon("acme:logo", { size: 16 })
```
{% endcode %}

## Define a half <a href="#define-a-half" id="define-a-half"></a>

A plugin has a window half, an app half, or both.

| Half   | Defined with                     | Runs             | Use it for                                              |
| ------ | -------------------------------- | ---------------- | ------------------------------------------------------- |
| Window | `plugin.defineWindow` in `entry` | Once per window  | Panels, slots, menus, pills, dialogs, commands, shaders |
| App    | `plugin.defineApp` in `app`      | Once per process | Processes, server sources, menu bar items, shared state |

Write the window half in `init.ts` with ESM imports, or in `init.js` with CommonJS.

{% code title="gui/init.ts" %}
```ts
import plugin from "@opencode/plugin"
import ui from "@opencode/ui"

export default plugin.defineWindow((ctx) => {
  const Layout = ctx.GetService("Layout")

  ctx.AddCommand({
    id: "open",
    title: "Acme: Toggle panel",
    bind: "mod+shift+a",
    slash: { name: "acme" },
    run: () => Layout.TogglePanel("main"),
  })

  ctx.AddPanel({
    id: "main",
    title: "Acme",
    render: (_view, props) => ui.text(`Session ${props.sessionId}`, { color: "text-weak" }),
  })
})
```
{% endcode %}

* Plain `.js` files use CommonJS (`require` and `module.exports`). On desktop, `.ts` and `.tsx` files also support ESM `import` and `export default` as well as JSX.
* The `wasm32` web build ships only the bytecode runtime and runs precompiled `.psbc` built-in bundles. It does not compile TypeScript or load third-party folders.
* `ctx.GetService("Name")` returns a typed host service such as `Layout`, `Server`, `Workspace`, or `Terminal`.
* `ctx.options` holds the read-only `options` object from the plugin’s `opencode.json(c)` entry, or `{}`.
* Every `ctx.Add*` call returns a handle whose contribution is removed automatically when the half stops or reloads.

### Contributions <a href="#contributions" id="contributions"></a>

Call any of the 20 `ctx.Add*` methods during setup. Pass `alwaysInTitlebar: true` on a title bar item to keep it in the top bar when the user switches to side tabs.

{% code title="TypeScript" %}
```ts
ctx.AddTitlebarItem({
  id: "open-btn",
  alwaysInTitlebar: true,
  show: () => ({ icon: "acme:logo", label: "Acme" }),
  run: () => Layout.OpenPanel("main"),
})
```
{% endcode %}

| Method               | Half        | Adds                                                  |
| -------------------- | ----------- | ----------------------------------------------------- |
| `AddCommand`         | Window      | A command, with an optional keybind and slash command |
| `AddPanel`           | Window      | A tab in a session’s side region                      |
| `AddSetting`         | Window      | A single setting control                              |
| `AddSettingsPage`    | Window      | A page in Settings                                    |
| `AddMenuItem`        | Window      | An item in an in-app menu                             |
| `AddMenubarItem`     | App         | An item in the native menu bar                        |
| `AddTitlebarItem`    | Window      | A title bar button                                    |
| `AddComposerPill`    | Window      | A pill in the composer                                |
| `AddSlot`            | Window      | Content inside a named shell slot                     |
| `AddDialog`          | Window      | A modal dialog                                        |
| `AddPopover`         | Window      | A popover                                             |
| `AddWindow`          | Window      | An auxiliary window                                   |
| `AddCodeBlock`       | Window      | A renderer for fenced code blocks                     |
| `AddCodeBlockAction` | Window      | An action button on fenced code blocks                |
| `AddFileViewer`      | Window      | A viewer for matching files                           |
| `AddLinkHandler`     | Window      | A handler for matching links                          |
| `AddTheme`           | Window      | A color theme                                         |
| `AddServerSource`    | Window, app | A source of OpenCode servers                          |
| `AddMcpTool`         | Window, app | An MCP tool                                           |
| `AddMentionProvider` | Window      | A synchronous `@` mention provider                    |

`AddMentionProvider` runs synchronously across all registered providers with a combined cap of 32 items, a 500 ms inter-callback budget, and a 500 ms context-keyed TTL cache.

### Slots and menus <a href="#slots-and-menus" id="slots-and-menus"></a>

Slots mount your UI directly into the app shell, and menus append items to existing menus.

{% code title="TypeScript" %}
```ts
ctx.AddSlot({
  id: "strip",
  at: "window.top",
  render: () =>
    ui.frame({ direction: "row", h: 26, px: 12, align: "center", fill: "surface-1" }, [
      ui.badge({ text: "Acme ready", variant: "accent" }),
    ]),
})

ctx.AddMenuItem({
  id: "insert-note",
  menu: "composer.add",
  title: "Insert Acme note",
  run: () => Layout.OpenPanel("main"),
})
```
{% endcode %}

There are 19 `SlotName` targets and 6 `MenuName` targets.

| Group              | Names                                                                                                                                                           |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Window chrome      | `window.top`, `window.bottom`, `window.right`, `window.overlay`, `titlebar.end`                                                                                 |
| Sidebar and home   | `sidebar.header`, `sidebar.section`, `sidebar.footer`, `home.main`, `new-session.composer.after`                                                                |
| Session and panels | `session.header`, `session.location.menu`, `session.panel.end`, `session.panel.new`, `session.panel.new.list`, `session.message.footer`, `session.message.menu` |
| Composer           | `composer.before`, `composer.toolbar`                                                                                                                           |
| Menus (`MenuName`) | `session.panel`, `session.row`, `session.message`, `composer.add`, `server.add`, `server.row`                                                                   |

## Build UI <a href="#build-ui" id="build-ui"></a>

Build UI from `ui.*` nodes and return a fresh tree without mutating earlier ones. Read reactive host services before calling `view.Memo`, and include those values in the memo version string so cached frames invalidate when they change.

{% code title="TypeScript" %}
```ts
const Commands = ctx.GetService("Commands")
const Server = ctx.GetService("Server")

render: (view, props) => {
  const live = Server.IsLive()
  return view.Memo("panel", `${props.sessionId}:${live}:${changed.Version()}`, () =>
    ui.col({ w: "full", pad: 16, gap: 12, fill: "bg-base" }, [
      ui.text("Context tokens", { size: 12, color: "text-weak" }),
      ui.button({
        text: "Compact",
        size: "small",
        disabled: !live,
        onPress: view.Handler(() => Commands.Run("session.compact")),
      }),
    ]),
  )
}
```
{% endcode %}

* Calling `Commands.Run("session.compact")` from a user or package plugin requires `capabilities = ["server-write"]`.
* Wrap each render in `view.Memo` with a key that changes only when the output should. An unchanged frame then skips JavaScript altogether.
* Use semantic color tokens such as `surface-1` or `status-danger` so your UI follows the theme. Keep `ui.hex("#RRGGBB")` for literal colors.
* Use `ui.virtualList` for long lists so only visible rows are built.

### Layout and borders <a href="#layout-and-borders" id="layout-and-borders"></a>

Borders on `ui.box`, `ui.row`, and `ui.col` paint inset over the fill and take no layout space. Switch to `ui.frame` when a border or `borderSides` should occupy space, or when you need `stickyTop` (which falls back to an opaque `bg-base` fill) or native `onFileDrop`.

{% code title="TypeScript" %}
```ts
ui.frame(
  { direction: "row", w: "full", px: 12, py: 8, fill: "surface-1", border: "border-weak", borderWidth: 1, stickyTop: 0 },
  [ui.text("Pinned header", { weight: "semibold" })],
)
```
{% endcode %}

### Widgets <a href="#widgets" id="widgets"></a>

Standard controls follow the active desktop theme.

{% code title="TypeScript" %}
```ts
ui.col({ gap: 10 }, [
  ui.tabs({
    value: tab,
    variant: "underline",
    items: [
      { id: "overview", label: "Overview" },
      { id: "files", label: "Files" },
    ],
    onChange: view.Handler((ev) => {
      tab = ev.value ?? "overview"
      changed.Fire()
    }),
  }),
  ui.progressBar({ value: 78, max: 100, tone: "success", height: 6 }),
  ui.slider({
    key: "strength",
    label: "Strength",
    value: strength,
    min: 0,
    max: 1,
    step: 0.05,
    showValue: true,
    onChange: view.Handler((ev) => {
      strength = ev.numberValue ?? strength
      changed.Fire()
    }),
  }),
])
```
{% endcode %}

| Node                                          | Notes                                                                                        |
| --------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `ui.tabs`, `ui.collapsible`, `ui.progressBar` | Tabs, disclosure sections, and determinate or indeterminate progress bars                    |
| `ui.slider`                                   | Emits `{ numberValue, committed }` from `onChange` so `UiEvent.value` stays a `string`       |
| `ui.table`                                    | Controlled data table with sticky header and row selection; sorting is owned by your code    |
| `ui.tree`                                     | Expandable tree view with selection and toggle callbacks                                     |
| `ui.chart`                                    | `line`, `bar` (plots `series[0]`), and `sparkline`; `onHover` fires on `line` and `bar` only |
| `ui.segmented`, `ui.badge`                    | `showLabels` on segmented controls; variants and icons on badges                             |
| `ui.icon`                                     | `spin` and `essential` (rotates at 30 fps)                                                   |
| `ui.surface`                                  | `captureKeys` forwards keys to the plugin except OS quit shortcuts                           |
| `ui.field`                                    | Multiline auto-grow and `onPaste` (not wired on the native-window `filter` variant)          |
| `ui.markdown`                                 | Mermaid diagrams, `onLink`, and `selectable`                                                 |

### Native views <a href="#native-views" id="native-views"></a>

Heavy built-in surfaces use dedicated nodes backed by handles from host services such as `Terminal.Create` or `Workspace.OpenDocument`.

{% code title="TypeScript" %}
```ts
const Terminal = ctx.GetService("Terminal")
const pty = Terminal.Create({ cwd: directory })

ui.terminalSurface({ terminal: pty, w: "full", h: 240 })
```
{% endcode %}

Available native nodes are `ui.terminalSurface`, `ui.browserSurface`, `ui.codeView`, `ui.diffView`, `ui.fileTree`, `ui.genUi`, and `ui.embed` (desktop only).

### 2D vector graphics <a href="#id-2d-vector-graphics" id="id-2d-vector-graphics"></a>

`ui.canvas` draws lines, polylines, polygons, rounded rectangles, circles, arcs, and SVG paths directly on the GPU. It supports gradients, dashes, pointer and scroll callbacks, and overlay children.

{% code title="TypeScript" %}
```ts
ui.canvas(
  {
    w: 120,
    h: 120,
    viewBox: [100, 100],
    shapes: [
      { kind: "circle", center: [50, 50], radius: 40, stroke: "border-weak", strokeWidth: 8 },
      { kind: "arc", center: [50, 50], radius: 40, startAngle: -1.57, endAngle: 2.1, stroke: "status-success", strokeWidth: 8, cap: "round" },
    ],
  },
  [ui.text("78%", { size: 16, weight: "semibold" })],
)
```
{% endcode %}

Each canvas is capped at 2,048 shapes, a 16,384-unit estimated complexity budget checked before emitting each shape, and 32 KiB per SVG `d` string.

### Overlays <a href="#overlays" id="overlays"></a>

`Popover.Open` can anchor at `{ x, y, offset }` without an `anchorKey`. `Menu.OpenAsync` accepts `icon`, `shortcut` (or `keys`), `keybind`, `detail`, `checked`, `danger`, and nested submenus.

{% code title="TypeScript" %}
```ts
const Popover = ctx.GetService("Popover")
const Menu = ctx.GetService("Menu")

Popover.Open({ id: "quick-info", x: 180, y: 96, offset: 6 })
const picked = await Menu.OpenAsync({
  x: 180,
  y: 96,
  items: [{ id: "refresh", title: "Refresh", icon: "refresh", shortcut: "R" }],
})
```
{% endcode %}

## WGSL shaders and ColorMatrix filters <a href="#wgsl-shaders-and-colormatrix-filters" id="wgsl-shaders-and-colormatrix-filters"></a>

`ui.shader({ filter })` and `Shaders.SetWindowFilter` run composable zero-layer sRGB `ColorMatrix` adjustments on both desktop and `wasm32`. Subtree filters and the `content`, `sidebar`, and `timeline` targets need no capability. Targeting the whole `window` requires `shaders` so a plugin cannot black out the window chrome and Settings.

For custom WGSL fragment shaders on desktop, declare `capabilities = ["shaders"]` and put a `.wgsl` file in your plugin folder.

{% code title="gui/crt.wgsl" %}
```wgsl
@fragment
fn fs_main(in: RuneShaderIn) -> @location(0) vec4<f32> {
  let strength = rune_param(0u);
  let scan = 1.0 - 0.12 * strength * (0.5 + 0.5 * sin(in.pos.y * 3.14159));
  let rgb = rune_sample_srgb(in.uv).rgb * scan;
  return rune_from_srgb(vec4<f32>(rgb, 1.0));
}
```
{% endcode %}

Load the shader, allocate a live uniform block when you want smooth updates without rebuilding the UI tree, and attach it to a target or pass it to `ui.shader`.

{% code title="gui/init.ts" %}
```ts
const Shaders = ctx.GetService("Shaders")
const crt = Shaders.Load("crt.wgsl")
const uniforms = Shaders.Uniforms([0.8])
const handle = crt ? Shaders.SetWindowShader("window", { shader: crt, uniformId: uniforms }) : null
if (uniforms) Shaders.SetUniforms(uniforms, [0.5])
```
{% endcode %}

* The injected `u_rune` uniform exposes `size`, `pixel_size`, `layer_offset`, `layer_size`, `scale`, `time`, `param_count`, `srgb_blend`, `params`, and `tex`.
* Prelude helpers include `rune_sample`, `rune_sample_srgb`, `rune_to_srgb`, `rune_from_srgb`, `rune_param(0..63)`, `rune_tex0` through `rune_tex3`, `rune_tex0_srgb` through `rune_tex3_srgb`, and `rune_tex_size`.
* Limits per plugin are 64 KiB of WGSL source, 16 live shaders, 64 live uniform blocks of 64 floats each, 16 active window shaders, 16 active window filters, and 4 indexed auxiliary textures. `ColorFilterSpec.matrix` must contain exactly 20 finite numbers.
* `clock` defaults to `false` so static shaders let the window go idle. The highest `order` wins per target, and pointer hit-testing stays in unwarped layout coordinates.
* On `wasm32`, `ui.shader` renders children unshaded while still applying `filter`. Active window shaders and filters are removed on `Withdraw()`, `Release()`, reload, disable, or window close.

## React to events and do async work <a href="#react-to-events-and-do-async-work" id="react-to-events-and-do-async-work"></a>

The host cannot see writes to your local variables. After changing data that a render reads, call `.Fire()` on a signal from `ctx.CreateSignal()` and put its `.Version()` in the `view.Memo` key.

{% code title="TypeScript" %}
```ts
const Server = ctx.GetService("Server")
const changed = ctx.CreateSignal()

Server.OnEvent("session.updated", { allServers: true }).Connect((event) => {
  if (event.server) changed.Fire()
})

function refresh(sessionId: string) {
  task.spawn(async () => {
    const res = await Server.RequestAsync("GET", `/api/session/${sessionId}`)
    if (res.ok) changed.Fire()
  })
}
```
{% endcode %}

* Every event source is a signal with `.Connect`, `.Once`, and `.Wait`. Connections end when the half stops.
* Methods ending in `Async` return a `Promise`. Call them with `await` inside an `async` handler, a signal callback, or `task.spawn`.
* Render callbacks (`render`, `label`, `show`, `match`) must stay synchronous and read cached values.

### Call your server part <a href="#call-your-server-part" id="call-your-server-part"></a>

`Server.RpcAsync(rpcId, method, input)` calls a method on your server part’s [RPC](plugin-rpc.md). It needs the `server-rpc` capability, or `server-write` which includes it.

{% code title="TypeScript" %}
```ts
const res = await Server.RpcAsync("acme", "search", { query: "todo" })
if (res.ok) console.log(res.json)
```
{% endcode %}

## Share contracts and registries <a href="#share-contracts-and-registries" id="share-contracts-and-registries"></a>

Use `Contracts.Provide` and `Contracts.Use` to share a typed API between halves or plugins. For open N-to-1 lists, use `Contracts.Register`, `Contracts.List`, and `Contracts.RegistryChanged`. Desktop plugins with `embeds` can also call the synchronous `browser` contract.

{% code title="TypeScript" %}
```ts
const Contracts = ctx.GetService("Contracts")

Contracts.Register("acme.checks", { id: "lint", label: "Lint passed" })
const checks = Contracts.List("acme.checks")

const browser = Contracts.Use("browser").Get()
if (browser?.canOpen(sessionId)) browser.open(sessionId, "https://opencode.ai")
```
{% endcode %}

Window-half registry entries are scoped to the calling window. App-half entries are visible across all windows.

## Keep state <a href="#keep-state" id="keep-state"></a>

Pick the storage option that fits how long the value should live.

| State                             | Use                                                                                                                            |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Saved with the app across windows | `Store.Value` and `Store.SessionValue` (declare names under `[[stores]]`)                                                      |
| Reactive in-memory window state   | `Store.Memory` (no disk write or `[[stores]]` entry)                                                                           |
| Editable text                     | `ctx.CreateEditor` with `ui.field` (UTF-8 `Selection`/`SetSelection`, UTF-16 `SelectionUtf16`/`SetSelectionUtf16`)             |
| Plain objects across a hot reload | Local variables passed to `ctx.BindHotState`                                                                                   |
| Confined plugin files             | `App.ReadDataFileAsync`, `App.ReadDataBytesAsync`, `App.WriteDataFileAsync`, `App.ListDataDirAsync`, `App.DeleteDataFileAsync` |

{% code title="TypeScript" %}
```ts
const App = ctx.GetService("App")

await App.WriteDataFileAsync("cache.json", JSON.stringify({ updated: Date.now() }))
const raw = await App.ReadDataFileAsync("cache.json")
```
{% endcode %}

Confined `App` data writes require no extra capability. They are serialized per plugin under a shared 64 MiB quota across `PluginDataDir` and `TempDir`.

## Host services and commands <a href="#host-services-and-commands" id="host-services-and-commands"></a>

Other host services cover remote workspace reads, binary processes, image updates, audio, windows, themes, routes, session ownership, the composer, and running app commands.

{% code title="TypeScript" %}
```ts
const Theme = ctx.GetService("Theme")
const Sessions = ctx.GetService("Sessions")
const Commands = ctx.GetService("Commands")

Theme.SetScheme("dark")
Sessions.SetOwner(sessionId, { badge: "Acme", hideFromList: false })
Commands.Run("settings")
```
{% endcode %}

| Service             | What to know                                                                                                                       |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `Workspace`         | On remote servers and `wasm32`, reads fall back to `/api/fs/*`, where `size` and `modified` are `0`                                |
| `Process`           | Pass `{ encoding: "bytes" }` for binary streams, with `WriteBytes` and `OutputBytes` on the handle                                 |
| `Images`            | `UpdateEncodedAsync` decodes PNG, JPEG, or WebP off the UI thread; `UpdateRgbaRect` patches a rect and resubmits the full frame    |
| `Audio`             | `SetVolume` adjusts gain on the plugin’s active clip                                                                               |
| `System`, `Windows` | `System.ClipboardTextAsync` (`clipboard-read`); `Windows.Displays` and `Windows.ParentBounds`                                      |
| `Theme`, `App`      | `Theme.Scheme`, `Theme.SetScheme`, `App.Route`, and `App.RouteChanged`                                                             |
| `Sessions`          | `SetOwner` renders `hideFromList` and `badge` (`icon` is stored for future support)                                                |
| `Composer`          | `IsEmpty`, `Directory`, `Agent`, `SetAgent`, `Selection`, `SetSelection`, `RevealCaret`, and `Submitted` (including `queue-first`) |

For `Commands.Run`, unprivileged plugins can pass `input` only to their own commands. Host calls reject `input`. The four mutating host commands (`session.undo`, `session.redo`, `session.compact`, and `prompt.stop`) require `server-write`. Thirty-nine navigation, picker, and drawer commands run without extra capabilities.

## Modal dialog pattern <a href="#modal-dialog-pattern" id="modal-dialog-pattern"></a>

When a dialog fetches async data, store its state in one object with an incrementing `attempt` counter so late responses do not overwrite newer ones.

{% code title="TypeScript" %}
```ts
const Server = ctx.GetService("Server")
const I18n = ctx.GetService("I18n")
const changed = ctx.CreateSignal()
let state = { tag: "idle", attempt: 0, items: [] as string[], error: "" }

I18n.Changed.Connect(() => changed.Fire())

function load(query: string) {
  const attempt = state.attempt + 1
  if (!Server.IsLive()) {
    state = { tag: "error", attempt, items: [], error: "Server offline" }
    changed.Fire()
    return
  }
  state = { tag: "loading", attempt, items: state.items, error: "" }
  changed.Fire()
  task.spawn(async () => {
    const res = await Server.RequestAsync("GET", `/api/find?q=${encodeURIComponent(query)}`)
    if (state.attempt !== attempt) return
    state = res.ok
      ? { tag: "ready", attempt, items: res.json ?? [], error: "" }
      : { tag: "error", attempt, items: [], error: res.error ?? "Request failed" }
    changed.Fire()
  })
}
```
{% endcode %}

Register the dialog with `ctx.AddDialog`, open it with `Dialog.Open`, and set `focusReturn` on the root `ui.frame` so closing moves focus back to the trigger.

## Translate <a href="#translate" id="translate"></a>

Put one flat JSON catalog per language in `locales/<lang>.json`, with `{{name}}` placeholders and plural forms named `key.one` and `key.other`.

{% code title="gui/locales/en.json" %}
```json
{ "title": "Acme", "calls.one": "{{count}} tool call", "calls.other": "{{count}} tool calls" }
```
{% endcode %}

{% code title="TypeScript" %}
```ts
const I18n = ctx.GetService("I18n")

ui.text(I18n.T("title"))
ui.text(I18n.T("calls", { count: calls.length }))
```
{% endcode %}

`I18n.T` reads the catalog for the app’s language and falls back to `locales/en.json`.

## Capabilities <a href="#capabilities" id="capabilities"></a>

A plugin gets only the privileged capabilities its `plugin.toml` declares. Any call that needs an undeclared capability fails.

| Capability        | Allows                                                                                                                                                 |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `process`         | Spawning local processes                                                                                                                               |
| `network`         | Outbound HTTP and WebSocket connections                                                                                                                |
| `workspace-write` | Writing, renaming, and deleting workspace files                                                                                                        |
| `terminal`        | Creating and controlling workspace terminals (high-impact)                                                                                             |
| `server-write`    | Mutating server requests and `session.undo`, `session.redo`, `session.compact`, or `prompt.stop` in `Commands.Run`; implies `server-rpc` (high-impact) |
| `server-rpc`      | Calling server plugin RPC methods through `Server.RpcAsync`                                                                                            |
| `servers`         | Registering server sources and switching servers                                                                                                       |
| `secrets`         | Reading and writing credentials in the OS keychain                                                                                                     |
| `embeds`          | Embedded web views and browser tabs                                                                                                                    |
| `windows`         | Auxiliary plugin windows                                                                                                                               |
| `microphone`      | Capturing audio from the microphone                                                                                                                    |
| `clipboard-read`  | Reading text and images from the clipboard                                                                                                             |
| `power`           | Keeping the display or system awake                                                                                                                    |
| `shaders`         | Custom desktop WGSL fragment shaders and whole-window `Shaders.SetWindowFilter("window", ...)` (high-impact)                                           |

Before a plugin first runs, the app asks the user to enable it and lists where it came from and the capabilities it asks for. Approval is tied to the SHA-256 hash of its files, so a changed file asks again. In contract `1.22`, idle dormancy applies only to bundled plugins; installed plugins stay running while enabled.

## Editor types and bundling <a href="#editor-types-and-bundling" id="editor-types-and-bundling"></a>

`@opencode/plugin` ships type declarations for both `.js` and `.ts` plugins. Add a `tsconfig.json` inside the GUI folder.

{% code title="gui/tsconfig.json" %}
```json
{
  "extends": "@opencode/plugin/gui-experimental/tsconfig.json"
}
```
{% endcode %}

That base config turns on `ES2021`, `checkJs`, and `strict`. If you pre-bundle an npm package into a single CommonJS file, bundle it with `esbuild`.

{% code title="Terminal" %}
```sh
esbuild src/gui.ts --bundle --format=cjs --target=es2021 \
  --external:@opencode/* --external:@rune/* --outfile=gui/init.js
```
{% endcode %}

* Keep every file under 2 MiB and target `ES2021` (avoid `#private` fields and `static {}` blocks).
* Do not pass circular objects across host boundaries, and avoid `Symbol()` keys and `Proxy`.
* Emit native `class` syntax instead of ES5-downleveled `new fn()` helper classes.

## Porting from Electron <a href="#porting-from-electron" id="porting-from-electron"></a>

Legacy `@opencode/plugin/gui` exports map to the desktop API as shown below.

| Legacy Electron                     | OpenCode Desktop                                                                |
| ----------------------------------- | ------------------------------------------------------------------------------- |
| `./gui-experimental` (`.cjs`)       | Point `./gui-experimental` at `./gui/plugin.toml`                               |
| `Plugin.define`                     | `plugin.defineWindow` in `entry` and `plugin.defineApp` in `app`                |
| `Registry.define`                   | `Contracts.Register`, `Contracts.List`, `Contracts.RegistryChanged`             |
| `Slot`, `Panel`, `Command`          | `ctx.AddSlot`, `ctx.AddPanel`, `ctx.AddCommand`                                 |
| `MenuItem`, `MenubarItem`           | `ctx.AddMenuItem`, `ctx.AddMenubarItem`                                         |
| `TitlebarItem`, `ComposerPill`      | `ctx.AddTitlebarItem`, `ctx.AddComposerPill`                                    |
| `CodeBlock`, `SettingsPage`         | `ctx.AddCodeBlock`, `ctx.AddSettingsPage`                                       |
| `LinkHandler`, `Server`, `Theme`    | `ctx.AddLinkHandler`, `ctx.AddServerSource`, `ctx.AddTheme`                     |
| `FileViewer`                        | `ctx.AddFileViewer`                                                             |
| `Style` (CSS injection)             | Semantic tokens, `ui.frame`, `ui.canvas`, `ColorMatrix` filters, WGSL `Shaders` |
| `Ipc.define`                        | `app` half with `Contracts.Provide` and `Contracts.Use`                         |
| `ctx.embeds`, `ctx.use(Browser)`    | `Embeds`, `Contracts.Use("browser")`                                            |
| `ctx.dialogs`, `toast`, `attention` | `Dialog`, `Toast`, `Notifications`, `App.SetBadge`                              |
| `ctx.storage`                       | `Store.Value`, `Store.SessionValue`, `Store.Memory`, `App.*DataFileAsync`       |
| `ctx.desktop`, `screen.*`           | `App`, `System`, `Windows.Displays`, `Windows.ParentBounds`, `Theme.Scheme`     |

## Run and reload <a href="#run-and-reload" id="run-and-reload"></a>

* Saving a file reloads the plugin in place when the app runs with `--plugin-hot`.
* `opencode-desktop --plugin-dir <folder>` runs a plugin folder, or a folder of them, for one launch without asking.
* [**Settings > Extensions > Plugins**](../../configure/plugins.md#desktop) lists the plugin with a switch that turns its GUI off and a **Reload** button.
* `opencode-desktop --plugin-index` prints every plugin, where it runs from, its state, and what it contributed.

## Reference <a href="#reference" id="reference"></a>

The full API lives in the [plugin API reference](https://github.com/anomalyco/opencode/blob/dev/packages/desktop/crates/opencode-plugin-spec/docs/api.md), covering every context method, contribution, service, UI node, semantic token, and `plugin.toml` key.
