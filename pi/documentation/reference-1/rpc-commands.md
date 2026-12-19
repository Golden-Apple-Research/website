# RPC Commands

This reference lists commands accepted on stdin in [RPC mode](rpc-mode.md). Each command and response is one JSON object. Shared message values use the [message types](message-types.md).

## Prompting <a href="#prompting" id="prompting"></a>

### prompt <a href="#prompt" id="prompt"></a>

Send a user prompt to the agent. The command response is emitted after the prompt is accepted, queued, or handled. Events continue streaming asynchronously after acceptance.

```
{"id": "req-1", "type": "prompt", "message": "Hello, world!"}
```

With images:

```
{"type": "prompt", "message": "What's in this image?", "images": [{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}]}
```

**During streaming**: If the agent is already streaming, you must specify `streamingBehavior` to queue the message:

```
{"type": "prompt", "message": "New instruction", "streamingBehavior": "steer"}
```

* `"steer"`: Queue the message while the agent is running. It is delivered after the current assistant turn finishes executing its tool calls, before the next LLM call.
* `"followUp"`: Wait until the agent finishes. Message is delivered only when agent stops.

If the agent is streaming and no `streamingBehavior` is specified, the command returns an error.

**Extension commands**: If the message is an extension command (e.g., `/mycommand`), it executes immediately even during streaming. Extension commands manage their own LLM interaction via `pi.sendMessage()`.

**Input expansion**: Skill commands (`/skill:name`) and prompt templates (`/template`) are expanded before sending/queueing.

Response:

```
{"id": "req-1", "type": "response", "command": "prompt", "success": true, "data": {"disposition": "started"}}
```

`data.disposition` is `"handled"` if an extension command or input handler consumed the prompt, `"queued"` if Pi queued it during a run, or `"started"` if Pi accepted it to start a run. This describes the submitted prompt, not independent work started by an extension or a guarantee of completion.

`success: true` means the prompt was accepted, queued, or handled immediately. `success: false` means the prompt was rejected before acceptance. Failures after acceptance are reported through the normal event and message stream, not as a second `response` for the same request id.

The `images` field is optional. Each image uses `ImageContent` format: `{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}`.

### steer <a href="#steer" id="steer"></a>

Queue a steering message while the agent is running. It is delivered after the current assistant turn finishes executing its tool calls, before the next LLM call. Skill commands and prompt templates are expanded. Extension commands are not allowed (use `prompt` instead).

```
{"type": "steer", "message": "Stop and do this instead"}
```

With images:

```
{"type": "steer", "message": "Look at this instead", "images": [{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}]}
```

The `images` field is optional. Each image uses `ImageContent` format (same as `prompt`).

Response:

```
{"type": "response", "command": "steer", "success": true, "data": {"disposition": "queued"}}
```

`data.disposition` is `"handled"` if an input handler consumed this steer, or `"queued"` if Pi queued it (including after a handler transformed it). It does not guarantee this message remains queued.

See [set\_steering\_mode](rpc-commands.md#set_steering_mode) for controlling how steering messages are processed.

### follow\_up <a href="#follow_up" id="follow_up"></a>

Queue a follow-up message to be processed after the agent finishes. Delivered only when agent has no more tool calls or steering messages. Skill commands and prompt templates are expanded. Extension commands are not allowed (use `prompt` instead).

```
{"type": "follow_up", "message": "After you're done, also do this"}
```

With images:

```
{"type": "follow_up", "message": "Also check this image", "images": [{"type": "image", "data": "base64-encoded-data", "mimeType": "image/png"}]}
```

The `images` field is optional. Each image uses `ImageContent` format (same as `prompt`).

Response:

```
{"type": "response", "command": "follow_up", "success": true, "data": {"disposition": "queued"}}
```

`data.disposition` has the same `"handled"` or `"queued"` meaning as for `steer`, applied to this follow-up.

See [set\_follow\_up\_mode](rpc-commands.md#set_follow_up_mode) for controlling how follow-up messages are processed.

### abort <a href="#abort" id="abort"></a>

Abort the current operation and wait for the session to become idle before responding.

```
{"type": "abort"}
```

Response:

```
{"type": "response", "command": "abort", "success": true}
```

### clear\_queue <a href="#clear_queue" id="clear_queue"></a>

Remove queued steering and follow-up messages and return their text.

```
{"type": "clear_queue"}
```

Response:

```
{
  "type": "response",
  "command": "clear_queue",
  "success": true,
  "data": {
    "steering": ["Change direction"],
    "followUp": ["Summarize when finished"]
  }
}
```

To implement interactive Esc behavior, send `clear_queue` before `abort`, then restore the returned text in the client editor. `abort` continues queued messages when they remain in the session.

### new\_session <a href="#new_session" id="new_session"></a>

Start a fresh session. Can be canceled by a `session_before_switch` extension event handler.

```
{"type": "new_session"}
```

With optional parent session tracking:

```
{"type": "new_session", "parentSession": "/path/to/parent-session.jsonl"}
```

Response:

```
{"type": "response", "command": "new_session", "success": true, "data": {"cancelled": false}}
```

If an extension canceled:

```
{"type": "response", "command": "new_session", "success": true, "data": {"cancelled": true}}
```

## State <a href="#state" id="state"></a>

### get\_state <a href="#get_state" id="get_state"></a>

Get current session state.

```
{"type": "get_state"}
```

Response:

```
{
  "type": "response",
  "command": "get_state",
  "success": true,
  "data": {
    "model": {...},
    "thinkingLevel": "medium",
    "isStreaming": false,
    "isCompacting": false,
    "steeringMode": "all",
    "followUpMode": "one-at-a-time",
    "sessionFile": "/path/to/session.jsonl",
    "sessionId": "abc123",
    "sessionName": "my-feature-work",
    "autoCompactionEnabled": true,
    "messageCount": 5,
    "pendingMessageCount": 0
  }
}
```

The `model` field is a full [Model](rpc-commands.md#model-object) object, or omitted when no model is selected. The `sessionName` field is the display name set via `set_session_name`, or omitted if not set.

### get\_messages <a href="#get_messages" id="get_messages"></a>

Get all messages in the conversation.

```
{"type": "get_messages"}
```

Response:

```
{
  "type": "response",
  "command": "get_messages",
  "success": true,
  "data": {"messages": [...]}
}
```

Messages are `AgentMessage` objects (see [Message Types](message-types.md)).

## Model <a href="#model" id="model"></a>

### set\_model <a href="#set_model" id="set_model"></a>

Switch to a specific model.

```
{"type": "set_model", "provider": "anthropic", "modelId": "claude-sonnet-4-20250514"}
```

Response contains the full [Model](rpc-commands.md#model-object) object:

```
{
  "type": "response",
  "command": "set_model",
  "success": true,
  "data": {...}
}
```

### cycle\_model <a href="#cycle_model" id="cycle_model"></a>

Cycle to the next available model. Returns `null` data if only one model available.

```
{"type": "cycle_model"}
```

Response:

```
{
  "type": "response",
  "command": "cycle_model",
  "success": true,
  "data": {
    "model": {...},
    "thinkingLevel": "medium",
    "isScoped": false
  }
}
```

The `model` field is a full [Model](rpc-commands.md#model-object) object.

### get\_available\_models <a href="#get_available_models" id="get_available_models"></a>

List all configured models.

```
{"type": "get_available_models"}
```

Response contains an array of full [Model](rpc-commands.md#model-object) objects:

```
{
  "type": "response",
  "command": "get_available_models",
  "success": true,
  "data": {
    "models": [...]
  }
}
```

## Thinking <a href="#thinking" id="thinking"></a>

### set\_thinking\_level <a href="#set_thinking_level" id="set_thinking_level"></a>

Set the reasoning/thinking level for models that support it.

```
{"type": "set_thinking_level", "level": "high"}
```

Levels: `"off"`, `"minimal"`, `"low"`, `"medium"`, `"high"`, `"xhigh"`, `"max"`

`"xhigh"` and `"max"` are exposed only when supported by the selected model. Some models, including GPT-5.6, expose both.

Response:

```
{"type": "response", "command": "set_thinking_level", "success": true}
```

### cycle\_thinking\_level <a href="#cycle_thinking_level" id="cycle_thinking_level"></a>

Cycle through available thinking levels. Returns `null` data if model doesn't support thinking.

```
{"type": "cycle_thinking_level"}
```

Response:

```
{
  "type": "response",
  "command": "cycle_thinking_level",
  "success": true,
  "data": {"level": "high"}
}
```

### get\_available\_thinking\_levels <a href="#get_available_thinking_levels" id="get_available_thinking_levels"></a>

List the thinking levels supported by the current model. Returns `["off"]` for a model without reasoning support.

```
{"type": "get_available_thinking_levels"}
```

Response:

```
{
  "type": "response",
  "command": "get_available_thinking_levels",
  "success": true,
  "data": {
    "levels": ["off", "minimal", "low", "medium", "high"]
  }
}
```

## Queue modes <a href="#queue-modes" id="queue-modes"></a>

### set\_steering\_mode <a href="#set_steering_mode" id="set_steering_mode"></a>

Control how steering messages (from `steer`) are delivered.

```
{"type": "set_steering_mode", "mode": "one-at-a-time"}
```

Modes:

* `"all"`: Deliver all steering messages after the current assistant turn finishes executing its tool calls
* `"one-at-a-time"`: Deliver one steering message per completed assistant turn (default)

Response:

```
{"type": "response", "command": "set_steering_mode", "success": true}
```

### set\_follow\_up\_mode <a href="#set_follow_up_mode" id="set_follow_up_mode"></a>

Control how follow-up messages (from `follow_up`) are delivered.

```
{"type": "set_follow_up_mode", "mode": "one-at-a-time"}
```

Modes:

* `"all"`: Deliver all follow-up messages when agent finishes
* `"one-at-a-time"`: Deliver one follow-up message per agent completion (default)

Response:

```
{"type": "response", "command": "set_follow_up_mode", "success": true}
```

## Compaction <a href="#compaction" id="compaction"></a>

### compact <a href="#compact" id="compact"></a>

Manually compact conversation context to reduce token usage.

```
{"type": "compact"}
```

With custom instructions:

```
{"type": "compact", "customInstructions": "Focus on code changes"}
```

Response:

```
{
  "type": "response",
  "command": "compact",
  "success": true,
  "data": {
    "summary": "Summary of conversation...",
    "firstKeptEntryId": "abc123",
    "tokensBefore": 150000,
    "estimatedTokensAfter": 32000,
    "usage": {
      "input": 32000,
      "output": 1200,
      "cacheRead": 0,
      "cacheWrite": 0,
      "totalTokens": 33200,
      "cost": {"input": 0.01, "output": 0.02, "cacheRead": 0, "cacheWrite": 0, "total": 0.03}
    },
    "details": {}
  }
}
```

`estimatedTokensAfter` is a heuristic estimate over the rebuilt message context immediately after compaction, not a provider-exact token count. `usage` reports the LLM call or calls that generated the summary and may be omitted by custom compaction handlers.

### set\_auto\_compaction <a href="#set_auto_compaction" id="set_auto_compaction"></a>

Enable or disable automatic compaction when context is nearly full.

```
{"type": "set_auto_compaction", "enabled": true}
```

Response:

```
{"type": "response", "command": "set_auto_compaction", "success": true}
```

## Retry <a href="#retry" id="retry"></a>

### set\_auto\_retry <a href="#set_auto_retry" id="set_auto_retry"></a>

Enable or disable automatic retry on transient errors (overloaded, rate limit, 5xx).

```
{"type": "set_auto_retry", "enabled": true}
```

Response:

```
{"type": "response", "command": "set_auto_retry", "success": true}
```

### abort\_retry <a href="#abort_retry" id="abort_retry"></a>

Abort an in-progress retry (cancel the delay and stop retrying).

```
{"type": "abort_retry"}
```

Response:

```
{"type": "response", "command": "abort_retry", "success": true}
```

## Bash <a href="#bash" id="bash"></a>

### bash <a href="#bash-1" id="bash-1"></a>

Execute a shell command and add output to conversation context. Output streams as `bash_execution_update` events while the command runs; the response contains the final result.

```
{"id": "req-1", "type": "bash", "command": "ls -la"}
```

Set `excludeFromContext` to `true` when the command output should be stored in the session but omitted from the model context on the next prompt.

Include an `id` to associate streamed `bash_execution_update` events with this command.

Response:

```
{
  "id": "req-1",
  "type": "response",
  "command": "bash",
  "success": true,
  "data": {
    "output": "total 48\ndrwxr-xr-x ...",
    "exitCode": 0,
    "cancelled": false,
    "truncated": false
  }
}
```

If output was truncated, includes `fullOutputPath`, or `fullOutputError` with the reason when the full output could not be saved (for example a full temp directory):

```
{
  "type": "response",
  "command": "bash",
  "success": true,
  "data": {
    "output": "truncated output...",
    "exitCode": 0,
    "cancelled": false,
    "truncated": true,
    "fullOutputPath": "/tmp/pi-bash-abc123.log"
  }
}
```

**How bash results reach the LLM:**

The `bash` command executes immediately and returns a `BashResult`. Internally, a `BashExecutionMessage` is created and stored in the agent's message state.

When the next `prompt` command is sent, Pi transforms context messages before sending them to the model. Unless `excludeFromContext` is true, the `BashExecutionMessage` becomes a `UserMessage` with this format:

````
Ran `ls -la`
```
total 48
drwxr-xr-x ...
```
````

This means:

1. Included bash output reaches the model on the **next prompt**, not immediately.
2. Multiple bash commands can run before a prompt; Pi includes each output that does not set `excludeFromContext`.

### abort\_bash <a href="#abort_bash" id="abort_bash"></a>

Abort a running bash command.

```
{"type": "abort_bash"}
```

Response:

```
{"type": "response", "command": "abort_bash", "success": true}
```

## Session <a href="#session" id="session"></a>

### get\_session\_stats <a href="#get_session_stats" id="get_session_stats"></a>

Get token usage, cost statistics, and current context window usage.

```
{"type": "get_session_stats"}
```

Response:

```
{
  "type": "response",
  "command": "get_session_stats",
  "success": true,
  "data": {
    "sessionFile": "/path/to/session.jsonl",
    "sessionId": "abc123",
    "userMessages": 5,
    "assistantMessages": 5,
    "toolCalls": 12,
    "toolResults": 12,
    "totalMessages": 22,
    "tokens": {
      "input": 50000,
      "output": 10000,
      "cacheRead": 40000,
      "cacheWrite": 5000,
      "total": 105000
    },
    "cost": 0.45,
    "contextUsage": {
      "tokens": 60000,
      "contextWindow": 200000,
      "percent": 30
    }
  }
}
```

`tokens` and `cost` include assistant messages, usage reported by tools, and compaction/branch-summary generation across the full session. `contextUsage` contains the actual current context-window estimate used for compaction and footer display.

`contextUsage` is omitted when no model or context window is available. `contextUsage.tokens` and `contextUsage.percent` are `null` immediately after compaction until a fresh post-compaction assistant response provides valid usage data.

### export\_html <a href="#export_html" id="export_html"></a>

Export session to an HTML file.

```
{"type": "export_html"}
```

With custom path:

```
{"type": "export_html", "outputPath": "/tmp/session.html"}
```

Response:

```
{
  "type": "response",
  "command": "export_html",
  "success": true,
  "data": {"path": "/tmp/session.html"}
}
```

### switch\_session <a href="#switch_session" id="switch_session"></a>

Load a different session file. Can be canceled by a `session_before_switch` extension event handler.

```
{"type": "switch_session", "sessionPath": "/path/to/session.jsonl"}
```

Response:

```
{"type": "response", "command": "switch_session", "success": true, "data": {"cancelled": false}}
```

If an extension canceled the switch:

```
{"type": "response", "command": "switch_session", "success": true, "data": {"cancelled": true}}
```

### fork <a href="#fork" id="fork"></a>

Create a new fork from a previous user message on the active branch. Can be canceled by a `session_before_fork` extension event handler. Returns the text of the message being forked from.

```
{"type": "fork", "entryId": "abc123"}
```

Response:

```
{
  "type": "response",
  "command": "fork",
  "success": true,
  "data": {"text": "The original prompt text...", "cancelled": false}
}
```

If an extension canceled the fork:

```
{
  "type": "response",
  "command": "fork",
  "success": true,
  "data": {"cancelled": true}
}
```

### clone <a href="#clone" id="clone"></a>

Duplicate the current active branch into a new session at the current position. Can be canceled by a `session_before_fork` extension event handler.

```
{"type": "clone"}
```

Response:

```
{
  "type": "response",
  "command": "clone",
  "success": true,
  "data": {"cancelled": false}
}
```

If an extension canceled the clone:

```
{
  "type": "response",
  "command": "clone",
  "success": true,
  "data": {"cancelled": true}
}
```

### get\_fork\_messages <a href="#get_fork_messages" id="get_fork_messages"></a>

Get user messages available for forking.

```
{"type": "get_fork_messages"}
```

Response:

```
{
  "type": "response",
  "command": "get_fork_messages",
  "success": true,
  "data": {
    "messages": [
      {"entryId": "abc123", "text": "First prompt..."},
      {"entryId": "def456", "text": "Second prompt..."}
    ]
  }
}
```

### get\_entries <a href="#get_entries" id="get_entries"></a>

Get all session entries in append order (excluding the session header). The session is an append-only tree of entries with stable ids, so an entry id works as a durable cursor: pass the last entry id you have seen as `since` to get only entries strictly after it, even across client restarts. Unlike `get_messages`, this includes pre-compaction history and abandoned branches.

```
{"type": "get_entries"}
```

With a cursor:

```
{"type": "get_entries", "since": "abc123"}
```

Response:

```
{
  "type": "response",
  "command": "get_entries",
  "success": true,
  "data": {
    "entries": [
      {"type": "message", "id": "def456", "parentId": "abc123", "timestamp": "...", "message": {"role": "user", "...": "..."}}
    ],
    "leafId": "def456"
  }
}
```

`leafId` is the id of the current leaf entry (`null` for an empty session), so a client can tell in one round trip whether the active branch moved. If `since` does not match any entry id, the response is `success: false`.

### get\_tree <a href="#get_tree" id="get_tree"></a>

Get the session as a tree of entries. Each node is `{entry, children, label?, labelTimestamp?}`. The result is an array because navigation APIs can create multiple roots; orphaned entries with broken parent chains also appear as roots.

```
{"type": "get_tree"}
```

Response:

```
{
  "type": "response",
  "command": "get_tree",
  "success": true,
  "data": {
    "tree": [
      {
        "entry": {"type": "message", "id": "abc123", "parentId": null, "...": "..."},
        "children": [
          {"entry": {"type": "message", "id": "def456", "parentId": "abc123", "...": "..."}, "children": []}
        ]
      }
    ],
    "leafId": "def456"
  }
}
```

### get\_last\_assistant\_text <a href="#get_last_assistant_text" id="get_last_assistant_text"></a>

Get the text content of the last assistant message. Messages without text from an aborted or failed turn, or that only call tools, are skipped.

```
{"type": "get_last_assistant_text"}
```

Response:

```
{
  "type": "response",
  "command": "get_last_assistant_text",
  "success": true,
  "data": {"text": "The assistant's response..."}
}
```

The `text` value is `null` if no assistant text exists.

### set\_session\_name <a href="#set_session_name" id="set_session_name"></a>

Set a display name for the current session. The name appears in session listings and helps identify sessions.

```
{"type": "set_session_name", "name": "my-feature-work"}
```

Response:

```
{
  "type": "response",
  "command": "set_session_name",
  "success": true
}
```

The current session name is available via `get_state` in the `sessionName` field. To set the initial name when starting RPC mode, pass `--name <name>` or `-n <name>` to the `pi --mode rpc` process.

## Discoverable commands <a href="#discoverable-commands" id="discoverable-commands"></a>

### get\_commands <a href="#get_commands" id="get_commands"></a>

Get available commands (extension commands, prompt templates, and skills). Run one through the `prompt` command by prefixing its name with `/`.

```
{"type": "get_commands"}
```

Response:

```
{
  "type": "response",
  "command": "get_commands",
  "success": true,
  "data": {
    "commands": [
      {
        "name": "fix-tests",
        "description": "Fix failing tests",
        "source": "prompt",
        "sourceInfo": {
          "path": "/home/user/myproject/.pi/agent/prompts/fix-tests.md",
          "source": "local",
          "scope": "project",
          "origin": "top-level"
        }
      }
    ]
  }
}
```

Each command has:

* `name`: Command name (use `/name`)
* `description`: Human-readable description (optional for extension commands)
* `source`: What kind of command:
  * `"extension"`: Registered via `pi.registerCommand()` in an extension
  * `"prompt"`: Loaded from a prompt template `.md` file
  * `"skill"`: Loaded from a skill directory (name is prefixed with `skill:`)
* `sourceInfo`: Metadata for the resource that registered the command:
  * `path`: Absolute path to the resource
  * `source`: How Pi discovered it, such as `"local"`, `"auto"`, or `"cli"`
  * `scope`: `"user"`, `"project"`, or `"temporary"`
  * `origin`: `"top-level"` for a directly loaded resource or `"package"` for a package resource
  * `baseDir`: Package base directory, when applicable

**Note**: Built-in TUI commands (`/settings`, `/hotkeys`, etc.) are not included. They are handled only in interactive mode and would not execute if sent via `prompt`.

## Model object <a href="#model-object" id="model-object"></a>

Model commands return the complete configured model definition. Costs are in US dollars per million tokens.

```
{
  "id": "claude-sonnet-4-20250514",
  "name": "Claude Sonnet 4",
  "api": "anthropic-messages",
  "provider": "anthropic",
  "baseUrl": "https://api.anthropic.com",
  "reasoning": true,
  "input": ["text", "image"],
  "contextWindow": 200000,
  "maxTokens": 16384,
  "cost": {
    "input": 3.0,
    "output": 15.0,
    "cacheRead": 0.3,
    "cacheWrite": 3.75
  }
}
```

For model configuration, see [Configure a compatible endpoint](../guides-1/choose-a-model.md#configure-a-compatible-endpoint). For TypeScript, use the exported `Model` type from `@earendil-works/pi-ai`.
