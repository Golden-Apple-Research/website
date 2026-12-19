# Extend templates

<details>

<summary>On this page</summary>



</details>

There are a variety of Coder-native features to extend the configuration of your development environments. Many of the following features are defined in your templates using the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs" target="_blank">Coder Terraform provider</a>. The provider docs will provide code examples for usage. Alternatively, you can view our <a href="https://github.com/coder/coder/blob/release/2.40/examples/templates" target="_blank">example templates</a> to get started.

## Workspace agents <a href="#workspace-agents" id="workspace-agents"></a>

For users to connect to a workspace, the template must include a <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent" target="_blank">`coder_agent`</a>. The associated agent will facilitate [workspace connections](../../user-guides/access-your-workspace/) via SSH, port forwarding, and IDEs. The agent can also display real-time [workspace metadata](agent-metadata.md) like resource usage.

```
resource "coder_agent" "dev" {
  os   = "linux"
  arch = "amd64"
  dir  = "/workspace"
  display_apps {
    vscode = true
  }
}
```

You can also leverage [resource metadata](resource-metadata.md) to display static resource information from your template.

Templates must include some computational resource to start the agent. All processes on the workspace are then spawned from the agent. It also provides all information displayed in the dashboard's workspace view.

<img src="https://coder.com/docs/images/templates/healthy-workspace-agent.png" alt="A healthy workspace agent" height="1044" width="2404">

Multiple agents can be used in a single template or even a single resource. Each agent can have its own apps, startup script, and metadata. This can be used to associate multiple containers or VMs with a workspace.

## Resource persistence <a href="#resource-persistence" id="resource-persistence"></a>

The resources you define in a template can be _ephemeral_ or _persistent_. Persistent resources stay provisioned when workspaces are stopped, where as ephemeral resources are destroyed and recreated on restart. All resources are destroyed when a workspace is deleted.

You can read more about how resource behavior and workspace state in the [workspace lifecycle documentation](../../user-guides/workspace-lifecycle.md).

Template resources follow the <a href="https://developer.hashicorp.com/terraform/language/resources/behavior#how-terraform-applies-a-configuration" target="_blank">behavior of Terraform resources</a> and can be further configured  using the <a href="https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle" target="_blank">lifecycle argument</a>.

A common configuration is a template whose only persistent resource is the home directory. This allows the developer to retain their work while making sure the rest of their environment is consistently up-to-date on each workspace restart.

When a workspace is deleted, the control plane essentially runs a <a href="https://www.terraform.io/cli/commands/destroy" target="_blank">terraform destroy</a> to remove all resources associated with the workspace.

{% hint style="success" %}
Terraform's <a href="https://www.terraform.io/language/meta-arguments/lifecycle#prevent_destroy" target="_blank">prevent-destroy</a> and <a href="https://www.terraform.io/language/meta-arguments/lifecycle#ignore_changes" target="_blank">ignore-changes</a> meta-arguments can be used to prevent accidental data loss.
{% endhint %}

## Coder apps <a href="#coder-apps" id="coder-apps"></a>

Additional IDEs, documentation, or services can be associated to your workspace using the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/app" target="_blank">`coder_app`</a> resource.

<img src="https://coder.com/docs/images/admin/templates/coder-apps-ui.png" alt="Coder Apps in the dashboard" height="1156" width="2558">

Note that some apps are associated to the agent by default as <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#nested-schema-for-display_apps" target="_blank">`display_apps`</a> and can be hidden directly in the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent" target="_blank">`coder_agent`</a> resource. You can arrange the display orientation of Coder apps in your template using [resource ordering](ui-resource-ordering.md).

### Coder app examples <a href="#coder-app-examples" id="coder-app-examples"></a>

You can use these examples to add new Coder apps:

{% tabs %}
{% tab title="code-server" %}
```
resource "coder_app" "code-server" {
  agent_id     = coder_agent.main.id
  slug         = "code-server"
  display_name = "code-server"
  url          = "http://localhost:13337/?folder=/home/${local.username}"
  icon         = "/icon/code.svg"
  subdomain    = false
  share        = "owner"
}
```
{% endtab %}

{% tab title="Filebrowser" %}
```
resource "coder_app" "filebrowser" {
  agent_id     = coder_agent.main.id
  display_name = "file browser"
  slug         = "filebrowser"
  url          = "http://localhost:13339"
  icon         = "/icon/database.svg"
  subdomain    = true
  share        = "owner"
}
```
{% endtab %}

{% tab title="Zed" %}
```
resource "coder_app" "zed" {
    agent_id = coder_agent.main.id
    slug          = "slug"
    display_name  = "Zed"
    external = true
    url      = "zed://ssh/coder.${data.coder_workspace.me.name}"
    icon     = "/icon/zed.svg"
}
```
{% endtab %}
{% endtabs %}

Visit our <a href="https://registry.coder.com/modules" target="_blank">module registry</a> for additional Coder apps from the team and our open source software (OSS) community.

### Session tokens in external app links <a href="#session-tokens-in-external-app-links" id="session-tokens-in-external-app-links"></a>

An external app's `url` can include the `$SESSION_TOKEN` placeholder so a desktop IDE can sign in to Coder. The dashboard and `coder open app` replace the placeholder with the user's session token only when all of these are true:

* The link opens a Coder IDE extension, such as `vscode://coder.coder-remote/open` or `jetbrains://gateway/com.coder.toolbox`.
* The link's `url` parameter is this deployment's URL, with no path.
* The placeholder is the whole value of the link's `token` parameter.

When a link with the placeholder doesn't meet these conditions, Coder doesn't add a token. `coder open app` prints the link with a warning instead of opening it. The dashboard shows the app as disabled, except for `http` and `https` links, which open with the placeholder left in place. Links without the placeholder open as written. Dev container apps never receive a session token. Refer to [Customizing dev containers](/broken/pages/4609a527132df078a6926e1d98ac54a811f9b04b) for details.

## Environment variables <a href="#environment-variables" id="environment-variables"></a>

Use the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/env" target="_blank">`coder_env`</a> resource to inject environment variables into workspace agents. Multiple resources can target the same variable using [merge strategies](environment-variables.md) like `append` and `prepend`, which is useful for building up `PATH`-style variables across modules.

See [Environment variables](environment-variables.md) for details.

## Run scripts on workspace lifecycle events <a href="#run-scripts-on-workspace-lifecycle-events" id="run-scripts-on-workspace-lifecycle-events"></a>

The <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/script" target="_blank">`coder_script`</a> resource runs scripts during workspace lifecycle events like startup, stop, or on a scheduled basis. It provides more control than the `startup_script` field in `coder_agent`.

### When to use coder\_script <a href="#when-to-use-coder_script" id="when-to-use-coder_script"></a>

* **Initialization tasks**: Install dependencies, clone repositories, configure services
* **Cleanup tasks**: Stop services gracefully on workspace stop
* **Scheduled maintenance**: Run periodic tasks via cron schedules
* **Blocking startup**: Wait for critical services before allowing user login

### Basic example <a href="#basic-example" id="basic-example"></a>

```
resource "coder_script" "install_dependencies" {
  agent_id           = coder_agent.main.id
  display_name       = "Install Dependencies"
  icon               = "/icon/terminal.svg"
  script             = <<-EOF
    #!/bin/sh
    set -e
    apt-get update
    apt-get install -y git curl
  EOF
  run_on_start       = true
  start_blocks_login = true
}
```

### Key features <a href="#key-features" id="key-features"></a>

* **Lifecycle control**: Run on start (`run_on_start`), stop (`run_on_stop`), or cron schedule (`cron`)
* **Login blocking**: Use `start_blocks_login = true` to make sure critical setup completes before user access
* **Timeouts**: Configure `timeout` for long-running scripts
* **Custom icons**: Display meaningful icons with the `icon` parameter
* **Log capture**: Script output is automatically captured and visible in the workspace UI

### Advanced patterns <a href="#advanced-patterns" id="advanced-patterns"></a>

Many <a href="https://registry.coder.com/modules" target="_blank">Coder modules</a> use `coder_script` internally. For example:

* <a href="https://registry.coder.com/modules/coder/git-clone" target="_blank">`git-clone`</a>: Clones repositories on startup
* <a href="https://registry.coder.com/modules/coder/dotfiles" target="_blank">`dotfiles`</a>: Applies user dotfiles
* <a href="https://registry.coder.com/modules/coder/code-server" target="_blank">`code-server`</a>: Installs and configures code-server (VS Code in the browser)

You can also reference external script files:

```
resource "coder_script" "init_docker" {
  agent_id     = coder_agent.main.id
  display_name = "Initialize Docker"
  script       = file("${path.module}/scripts/init-docker.sh")
  run_on_start = true
}
```

See the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/script" target="_blank">Coder Terraform provider documentation</a> for complete reference.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/extending-templates/index.md" target="_blank">Edit on GitHub</a>
