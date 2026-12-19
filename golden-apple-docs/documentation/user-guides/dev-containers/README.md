# Dev Containers

Run containerized development environments in your Coder workspace using the dev containers specification.

<details>

<summary>On this page</summary>



</details>

<a href="https://containers.dev/" target="_blank">Dev containers</a> define your development environment as code using a `devcontainer.json` file. Coder's Dev Containers integration uses the <a href="https://github.com/devcontainers/cli" target="_blank">`@devcontainers/cli`</a> and <a href="https://www.docker.com/" target="_blank">Docker</a> to seamlessly build and run these containers, with management in your dashboard.

This guide covers the Dev Containers integration. For workspaces without Docker, administrators can configure [Envbuilder](../../administration/integrations/dev-containers/configure-a-template-for-dev-containers/envbuilder.md) instead, which builds the workspace image itself from your dev container configuration.

{% hint style="warning" %}
Envbuilder is in **maintenance mode** with no new features planned.

The recommended way to use dev containers in Coder is the built-in [Dev Containers Integration](../../administration/integrations/dev-containers/configure-a-template-for-dev-containers/). To find the best approach for your deployment, ask in the <a href="https://discord.gg/coder" target="_blank">Coder Discord server</a>.
{% endhint %}

{% hint style="success" %}
Nix flakes let developers and/or template administrators define environments and manage dependencies at a much deeper level, without requiring a container runtime.

To use them in Coder with or without NixOS, consult the [Nix(OS)](../../administration/integrations/nix-os.md) page.
{% endhint %}

_Dev containers appear as sub-agents with their own apps, SSH access, and port forwarding_

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* Coder version 2.24.0 or later
* Docker available inside your workspace
* The `@devcontainers/cli` installed in your workspace

Dev Containers integration is enabled by default. Your workspace needs Docker (via Docker-in-Docker or a mounted socket) and the devcontainers CLI. Most templates with Dev Containers support include both. See [Configure a template for dev containers](../../administration/integrations/dev-containers/configure-a-template-for-dev-containers/) for setup details.

## Features <a href="#features" id="features"></a>

* Automatic dev container detection from repositories
* Seamless container startup during workspace initialization
* Change detection with outdated status indicator
* On-demand container rebuild via dashboard button
* Template-defined apps, scripts, and environment variables via Terraform (see [limitations](../../administration/integrations/dev-containers/configure-a-template-for-dev-containers/#interaction-with-devcontainerjson-customizations))
* Integrated IDE experience with VS Code
* Direct SSH access to containers
* Automatic port detection

## Get started <a href="#get-started" id="get-started"></a>

### Add a devcontainer.json <a href="#add-a-devcontainerjson" id="add-a-devcontainerjson"></a>

Add a `devcontainer.json` file to your repository. This file defines your development environment. You can place it in:

* `.devcontainer/devcontainer.json` (recommended)
* `.devcontainer.json` (root of repository)
* `.devcontainer/<folder>/devcontainer.json` (for multiple configurations)

The third option allows monorepos to define multiple dev container configurations in separate sub-folders. See the <a href="https://containers.dev/implementors/spec/#devcontainerjson" target="_blank">Dev Container specification</a> for details.

Here's a minimal example:

```
{
  "name": "My Dev Container",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu"
}
```

For more configuration options, see the <a href="https://containers.dev/" target="_blank">Dev Container specification</a>.

### Start your dev container <a href="#start-your-dev-container" id="start-your-dev-container"></a>

Coder automatically discovers dev container configurations in your repositories and displays them in your workspace dashboard. From there, you can start a dev container with a single click.

_Coder detects dev container configurations and displays them with a Start button_

If your template administrator has configured automatic startup (via the `coder_devcontainer` Terraform resource or autostart settings), your dev container will build and start automatically when the workspace starts.

### Connect to your dev container <a href="#connect-to-your-dev-container" id="connect-to-your-dev-container"></a>

Once running, your dev container appears as a sub-agent in your workspace dashboard. You can connect via:

* **Web terminal** in the Coder dashboard
* **SSH** using `coder ssh <workspace>.<agent>`
* **VS Code** using the "Open in VS Code Desktop" button

See [Working with dev containers](/broken/pages/85c77589cf546456b1634aca81f62e8ae54247a9) for detailed connection instructions.

## How it works <a href="#how-it-works" id="how-it-works"></a>

The Dev Containers integration uses the `devcontainer` command from <a href="https://github.com/devcontainers/cli" target="_blank">`@devcontainers/cli`</a> to manage containers within your Coder workspace.

When a workspace with Dev Containers integration starts:

1. If the template attaches `coder_app`, `coder_script`, or `coder_env` resources to the dev container, a sub-agent is pre-created with them.
2. The workspace initializes the Docker environment.
3. The integration detects repositories with dev container configurations.
4. Detected dev containers appear in the Coder dashboard.
5. If auto-start is configured (via `coder_devcontainer` or autostart settings), the integration builds and starts the dev container automatically.
6. Coder creates a sub-agent (or updates the pre-created one) for the running container, enabling direct access.

Without auto-start, users can manually start discovered dev containers from the dashboard.

### Agent naming <a href="#agent-naming" id="agent-naming"></a>

Each dev container gets its own agent name, derived from the workspace folder path. For example, a dev container with workspace folder `/home/coder/my-app` will have an agent named `my-app`.

Agent names are sanitized to contain only lowercase alphanumeric characters and hyphens. You can also set a [custom agent name](/broken/pages/4609a527132df078a6926e1d98ac54a811f9b04b#custom-agent-name) in your `devcontainer.json`.

## Limitations <a href="#limitations" id="limitations"></a>

* **Linux only**: Dev Containers are currently not supported in Windows or macOS workspaces
* Changes to `devcontainer.json` require manual rebuild using the dashboard button
* The `forwardPorts` property in `devcontainer.json` with `host:port` syntax (for example, `"db:5432"`) for Docker Compose sidecar containers is not yet supported. For single-container dev containers, use `coder port-forward` to access ports directly on the sub-agent.
* Some advanced dev container features might have limited support

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Working with dev containers](/broken/pages/85c77589cf546456b1634aca81f62e8ae54247a9): SSH, IDE integration, and port forwarding
* [Customizing dev containers](/broken/pages/4609a527132df078a6926e1d98ac54a811f9b04b): Custom agent names, apps, and display options
* [Troubleshooting dev containers](troubleshooting-dev-containers.md): Diagnose common issues
* <a href="https://containers.dev/" target="_blank">Dev Container specification</a>: Advanced configuration options
* <a href="https://containers.dev/features" target="_blank">Dev Container features</a>: Enhance your environment with pre-built tools

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/devcontainers/index.md" target="_blank">Edit on GitHub</a>
