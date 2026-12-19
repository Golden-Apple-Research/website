# Quickstart

Pi runs in your terminal and works with files on your machine. To use it, you need access to a model through a supported provider. This can be a subscription, an API key, or a local model.

For native Windows setup, read [Windows Setup](../guides-1/run-pi-on-windows.md). For Android, read [Termux Setup](../guides-1/run-pi-on-android-with-termux.md).

## 1. Install Pi <a href="#id-1-install-pi" id="id-1-install-pi"></a>

Install Pi with the installer on macOS, Linux, or Windows:

```
curl -fsSL https://pi.dev/install.sh | sh
```

```
powershell -c "irm https://pi.dev/install.ps1 | iex"
```

Both installers pin all dependencies and update Pi with `pi update`. Alternatively, install Pi from npm, which does not pin transitive dependencies. This requires Node.js 22.19 or newer:

```
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
```

Pi does not require dependency lifecycle scripts for a normal npm installation.

With Nix on macOS or Linux, install the latest release from Pi's flake. Nix builds Pi from source:

```
nix profile add github:earendil-works/pi/stable
```

Older Nix versions use `nix profile install` instead. Update with `nix profile upgrade pi`; `pi update` cannot update a Nix installation. To pin a release, use a tag such as `github:earendil-works/pi/v1.0.0`.

Verify the installation:

```
pi --version
```

## 2. Start Pi <a href="#id-2-start-pi" id="id-2-start-pi"></a>

Change to the folder you want Pi to work with, then start it:

```
cd /path/to/folder
pi
```

The working folder helps Pi discover relevant files, instructions, and configuration. Pi also uses it to group saved sessions.

<img src="../.gitbook/assets/interactive mode (1).png" alt="Pi running in a terminal with a conversation, input editor, and status footer" width="750">

The interface shows your conversation, an editor for prompts and commands, and a footer with the current folder, model, and session status. See [Use Pi in the terminal](../guides-1/use-pi-in-the-terminal.md) to learn how to add files, run commands, direct ongoing work, and manage results.

## 3. Choose a model <a href="#id-3-choose-a-model" id="id-3-choose-a-model"></a>

A **model** generates Pi's responses. A **provider** is the service or account Pi uses to access that model.

In Pi, run:

```
/login
```

Choose a provider, then follow the prompts to use a subscription or store an API key. Run `/model` afterward if you want to select a different available model.

See [Choose a model and provider](../guides-1/choose-a-model.md) for supported providers, environment-variable authentication, local models, and custom endpoints.

## 4. Give Pi a task <a href="#id-4-give-pi-a-task" id="id-4-give-pi-a-task"></a>

Pi shows each file read, search, command, and edit it performs. It does not ask before every tool call.

Enter a task that matches your work, for example:

```
Summarize @meeting-notes.md and save the action items to action-items.md.
```

```
Explain how this repository is structured and how to run its checks.
```

```
Compare @previous.csv with @current.csv and summarize the important changes.
```

Type `@` in the editor to search for a file instead of entering its full path. When Pi finishes, review its response and any changed files. Use version control or backups for important work. For untrusted or unattended work, use a container or another sandbox. See [Security](../guides-1/run-pi-safely.md).

## Continue later <a href="#continue-later" id="continue-later"></a>

Pi saves sessions automatically. Exit Pi, then resume the most recent session for the same working folder with:

```
pi --continue
```

Use `/resume` to choose another saved session. See [Continue or branch a session](../guides-1/sessions-and-context.md) for session naming, branching, compaction, export, and sharing.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Use Pi interactively](../guides-1/use-pi-in-the-terminal.md) to learn input, commands, shortcuts, and queued messages.
* [Add instructions](../guides-1/configuration.md#context-files) that Pi should follow whenever it works in a folder.
* [Choose a model and provider](../guides-1/choose-a-model.md).

### Choose how to customize Pi <a href="#choose-how-to-customize-pi" id="choose-how-to-customize-pi"></a>

Start with the least powerful mechanism that meets your need:

| Need                                                | Start with                                                |
| --------------------------------------------------- | --------------------------------------------------------- |
| Give Pi persistent instructions for a folder        | [`AGENTS.md`](../guides-1/configuration.md#context-files) |
| Reuse a prompt from the `/` menu                    | [Prompt template](../guides-1/prompt-templates.md)        |
| Add task-specific instructions and supporting files | [Skill](../guides-1/skills.md)                            |
| Add executable tools, commands, or event handlers   | [Extension](../guides-1/extensions.md)                    |
| Build a custom terminal component                   | [Terminal UI](../guides-1/terminal-ui.md)                 |
| Connect an unsupported model service                | [Custom provider](../guides-1/custom-providers.md)        |
| Install or distribute several resources             | [Pi package](../guides-1/pi-packages.md)                  |

## Uninstall Pi <a href="#uninstall-pi" id="uninstall-pi"></a>

If you installed Pi with npm, run:

```
npm uninstall -g @earendil-works/pi-coding-agent
```

If you used the installer, run it again and choose **Uninstall Pi**:

```
curl -fsSL https://pi.dev/install.sh | sh
```

If you installed Pi with Nix, run:

```
nix profile remove pi
```

None of these methods removes configuration, credentials, sessions, or installed Pi packages from `~/.pi/agent/`.
