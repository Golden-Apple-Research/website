# Pi

Pi is an extensible AI agent that works from your terminal. Give it a goal and a working folder, and it can inspect files, run commands, edit content, and work through multi-step tasks.

Use Pi for software development, research notes, writing projects, data files, or hobby work. You can use Pi as is, prompt it to adapt itself to your workflow, or build other applications powered by Pi using the SDK.

## Start using Pi <a href="#start-using-pi" id="start-using-pi"></a>

New to Pi? Follow the [Quickstart](get-started/quickstart.md) to install Pi, connect a model, and complete your first task.

If Pi is already installed, choose what you want to do:

* [Use Pi interactively](guides/use-pi-in-the-terminal.md) to add files, run commands, direct ongoing work, and export results.
* [Choose a model](guides/choose-a-model.md) or connect a subscription, API key, local model, or compatible endpoint.
* [Continue or branch a session](guides/sessions-and-context.md) to resume work or explore another approach without losing history.
* [Configure Pi](guides/configuration.md) for your preferences, working folders, instructions, and reusable resources.
* [Understand how Pi works](get-started/how-pi-works.md), including tools, context, sessions, and the agent loop.

## Customize Pi <a href="#customize-pi" id="customize-pi"></a>

Pi can reuse prompts, load specialized instructions, add executable integrations, change its terminal interface, connect model services, and distribute these resources as packages. Use the [Quickstart customization chooser](get-started/quickstart.md#choose-how-to-customize-pi) to select the smallest mechanism that meets your need.

## Automate or embed Pi <a href="#automate-or-embed-pi" id="automate-or-embed-pi"></a>

* Use [print mode](reference/command-line.md#invocation-and-output) for one-off and scripted tasks.
* Use [JSON event stream mode](reference/json-event-stream.md) to consume structured events from one run.
* Use [RPC mode](reference/rpc-mode.md) to control a separate Pi process.
* Use the [TypeScript SDK](guides/sdk.md) to run Pi inside an application.

## Find reference and setup information <a href="#find-reference-and-setup-information" id="find-reference-and-setup-information"></a>

Use the reference pages to look up [CLI options](reference/command-line.md), [settings](reference/settings-reference.md), [providers](reference/providers.md), [keybindings](reference/keybindings-reference.md), and [environment variables](reference/environment-variables.md).

For platform-specific help, see [Terminal Setup](guides/configure-your-terminal.md), [Windows](guides/run-pi-on-windows.md), [tmux](guides/run-pi-in-tmux.md), [Termux on Android](guides/run-pi-on-android-with-termux.md), or [Containerization](guides/run-pi-in-an-isolated-environment.md).

## Work safely <a href="#work-safely" id="work-safely"></a>

Pi's tools and extensions run with the permissions of the Pi process. Project trust controls which project resources Pi loads, but it does not sandbox tool calls. Review [Security](guides/run-pi-safely.md) before using untrusted files, repositories, extensions, or unattended automation.
