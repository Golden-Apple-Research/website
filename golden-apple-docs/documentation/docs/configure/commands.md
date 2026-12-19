# Commands

Create `.opencode/commands/review.md` to turn a prompt into `/review`:

{% code title=".opencode/commands/review.md" %}
```md
Review $ARGUMENTS for bugs and missing tests.
```
{% endcode %}

Run it from the TUI with a target:

```
/review src/auth.ts
```

OpenCode submits `Review src/auth.ts for bugs and missing tests.` as a user prompt.

## Markdown <a href="#markdown" id="markdown"></a>

Put global commands in `~/.config/opencode/commands/` and project commands in `.opencode/commands/`.

```
~/.config/opencode/commands/review.md
.opencode/commands/review.md
```

Only `.md` files are discovered. Nested paths become command names with `/` separators:

{% code title=".opencode/commands/team/review.md" %}
```md
Review $ARGUMENTS using the team's checklist.
```
{% endcode %}

Run the nested command as `/team/review src/auth.ts`. The legacy singular directory `command/` is also discovered, but use `commands/` for new files.

Add YAML frontmatter when the command needs metadata. The trimmed Markdown body is always the prompt template.

{% code title=".opencode/commands/review.md" %}
```md
---
description: Review code for correctness
agent: plan
model: anthropic/claude-sonnet-5-5#high
---

Review $ARGUMENTS. Report bugs first.
```
{% endcode %}

## JSON <a href="#json" id="json"></a>

Define commands under `commands` in any OpenCode JSON or JSONC [configuration file](../config.md). Each command requires a `template`.

{% code title="opencode.jsonc" %}
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "commands": {
    "review": {
      "description": "Review code for correctness",
      "template": "Review $ARGUMENTS. Report bugs first.",
    },
  },
}
```
{% endcode %}

## Fields <a href="#fields" id="fields"></a>

Markdown frontmatter and JSON entries accept the same fields, except that Markdown gets `template` from the file body.

| Field         | Required  | Behavior                                                                       |
| ------------- | --------- | ------------------------------------------------------------------------------ |
| `template`    | JSON only | Prompt template.                                                               |
| `description` | No        | Text shown in command lists and discovery.                                     |
| `agent`       | No        | Agent selected when the command runs.                                          |
| `model`       | No        | Model override in `provider/model` or `provider/model#variant` format.         |
| `subagent`    | No        | `true` runs in a background child session; `false` forces the current session. |
| `subtask`     | No        | Deprecated alias for `subagent`.                                               |

For example, this JSON command sets every current optional field:

{% code title="opencode.jsonc" %}
```jsonc
{
  "commands": {
    "audit": {
      "template": "Audit $ARGUMENTS.",
      "description": "Audit a package",
      "agent": "general",
      "model": "anthropic/claude-sonnet-5-5#high",
      "subagent": true,
    },
  },
}
```
{% endcode %}

Do not put `template` in Markdown frontmatter; the body supplies it.

## Arguments <a href="#arguments" id="arguments"></a>

Use `$ARGUMENTS` for the complete argument string exactly as entered.

{% code title=".opencode/commands/component.md" %}
```md
Create a typed React component named $ARGUMENTS.
```
{% endcode %}

For `/component Account Settings`, the placeholder becomes `Account Settings`.

## Positions <a href="#positions" id="positions"></a>

Use `$1`, `$2`, and higher numbers for parsed positional arguments. Single or double quotes group words and are removed.

{% code title=".opencode/commands/check.md" %}
```md
Check $1. Focus on $2.
```
{% endcode %}

For `/check src/auth.ts "error handling"`, `$1` becomes `src/auth.ts` and `$2` becomes `error handling`.

The highest-numbered placeholder consumes its argument and everything after it. Missing positions become empty strings.

{% code title=".opencode/commands/compare.md" %}
```md
Compare $1 with $2.
```
{% endcode %}

For `/compare api stable branch`, OpenCode submits `Compare api with stable branch.`

## Fallback <a href="#fallback" id="fallback"></a>

When a template has no `$ARGUMENTS` or positional placeholder, OpenCode appends non-empty arguments after a blank line.

{% code title=".opencode/commands/explain.md" %}
```md
Explain this code clearly.
```
{% endcode %}

For `/explain src/cache.ts`, the prompt becomes:

```
Explain this code clearly.

src/cache.ts
```

## Shell <a href="#shell" id="shell"></a>

Wrap a shell command in `!` followed by backticks to insert its output before the prompt is submitted.

{% code title=".opencode/commands/review-diff.md" %}
```md
Review this diff:

!`git diff --stat && git diff`
```
{% endcode %}

OpenCode runs each block with the configured shell in the active project location and inserts its combined output. Argument placeholders are expanded first:

{% code title=".opencode/commands/history.md" %}
```md
Summarize these commits:

!`git log --oneline -$1`
```
{% endcode %}

For `/history 5`, the shell receives `git log --oneline -5`. Do not place untrusted arguments inside shell blocks.

**Warning**

Shell blocks run when OpenCode evaluates the command, outside the agent’s tool permission flow. Only use commands from sources you trust.

## Attachments <a href="#attachments" id="attachments"></a>

Stored templates do not expand `@path`; it remains ordinary prompt text.

{% code title=".opencode/commands/readme.md" %}
```md
Review @README.md.
```
{% endcode %}

To attach a file, add it through the composer when invoking the command. OpenCode preserves those composer attachments when it submits the expanded prompt.

## Execution <a href="#execution" id="execution"></a>

Commands expand arguments and shell blocks before submitting a durable user prompt. They run in the current session by default.

{% code title=".opencode/commands/plan.md" %}
```md
---
agent: plan
---

Plan $ARGUMENTS.
```
{% endcode %}

Running `/plan migration` switches the current session to `plan` before submitting the prompt.

Model selection follows these rules:

1. A command `model` overrides every other model.
2. Otherwise, the selected command agent’s configured model overrides the model active at invocation.
3. Otherwise, the current session model remains active.

For example, this command selects both its agent and an explicit model:

{% code title=".opencode/commands/design.md" %}
```md
---
agent: plan
model: openai/gpt-6.1-sol#high
---

Design $ARGUMENTS.
```
{% endcode %}

## Background <a href="#background" id="background"></a>

Set `subagent: true` to run a command in a background child session.

{% code title=".opencode/commands/audit.md" %}
```md
---
description: Audit changes
agent: general
subagent: true
---

Audit $ARGUMENTS for bugs and missing tests.
```
{% endcode %}

The parent stays available and keeps its agent and model. OpenCode sends the child’s result or failure back to the parent when the child finishes.

| Value   | Behavior                                                                           |
| ------- | ---------------------------------------------------------------------------------- |
| `true`  | Always use a child, even when the selected agent has `mode: primary`.              |
| `false` | Always use the current session, even when the selected agent has `mode: subagent`. |
| Omitted | Use a child only when the selected agent has `mode: subagent`.                     |

The child uses the command model, then the selected agent’s model, then the parent’s model. Legacy `subtask` remains accepted; if both fields are present, `subagent` wins.

```yaml
subagent: false
subtask: true
```

This example runs in the current session because `subagent` takes precedence.

## Loading <a href="#loading" id="loading"></a>

Markdown and JSON commands share one registry. Later sources replace earlier commands with the same name.

```
~/.config/opencode/commands/review.md   # Lower priority
.opencode/commands/review.md           # Replaces the global command
```

Project sources take precedence over global sources, and nearer project sources take precedence over ancestor sources. A custom definition can also replace an earlier built-in command. OpenCode reloads command files and configuration changes automatically.

{% code title=".opencode/commands/review.md" %}
```md
Review only the staged changes: !`git diff --cached`
```
{% endcode %}

Saving this file updates `/review` without restarting OpenCode.
