# Configure a template for Dev Containers

<details>

<summary>On this page</summary>



</details>

{% hint style="success" %}
Nix flakes are an alternate way to handle dependency management. With Nix flakes, developers and template administrators define environments and manage dependencies at a much deeper level, without requiring a container runtime.

To use them in Coder with or without NixOS, consult the [Nix(OS)](../../nix-os.md) page.
{% endhint %}

This guide covers the Dev Containers Integration, which uses Docker. For environments without Docker, see [Envbuilder](envbuilder.md) (maintenance mode ⚠️) as an alternative.

To enable Dev Containers in workspaces, configure your template with the Dev Containers modules and configurations outlined in this doc.

Dev Containers are currently not supported in Windows or macOS workspaces.

## Configuration Modes <a href="#configuration-modes" id="configuration-modes"></a>

There are two approaches to configuring Dev Containers in Coder:

### Manual Configuration <a href="#manual-configuration" id="manual-configuration"></a>

Use the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/devcontainer" target="_blank">`coder_devcontainer`</a> Terraform resource to explicitly define which Dev Containers should be started in your workspace. This approach provides:

* Predictable behavior and explicit control
* Clear template configuration
* Easier troubleshooting
* Better for production environments

This is the recommended approach for most use cases.

### Project Discovery <a href="#project-discovery" id="project-discovery"></a>

Alternatively, enable automatic discovery of Dev Containers in Git repositories. The agent scans for `devcontainer.json` files and surfaces them in the Coder UI. See [Environment Variables](./#environment-variables) for configuration options.

This approach is useful when developers frequently switch between repositories or work with many projects, as it reduces template maintenance overhead.

## Install the Dev Containers CLI <a href="#install-the-dev-containers-cli" id="install-the-dev-containers-cli"></a>

Use the <a href="https://registry.coder.com/modules/devcontainers-cli" target="_blank">devcontainers-cli</a> module to make sure the `@devcontainers/cli` is installed in your workspace:

```
module "devcontainers-cli" {
  count    = data.coder_workspace.me.start_count
  source   = "registry.coder.com/coder/devcontainers-cli/coder"
  agent_id = coder_agent.dev.id
}
```

Alternatively, install the devcontainer CLI manually in your base image.

## Configure Automatic Dev Container Startup <a href="#configure-automatic-dev-container-startup" id="configure-automatic-dev-container-startup"></a>

The <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/devcontainer" target="_blank">`coder_devcontainer`</a> resource automatically starts a Dev Container in your workspace, so it's ready when you access the workspace:

```
resource "coder_devcontainer" "my-repository" {
  count            = data.coder_workspace.me.start_count
  agent_id         = coder_agent.dev.id
  workspace_folder = "/home/coder/my-repository"
}
```

The `workspace_folder` attribute must point to a valid project folder containing a `devcontainer.json` file. Consider using the <a href="https://registry.coder.com/modules/git-clone" target="_blank">`git-clone`</a> module to make sure your repository is cloned and ready for automatic startup.

For multi-repo workspaces, define multiple `coder_devcontainer` resources, each pointing to a different repository. Each one runs as a separate sub-agent with its own terminal and apps in the dashboard.

## Enable Dev Containers Integration <a href="#enable-dev-containers-integration" id="enable-dev-containers-integration"></a>

Dev Containers integration is **enabled by default** in Coder 2.24.0 and later. You don't need to set any environment variables unless you want to change the default behavior.

If you need to explicitly disable Dev Containers, set the `CODER_AGENT_DEVCONTAINERS_ENABLE` environment variable to `false`:

```
resource "docker_container" "workspace" {
  count = data.coder_workspace.me.start_count
  image = "codercom/oss-dogfood:latest"
  env = [
    "CODER_AGENT_DEVCONTAINERS_ENABLE=false",  # Explicitly disable
    # ... Other environment variables.
  ]
  # ... Other container configuration.
}
```

See the [Environment Variables](./#environment-variables) section below for more details on available configuration options.

## Environment Variables <a href="#environment-variables" id="environment-variables"></a>

The following environment variables control Dev Container behavior in your workspace. Both `CODER_AGENT_DEVCONTAINERS_ENABLE` and `CODER_AGENT_DEVCONTAINERS_PROJECT_DISCOVERY_ENABLE` are **enabled by default**, so you typically don't need to set them unless you want to explicitly disable the feature.

### CODER\_AGENT\_DEVCONTAINERS\_ENABLE <a href="#coder_agent_devcontainers_enable" id="coder_agent_devcontainers_enable"></a>

**Default: `true`** • **Added in: v2.24.0**

Enables the Dev Containers integration in the Coder agent.

The Dev Containers feature is enabled by default. You can explicitly disable it by setting this to `false`.

### CODER\_AGENT\_DEVCONTAINERS\_PROJECT\_DISCOVERY\_ENABLE <a href="#coder_agent_devcontainers_project_discovery_enable" id="coder_agent_devcontainers_project_discovery_enable"></a>

**Default: `true`** • **Added in: v2.25.0**

Enables automatic discovery of Dev Containers in Git repositories.

When enabled, the agent scans the configured working directory (set via the `directory` attribute in `coder_agent`, typically the user's home directory) for Git repositories. If the directory itself is a Git repository, it searches that project. Otherwise, it searches immediate subdirectories for Git repositories.

For each repository found, the agent looks for `devcontainer.json` files in the [standard locations](../../../../user-guides/dev-containers/#add-a-devcontainerjson) and surfaces discovered Dev Containers in the Coder UI. Discovery respects `.gitignore` patterns.

Set to `false` if you prefer explicit configuration via `coder_devcontainer`.

### CODER\_AGENT\_DEVCONTAINERS\_DISCOVERY\_AUTOSTART\_ENABLE <a href="#coder_agent_devcontainers_discovery_autostart_enable" id="coder_agent_devcontainers_discovery_autostart_enable"></a>

**Default: `false`** • **Added in: v2.25.0**

Automatically starts Dev Containers discovered via project discovery.

When enabled, discovered Dev Containers will be automatically built and started during workspace initialization. This only applies to Dev Containers found via project discovery. Dev Containers defined with the `coder_devcontainer` resource always auto-start regardless of this setting.

## Attach Resources to Dev Containers <a href="#attach-resources-to-dev-containers" id="attach-resources-to-dev-containers"></a>

You can attach <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/app" target="_blank">`coder_app`</a>, <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/script" target="_blank">`coder_script`</a>, and <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/env" target="_blank">`coder_env`</a> resources to a `coder_devcontainer` by referencing its `subagent_id` attribute as the `agent_id`:

```
resource "coder_devcontainer" "my-repository" {
  count            = data.coder_workspace.me.start_count
  agent_id         = coder_agent.dev.id
  workspace_folder = "/home/coder/my-repository"
}

resource "coder_app" "code-server" {
  count        = data.coder_workspace.me.start_count
  agent_id     = coder_devcontainer.my-repository[0].subagent_id
  # ...
}

resource "coder_script" "dev-setup" {
  count        = data.coder_workspace.me.start_count
  agent_id     = coder_devcontainer.my-repository[0].subagent_id
  # ...
}

resource "coder_env" "my-var" {
  count    = data.coder_workspace.me.start_count
  agent_id = coder_devcontainer.my-repository[0].subagent_id
  # ...
}
```

This also enables using <a href="https://registry.coder.com/" target="_blank">Coder registry</a> modules that depend on these resources inside dev containers, by passing the `subagent_id` as the module's `agent_id`.

### Terraform-managed dev containers <a href="#terraform-managed-dev-containers" id="terraform-managed-dev-containers"></a>

When a `coder_devcontainer` has any `coder_app`, `coder_script`, or `coder_env` resource attached, it becomes a **terraform-managed** dev container. This changes how Coder handles the sub-agent:

* The sub-agent is pre-defined during Terraform provisioning rather than created dynamically.
* On dev container configuration changes, Coder updates the sub-agent in-place instead of deleting and recreating it.

### Interaction with devcontainer.json customizations <a href="#interaction-with-devcontainerjson-customizations" id="interaction-with-devcontainerjson-customizations"></a>

Terraform-defined resources and [`devcontainer.json` customizations](/broken/pages/4609a527132df078a6926e1d98ac54a811f9b04b) work together with some limitations. The `displayApps` settings from `devcontainer.json` are applied to terraform-managed dev containers, so you can control built-in app visibility (for example, hide VS Code Insiders) via `devcontainer.json` even when using Terraform resources.

However, custom `apps` defined in `devcontainer.json` are **not applied** to terraform-managed dev containers. If you need custom apps, define them as `coder_app` resources in Terraform instead.

## Per-Container Customizations <a href="#per-container-customizations" id="per-container-customizations"></a>

Developers can customize individual dev containers using the `customizations.coder` block in their `devcontainer.json` file. Available options include:

* `ignore` — Hide a dev container from Coder completely
* `autoStart`: Control whether the container starts automatically (requires `CODER_AGENT_DEVCONTAINERS_DISCOVERY_AUTOSTART_ENABLE` to be enabled)
* `name` — Set a custom agent name
* `displayApps` — Control which built-in apps appear
* `apps` — Define custom applications

For the full reference, see [Customizing dev containers](/broken/pages/4609a527132df078a6926e1d98ac54a811f9b04b).

## Complete Template Example <a href="#complete-template-example" id="complete-template-example"></a>

Here's a simplified template example that uses Dev Containers with manual configuration:

```
terraform {
  required_providers {
    coder  = { source = "coder/coder" }
    docker = { source = "kreuzwerker/docker" }
  }
}

provider "coder" {}
data "coder_workspace" "me" {}
data "coder_workspace_owner" "me" {}

resource "coder_agent" "dev" {
  arch                    = "amd64"
  os                      = "linux"
  startup_script_behavior = "blocking"
  startup_script          = "sudo service docker start"
  shutdown_script         = "sudo service docker stop"
  # ...
}

module "devcontainers-cli" {
  count    = data.coder_workspace.me.start_count
  source   = "registry.coder.com/coder/devcontainers-cli/coder"
  agent_id = coder_agent.dev.id
}

resource "coder_devcontainer" "my-repository" {
  count            = data.coder_workspace.me.start_count
  agent_id         = coder_agent.dev.id
  workspace_folder = "/home/coder/my-repository"
}

# Attaching resources to dev containers is optional. By attaching
# this resource to the dev container, we are changing how the dev
# container will be treated by Coder. This limits the ability to
# customize the injected agent via the devcontainer.json file.
resource "coder_env" "env" {
  count    = data.coder_workspace.me.start_count
  agent_id = coder_devcontainer.my-repository[0].subagent_id
  name     = "MY_VAR"
  value    = "my-value"
}
```

### Alternative: Project Discovery with Autostart <a href="#alternative-project-discovery-with-autostart" id="alternative-project-discovery-with-autostart"></a>

By default, discovered containers appear in the dashboard but developers must manually start them. To have them start automatically, enable autostart:

```
resource "docker_container" "workspace" {
  count = data.coder_workspace.me.start_count
  image = "codercom/oss-dogfood:latest"
  env = [
    # Project discovery is enabled by default, but autostart is not.
    # Enable autostart to automatically build and start discovered containers:
    "CODER_AGENT_DEVCONTAINERS_DISCOVERY_AUTOSTART_ENABLE=true",
    # ... Other environment variables.
  ]
  # ... Other container configuration.
}
```

With autostart enabled:

* Discovered containers automatically build and start during workspace initialization
* The `coder_devcontainer` resource is not required
* Developers can work with multiple projects seamlessly

{% hint style="info" %}
When using project discovery, you still need to install the devcontainers CLI using the module or in your base image.
{% endhint %}

## Example Template <a href="#example-template" id="example-template"></a>

The <a href="https://github.com/coder/coder/blob/release/2.40/examples/templates/docker-devcontainer" target="_blank">Docker (Dev Containers)</a> starter template demonstrates Dev Containers integration using Docker-in-Docker. It includes the `devcontainers-cli` module, `git-clone` module, and the `coder_devcontainer` resource.

## Next Steps <a href="#next-steps" id="next-steps"></a>

* [Dev Containers Integration](../../../../user-guides/dev-containers/)
* [Customizing Dev Containers](/broken/pages/4609a527132df078a6926e1d98ac54a811f9b04b)
* [Working with Dev Containers](/broken/pages/85c77589cf546456b1634aca81f62e8ae54247a9)
* [Troubleshooting Dev Containers](../../../../user-guides/dev-containers/troubleshooting-dev-containers.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/integrations/devcontainers/integration.md" target="_blank">Edit on GitHub</a>
