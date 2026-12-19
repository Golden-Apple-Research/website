# Pi

Pi is an extensible AI agent that works from your terminal. Give it a goal and a working folder, and it can inspect files, run commands, edit content, and work through multi-step tasks.

Use Pi for software development, research notes, writing projects, data files, or hobby work. You can use Pi as is, prompt it to adapt itself to your workflow, or build other applications powered by Pi using the SDK.

## Start using Pi <a href="#start-using-pi" id="start-using-pi"></a>

New to Pi? Follow the [Quickstart](quickstart.md) to install Pi, connect a model, and complete your first task.

If Pi is already installed, choose what you want to do:

* [Use Pi interactively](../guides-1/use-pi-in-the-terminal.md) to add files, run commands, direct ongoing work, and export results.
* [Choose a model](../guides-1/choose-a-model.md) or connect a subscription, API key, local model, or compatible endpoint.
* [Continue or branch a session](../guides-1/sessions-and-context.md) to resume work or explore another approach without losing history.
* [Configure Pi](../guides-1/configuration.md) for your preferences, working folders, instructions, and reusable resources.
* [Understand how Pi works](how-pi-works.md), including tools, context, sessions, and the agent loop.

## Customize Pi <a href="#customize-pi" id="customize-pi"></a>

Pi can reuse prompts, load specialized instructions, add executable integrations, change its terminal interface, connect model services, and distribute these resources as packages. Use the [Quickstart customization chooser](quickstart.md#choose-how-to-customize-pi) to select the smallest mechanism that meets your need.

## Automate or embed Pi <a href="#automate-or-embed-pi" id="automate-or-embed-pi"></a>

* Use [print mode](../reference-1/command-line.md#invocation-and-output) for one-off and scripted tasks.
* Use [JSON event stream mode](../reference-1/json-event-stream.md) to consume structured events from one run.
* Use [RPC mode](../reference-1/rpc-mode.md) to control a separate Pi process.
* Use the [TypeScript SDK](../guides-1/sdk.md) to run Pi inside an application.

## Find reference and setup information <a href="#find-reference-and-setup-information" id="find-reference-and-setup-information"></a>

Use the reference pages to look up [CLI options](../reference-1/command-line.md), [settings](../reference-1/settings-reference.md), [providers](../reference-1/providers.md), [keybindings](../reference-1/keybindings-reference.md), and [environment variables](../reference-1/environment-variables.md).

For platform-specific help, see [Terminal Setup](../guides-1/configure-your-terminal.md), [Windows](../guides-1/run-pi-on-windows.md), [tmux](../guides-1/run-pi-in-tmux.md), [Termux on Android](../guides-1/run-pi-on-android-with-termux.md), or [Containerization](../guides-1/run-pi-in-an-isolated-environment.md).

## Work safely <a href="#work-safely" id="work-safely"></a>

Pi's tools and extensions run with the permissions of the Pi process. Project trust controls which project resources Pi loads, but it does not sandbox tool calls. Review [Security](../guides-1/run-pi-safely.md) before using untrusted files, repositories, extensions, or unattended automation.
