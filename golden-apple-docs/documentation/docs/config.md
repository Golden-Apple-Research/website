# Config

Create `opencode.jsonc` in your project to configure OpenCode. Add the schema for editor validation, then set only the options you need.

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "anthropic/claude-sonnet-5-5",
}
```
{% endcode %}

You can also ask OpenCode to update this file for you.

## Format <a href="#format" id="format"></a>

OpenCode supports JSON and JSONC. Use JSONC when you want comments or trailing commas.

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  // Use this model by default.
  "model": "anthropic/claude-sonnet-5-5",
}
```
{% endcode %}

## Locations <a href="#locations" id="locations"></a>

Put managed, machine-wide settings in the system configuration directory:

| Platform | Directory                               |
| -------- | --------------------------------------- |
| macOS    | `/Library/Application Support/opencode` |
| Linux    | `/etc/opencode`                         |
| Windows  | `%ProgramData%\opencode`                |

The system directory works like the global directory. Besides `opencode.json(c)`, it loads `agents/`, `commands/`, `skills/`, and `plugins/` for every user on the machine:

{% code title="Files" %}
```
/etc/opencode/
├── opencode.json
├── agents/review.md
├── commands/release.md
└── skills/deploy/SKILL.md
```
{% endcode %}

On macOS, OpenCode also reads managed preferences that MDM tools deploy for the `ai.opencode.managed` domain. A user-specific profile replaces the machine-wide one:

```
/Library/Managed Preferences/<user>/ai.opencode.managed.plist
/Library/Managed Preferences/ai.opencode.managed.plist
```

On Windows, OpenCode also reads the `Config` string value of the `HKLM\SOFTWARE\Policies\opencode` registry key, which Intune and Group Policy can set and only administrators can change. It holds the same JSON as `opencode.json`:

```cmd
reg add HKLM\SOFTWARE\Policies\opencode /v Config /t REG_SZ /d "{\"share\":\"disabled\"}" /f
```

Managed settings have the highest precedence, so users and projects cannot override the values they set, and managed preferences and the registry key override the system directory. Settings alone cannot stop users from adding providers, MCP servers, agents, or plugins; use [policies](configure/policies.md#precedence) in managed configuration to enforce restrictions.

Put user settings for every project in the global configuration:

```
~/.config/opencode/opencode.json(c)
```

Put project settings in either of these files:

```
/home/user/projects/my-app/opencode.json(c)
/home/user/projects/my-app/.opencode/opencode.json(c)
```

OpenCode searches from the current directory to the filesystem root. It first merges direct `opencode.json(c)` files from the farthest directory to the closest, then merges files inside `.opencode` directories in the same order. This means every discovered `.opencode` config overrides every direct config. Use one form throughout a directory tree unless you need that behavior.

For example, start OpenCode from `/home/user/projects/acme/packages/web`:

{% code title="Files" %}
```
/etc/opencode/opencode.json
~/.config/opencode/opencode.json

/home/user/projects/acme/
├── opencode.json
└── packages/
    └── web/
        ├── opencode.json
        └── src/
```
{% endcode %}

OpenCode applies these files from lowest to highest precedence:

1. `~/.config/opencode/opencode.json`
2. `/home/user/projects/acme/opencode.json`
3. `/home/user/projects/acme/packages/web/opencode.json`
4. `/etc/opencode/opencode.json`

The package config overrides matching settings from the repository config, which overrides the global config. The system config overrides all of them. Settings that do not conflict are preserved. [Policies](configure/policies.md#precedence) from global and project files evaluate in the reverse order, and system policies outrank all of them.

## Schema <a href="#schema" id="schema"></a>

The complete OpenCode configuration schema is available at [opencode.ai/config.json](https://opencode.ai/config.json).

Add the `$schema` field to your configuration file to enable validation and autocomplete in editors that support JSON Schema:

{% code title="opencode.json" %}
```json
{
  "$schema": "https://opencode.ai/config.json"
}
```
{% endcode %}

Use the schema as the source of truth for available fields, accepted values, and nested configuration shapes.

### Shell <a href="#shell" id="shell"></a>

Set the shell used by the terminal and shell tools.

```jsonc
{
  "shell": "/bin/zsh",
}
```

### Model <a href="#model" id="model"></a>

Set the default model in `provider/model` format. The root default currently does not retain a `#variant`; agent and command model references can select one.

```jsonc
{
  "model": "anthropic/claude-sonnet-5-5",
}
```

See the [models guide](configure/models.md) for model selection and local models.

### Agent <a href="#agent" id="agent"></a>

Choose the primary agent used when a session does not select one explicitly.

```jsonc
{
  "default_agent": "build",
}
```

See the [agents guide](configure/agents.md) for built-in and custom agents.

### Updates <a href="#updates" id="updates"></a>

Control update checks from the global config. Set `update` to `"disable"` to skip them, `"notify"` to show available updates before installing them, or `"auto"` to install updates automatically. When omitted, `update` defaults to `"notify"`.

Automatic installation does not restart a running server. Restart it manually to activate the installed update. Project-level values are ignored.

```jsonc
{
  "update": "notify",
}
```

### Username <a href="#username" id="username"></a>

Set a username. OpenCode accepts this field but does not display it in conversations.

```jsonc
{
  "username": "alice",
}
```

### Permissions <a href="#permissions" id="permissions"></a>

Define ordered rules that allow, deny, or ask before an agent uses a tool on a matching resource.

```jsonc
{
  "permissions": [
    {
      "action": "shell",
      "resource": "git push *",
      "effect": "ask",
    },
  ],
}
```

See the [permissions guide](configure/permissions.md) for rule matching and available actions.

### Policies <a href="#policies" id="policies"></a>

Allow or deny use of a provider, hard-deny a permission check, or block an MCP server, skill, or plugin, with ordered statements that broader configuration can override.

```jsonc
{
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "anthropic", "effect": "allow" },
    { "action": "tool.use", "resource": "shell:git push *", "effect": "deny" },
  ],
}
```

See the [policies guide](configure/policies.md) for matching, precedence across configuration files, and Console-managed policy.

### Agents <a href="#agents" id="agents"></a>

Override built-in agents or define specialized agents with their own model, instructions, mode, and permissions.

```jsonc
{
  "agents": {
    "reviewer": {
      "description": "Review changes without editing files",
      "mode": "subagent",
      "system": "Focus on correctness, security, and missing tests.",
      "permissions": [{ "action": "edit", "resource": "*", "effect": "deny" }],
    },
  },
}
```

See the [agents guide](configure/agents.md) for all agent options and file-based agents.

### Snapshots <a href="#snapshots" id="snapshots"></a>

Enable or disable filesystem snapshots used by undo and revert behavior.

```jsonc
{
  "snapshots": false,
}
```

See the [snapshots guide](configure/snapshots.md) for undo and redo behavior.

### Watcher <a href="#watcher" id="watcher"></a>

Ignore files and directories that should not trigger filesystem updates.

```jsonc
{
  "watcher": {
    "ignore": ["dist/**", "coverage/**"],
  },
}
```

### Formatter <a href="#formatter" id="formatter"></a>

Format files after the `write`, `edit`, or `patch` tools change them. Set `formatter` to `true` to enable available built-in formatters.

```jsonc
{
  "formatter": true,
}
```

See the [formatters guide](configure/formatters.md) for built-ins and custom formatters.

### Media <a href="#media" id="media"></a>

Control how oversized images loaded by the `read` tool are resized or rejected before they are sent to a model.

```jsonc
{
  "media": {
    "image": {
      "auto_resize": true,
      "max_width": 2000,
      "max_height": 2000,
      "max_base64_bytes": 5242880,
    },
  },
}
```

See the [attachments guide](configure/attachments.md) for image processing and limits.

### Output <a href="#output" id="output"></a>

Set the maximum number of lines and bytes retained from a tool result.

```jsonc
{
  "tool_output": {
    "max_lines": 2000,
    "max_bytes": 51200,
  },
}
```

### Search <a href="#search" id="search"></a>

Choose how OpenCode searches the web. Use `"random"` to select an available provider automatically.

```jsonc
{
  "websearch": {
    "provider": "random",
  },
}
```

See the [web search guide](configure/web-search.md) for providers, credentials, selection, rate limits, and disabling search.

### MCP <a href="#mcp" id="mcp"></a>

Configure local and remote Model Context Protocol servers. Global `mcp.timeout` values apply to servers defined in configuration files; each server’s `timeout` overrides them.

```jsonc
{
  "mcp": {
    "servers": {
      "playwright": {
        "type": "local",
        "command": ["bunx", "@playwright/mcp"],
      },
    },
  },
}
```

See the [MCP guide](configure/mcp-servers.md) for remote servers, OAuth, environment variables, and timeouts.

### Compaction <a href="#compaction" id="compaction"></a>

Control automatic context compaction and how much recent context it preserves.

```jsonc
{
  "compaction": {
    "auto": true,
    "keep": {
      "tokens": 15000,
    },
    "buffer": "15%",
  },
}
```

`buffer` is the share of the model’s context window kept free before automatic compaction starts.

Local summaries remain the default. Opt into native provider compaction for both automatic and manual requests with a provider or model policy:

```jsonc
{
  "providers": {
    "openai": {
      "settings": { "compaction": { "type": "native" } },
      "models": {
        "gpt-6.1-sol": { "settings": { "compaction": { "type": "summary" } } },
      },
    },
  },
}
```

A model setting overrides the provider setting. Automatic compaction uses the selected model’s usable input budget. Provider checkpoints keep recent user messages within the same `compaction.keep.tokens` budget that local summaries use for their retained tail. Top-level `compaction.auto: false` disables new automatic compaction without discarding installed checkpoints. See the [compaction guide](configure/compaction.md) for budgeting and overflow recovery.

### Warming <a href="#warming" id="warming"></a>

Keep recently active model sessions warm with periodic transient requests. Warming is disabled by default; set it to `true` to warm just before each model’s cache expires, for up to 30 minutes.

```jsonc
{
  "warming": {
    "prompt": "Do not perform any work. Reply with exactly: OK",
    "interval": "auto",
    "duration": "30 minutes",
  },
}
```

A provider’s or model’s `settings.cache.warming` overrides it, and `settings.cache.ttl` sets how long the provider keeps the cache. See the [warming guide](configure/warming.md) for request behavior, customization, and cost considerations, and [cache lifetime](configure/models.md#cache-lifetime) for `cache.ttl`.

### Skills <a href="#skills" id="skills"></a>

Add directories or URLs that OpenCode should search for agent skills.

```jsonc
{
  "skills": ["./team-skills", "https://example.com/.well-known/skills/"],
}
```

See the [skills guide](configure/skills.md) for skill structure and automatic discovery under `.opencode/skills/`.

### Commands <a href="#commands" id="commands"></a>

Define reusable slash commands as named prompt templates.

```jsonc
{
  "commands": {
    "review": {
      "description": "Review the current changes",
      "template": "Review the current diff for correctness and missing tests.",
    },
  },
}
```

See the [commands guide](configure/commands.md) for arguments, models, agents, and file-based commands.

### Instructions <a href="#instructions" id="instructions"></a>

Declare additional instruction files, globs, or HTTP(S) URLs. OpenCode loads them alongside discovered `AGENTS.md` files.

```jsonc
{
  "instructions": ["CONTRIBUTING.md", "docs/guidelines/*.md"],
}
```

See the [instructions guide](configure/instructions.md) for project instructions and `AGENTS.md`.

### References <a href="#references" id="references"></a>

Make local directories or Git repositories available as named supporting context.

```jsonc
{
  "references": {
    "docs": {
      "path": "../product-docs",
      "description": "Product behavior and terminology",
    },
    "effect": {
      "repository": "Effect-TS/effect",
      "branch": "main",
    },
  },
}
```

See the [references guide](configure/references.md) for shorthand, visibility, and path resolution.

### Worktrees <a href="#worktrees" id="worktrees"></a>

Set the parent directory for new local worktrees. OpenCode appends the requested or generated worktree name.

```jsonc
{
  "worktree": {
    "directory": "../worktrees",
  },
}
```

Relative paths resolve against the project’s saved canonical checkout. This applies to global and project configuration alike; absolute paths are used as-is, and `~/` resolves against the user’s home directory.

For example, this global configuration places new worktrees under each project’s own `.lane/trees/` directory:

```jsonc
{
  "worktree": {
    "directory": ".lane/trees",
  },
}
```

Without this setting, creation uses the server’s data directory under `worktree/<first-six-project-ID-characters>`. Worktree creation and refresh load configuration from the project’s saved canonical checkout, including when other clones share its project ID. Changing it does not move existing worktrees.

Git is the built-in default. A [plugin](intro/plugins/server.md#worktrees) that registers a strategy automatically becomes the default in that plugin runtime. Project operations use the canonical checkout’s runtime. Strategy-specific options belong to that plugin, not the `worktree` config object.

### Plugins <a href="#plugins" id="plugins"></a>

Load plugins from packages or local plugin directories. Use the object form when a plugin accepts options.

```jsonc
{
  "plugins": [
    "opencode-example-plugin",
    {
      "package": "./plugins/local",
      "options": {
        "enabled": true,
      },
    },
  ],
}
```

See the [plugins guide](configure/plugins.md) for plugin loading and configuration.

### Providers <a href="#providers" id="providers"></a>

Configure providers and add or override their models, request settings, headers, and model variants.

```jsonc
{
  "providers": {
    "openai": {
      "models": {
        "gpt-6.1-sol-custom": {
          "modelID": "gpt-6.1-sol",
          "name": "GPT-6.1 Sol Custom",
          "limit": {
            "context": 200000,
            "output": 32000,
          },
        },
      },
    },
  },
}
```

Provider `settings.transport: "websocket"` selects its session WebSocket.

See the [providers guide](configure/providers.md) for credentials, custom endpoints, provider packages, the WebSocket transport, and model configuration.

## Variables <a href="#variables" id="variables"></a>

You can use variable substitution in your config files to reference environment variables and file contents. Place references inside JSON strings.

### Env vars <a href="#env-vars" id="env-vars"></a>

Use `{env:VARIABLE_NAME}` to substitute environment variables:

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "{env:OPENCODE_MODEL}",
  "providers": {
    "anthropic": {
      "settings": {
        "apiKey": "{env:ANTHROPIC_API_KEY}",
      },
    },
  },
}
```
{% endcode %}

If the environment variable is not set, it will be replaced with an empty string.

### Files <a href="#files" id="files"></a>

Use `{file:path/to/file}` to substitute the contents of a file:

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "openai": {
      "settings": {
        "apiKey": "{file:~/.secrets/openai-key}",
      },
    },
  },
}
```
{% endcode %}

File paths can be:

* Relative to the config file directory
* Absolute, or starting with `~/` for your home directory

If the file does not exist, it will be replaced with an empty string.

These are useful for:

* Keeping sensitive data like API keys in separate files.
* Sharing common configuration snippets across multiple config files.

## Experimental <a href="#experimental" id="experimental"></a>

**Warning**

Experimental settings may change, break, or be removed in any release without notice. Don’t rely on them for stable workflows.

All experimental settings live under the `experimental` key:

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "experimental": {
    "todo": true,
    "subagent_depth": 2,
    "image_generate": { "model": "openai/gpt-image-2" },
    "location_idle_timeout": "4 hours",
  },
}
```
{% endcode %}

### Todos <a href="#todos" id="todos"></a>

Set `todo` to `true` to give agents a `todowrite` tool for tracking multi-step work. Defaults to `false`.

### Subagent depth <a href="#subagent-depth" id="subagent-depth"></a>

`subagent_depth` sets how deeply subagents can start their own subagents. Defaults to `2`, so a subagent can start its own subagents, but those cannot start any more. The built-in `general` subagent can start subagents up to this limit, but `explore` can’t.

### Image generation <a href="#image-generation" id="image-generation"></a>

`image_generate` sets the default model for the [`generate_image`](configure/tools.md#image-generate) tool, as `providerID/modelID`, optionally with `#variant`. When that model isn’t available or can’t handle a request, OpenCode picks another image model automatically.

```jsonc
{
  "experimental": {
    "image_generate": {
      "model": "openai/gpt-image-2",
    },
  },
}
```

### Video generation <a href="#video-generation" id="video-generation"></a>

`video_generate` sets the default model for the `generate_video` tool, as `providerID/modelID`, optionally with `#variant`. When that model isn’t available, OpenCode picks another video model automatically.

`duration` sets a default length in seconds, sent only when the configured model is used and the agent doesn’t set a length. Other models keep their own default, since many only accept short clips.

```jsonc
{
  "experimental": {
    "video_generate": {
      "model": "google-vertex/veo-3.1-generate-001",
      "duration": 8,
    },
  },
}
```

### Location idle timeout <a href="#location-idle-timeout" id="location-idle-timeout"></a>

`location_idle_timeout` controls how long a project location can go without session activity before OpenCode unloads its services. It takes a duration such as `"2 hours"` and defaults to `"60 minutes"`. Running sessions and background jobs keep a location loaded. Set it to `false` to never unload idle locations. Project config can override the global value.

```jsonc
{
  "experimental": {
    "location_idle_timeout": false,
  },
}
```

### Deprecated policies <a href="#deprecated-policies" id="deprecated-policies"></a>

`experimental.policies` is deprecated. Use top-level [`policies`](configure/policies.md) instead. The old key still works and merges into `policies`.
