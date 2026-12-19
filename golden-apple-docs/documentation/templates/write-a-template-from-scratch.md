# Write a template from scratch

<details>

<summary>On this page</summary>



</details>

{% hint style="success" %}
If you want to create a template without writing Terraform, use the [template builder](creating-templates.md#template-builder) instead. The builder guides you through selecting base infrastructure and adding modules through a visual interface.
{% endhint %}

A template is a common configuration that you use to deploy workspaces.

This tutorial teaches you how to create a template that provisions a workspace as a Docker container with Ubuntu.

## Before you start <a href="#before-you-start" id="before-you-start"></a>

You'll need a computer or cloud computing instance with both <a href="https://docs.docker.com/get-docker/" target="_blank">Docker</a> and [Coder](../install-coder-in-your-infrastructure/) installed on it.

## What's in a template <a href="#whats-in-a-template" id="whats-in-a-template"></a>

The main part of a Coder template is a <a href="https://terraform.io/" target="_blank">Terraform</a> `tf` file. A Coder template often has other files to configure the other resources that the template needs. In this tour you'll also create a `Dockerfile`.

Coder can provision all Terraform modules, resources, and properties. The Coder server essentially runs a `terraform apply` every time a workspace is created, started, or stopped.

{% hint style="success" %}
Haven't written Terraform before? Visit HashiCorp's <a href="https://developer.hashicorp.com/terraform/tutorials" target="_blank">Getting Started Guides</a>.
{% endhint %}

Here's a simplified diagram that shows the main parts of the template we'll create:

<img src="https://coder.com/docs/images/templates/template-architecture.png" alt="Template architecture" height="533" width="888">

## Create template files <a href="#id-1-create-template-files" id="id-1-create-template-files"></a>

On your local computer, create a directory for your template and create the `Dockerfile`. You will upload the files to your Coder instance later.

```
mkdir -p template-tour/build && cd $_
```

Enter content into a `Dockerfile` that starts with the <a href="https://hub.docker.com/_/ubuntu/" target="_blank">official Ubuntu image</a>. In your editor, enter and save the following text in `Dockerfile` then exit the editor:

```
FROM ubuntu

RUN apt-get update \
    && apt-get install -y \
    sudo \
    curl \
    && rm -rf /var/lib/apt/lists/*

ARG USER=coder
RUN useradd --groups sudo --no-create-home --shell /bin/bash ${USER} \
    && echo "${USER} ALL=(ALL) NOPASSWD:ALL" >/etc/sudoers.d/${USER} \
    && chmod 0440 /etc/sudoers.d/${USER}
USER ${USER}
WORKDIR /home/${USER}
```

`Dockerfile` adds a few things to the parent `ubuntu` image, which your template needs later:

* It installs the `sudo` and `curl` packages.
* It adds a `coder` user, including a home directory.

## Set up template providers <a href="#id-2-set-up-template-providers" id="id-2-set-up-template-providers"></a>

Edit the Terraform `main.tf` file to provision the workspace's resources.

Start by setting up the providers. At a minimum, we need the `coder` provider. For this template, we also need the `docker` provider:

```
terraform {
  required_providers {
    coder = {
      source  = "coder/coder"
    }
    docker = {
      source  = "kreuzwerker/docker"
    }
  }
}

locals {
  username = data.coder_workspace_owner.me.name
}

data "coder_provisioner" "me" {
}

provider "docker" {
}

provider "coder" {
}

data "coder_workspace" "me" {
}

data "coder_workspace_owner" "me" {
}
```

Notice that the `provider` blocks for `coder` and `docker` are empty. In a more practical template, you would add arguments to these blocks to configure the providers, if needed.

The <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/data-sources/workspace" target="_blank">`coder_workspace`</a> data source provides details about the state of a workspace, such as its name, owner, and so on. The data source also lets us know when a workspace is being started or stopped. We'll use this information in later steps to:

* Set some environment variables based on the workspace owner.
* Manage ephemeral and persistent storage.

## coder\_agent <a href="#id-3-coder_agent" id="id-3-coder_agent"></a>

All templates need to create and run a <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent" target="_blank">Coder agent</a>. This lets developers connect to their workspaces. The `coder_agent` resource runs inside the compute aspect of your workspace, typically a VM or container. In our case, it will run in Docker.

You do not need to have any open ports on the compute aspect, but the agent needs `curl` access to the control plane.

Add this snippet after the last closing `}` in `main.tf` to create the agent:

```
resource "coder_agent" "main" {
  arch                   = data.coder_provisioner.me.arch
  os                     = "linux"
  startup_script         = <<-EOT
    set -e

    # install and start code-server
    curl -fsSL https://code-server.dev/install.sh | sh -s -- --method=standalone --prefix=/tmp/code-server
    /tmp/code-server/bin/code-server --auth none --port 13337 >/tmp/code-server.log 2>&1 &
  EOT

  env = {
    GIT_AUTHOR_NAME     = coalesce(data.coder_workspace_owner.me.full_name, data.coder_workspace_owner.me.name)
    GIT_AUTHOR_EMAIL    = "${data.coder_workspace_owner.me.email}"
    GIT_COMMITTER_NAME  = coalesce(data.coder_workspace_owner.me.full_name, data.coder_workspace_owner.me.name)
    GIT_COMMITTER_EMAIL = "${data.coder_workspace_owner.me.email}"
  }

  metadata {
    display_name = "CPU Usage"
    key          = "0_cpu_usage"
    script       = "coder stat cpu"
    interval     = 10
    timeout      = 1
  }

  metadata {
    display_name = "RAM Usage"
    key          = "1_ram_usage"
    script       = "coder stat mem"
    interval     = 10
    timeout      = 1
  }
}
```

Because Docker is running on the same machine as the control plane, there is no need to authenticate `coder_agent`. But if your `coder_agent` is running on a remote host, your template will need [authentication credentials](../administration/external-authentication.md).

This template's agent also runs a startup script, sets environment variables, and provides metadata.

* <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script" target="_blank">`startup script`</a>
  *   Installs <a href="/broken/pages/49f18c59426fae99561197b558b858a961182189" target="_blank">code-server</a>, a browser-based <a href="https://code.visualstudio.com/" target="_blank">VS Code</a> app that runs in the workspace.

      We'll give users access to code-server through `coder_app` later.
* <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#env" target="_blank">`env` block</a>
  *   Sets environments variables for the workspace.

      We use the data source from `coder_workspace` to set the environment variables based on the workspace's owner. This way, the owner can make git commits immediately without any manual configuration.
* [`metadata`](extend-templates/agent-metadata.md) blocks
  *   Your template can use metadata to show information to the workspace owner Coder displays this metadata in the Coder dashboard.

      Our template has `metadata` blocks for CPU and RAM usage.

## coder\_app <a href="#id-4-coder_app" id="id-4-coder_app"></a>

A <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/app" target="_blank">`coder_app`</a> resource lets a developer use an app from the workspace's Coder dashboard.

<img src="https://coder.com/docs/images/templates/workspace-apps.png" alt="Apps in a Coder workspace" height="563" width="672">

This is commonly used for [web IDEs](../user-guides/access-your-workspace/web-ides.md) such as <a href="/broken/pages/49f18c59426fae99561197b558b858a961182189" target="_blank">code-server</a>, RStudio, and JupyterLab.

We installed code-server in the `startup_script` argument. To add code-server to the workspace, make it available in the workspace with a `coder_app` resource. See [web IDEs](../user-guides/access-your-workspace/web-ides.md) for more examples:

```
resource "coder_app" "code-server" {
  agent_id     = coder_agent.main.id
  slug         = "code-server"
  display_name = "code-server"
  url          = "http://localhost:13337/?folder=/home/${local.username}"
  icon         = "/icon/code.svg"
  subdomain    = false
  share        = "owner"

  healthcheck {
    url       = "http://localhost:13337/healthz"
    interval  = 5
    threshold = 6
  }
}
```

You can also use a `coder_app` resource to link to external apps, such as links to wikis or cloud consoles:

```
resource "coder_app" "coder-server-doc" {
  agent_id     = coder_agent.main.id
  icon         = "/emojis/1f4dd.png"
  slug         = "getting-started"
  url          = "https://coder.com/docs/code-server"
  external     = true
}
```

## Persistent and ephemeral resources <a href="#id-5-persistent-and-ephemeral-resources" id="id-5-persistent-and-ephemeral-resources"></a>

Managing the lifecycle of template resources is important. We want to make sure that workspaces use computing, storage, and other services efficiently.

We want our workspace's home directory to persist after the workspace is stopped so that a developer can continue their work when they start the workspace again.

We do this in 2 parts:

* Our `docker_volume` resource uses the `lifecycle` block with the `ignore_changes = all` argument to prevent accidental deletions.
* To prevent Terraform from destroying persistent Docker volumes in case of a workspace name change, we use an immutable parameter, like `data.coder_workspace.me.id`.

Later, we use the Terraform <a href="https://developer.hashicorp.com/terraform/language/meta-arguments/count" target="_blank">count</a> meta-argument to make sure that our Docker container is ephemeral.

```
resource "docker_volume" "home_volume" {
  name = "coder-${data.coder_workspace.me.id}-home"
  # Protect the volume from being deleted due to changes in attributes.
  lifecycle {
    ignore_changes = all
  }
}
```

For details, see [Resource persistence](extend-templates/resource-persistence.md).

## Set up the Docker container <a href="#id-6-set-up-the-docker-container" id="id-6-set-up-the-docker-container"></a>

To set up our Docker container, our template has a `docker_image` resource that uses `build/Dockerfile`, which we created earlier:

```
resource "docker_image" "main" {
  name = "coder-${data.coder_workspace.me.id}"
  build {
    context = "./build"
    build_args = {
      USER = local.username
    }
  }
  triggers = {
    dir_sha1 = sha1(join("", [for f in fileset(path.module, "build/*") : filesha1(f)]))
  }
}
```

Our `docker_container` resource uses `coder_workspace` `start_count` to start and stop the Docker container:

```
resource "docker_container" "workspace" {
  count = data.coder_workspace.me.start_count
  image = docker_image.main.name
  # Uses lower() to avoid Docker restriction on container names.
  name = "coder-${data.coder_workspace_owner.me.name}-${lower(data.coder_workspace.me.name)}"
  # Hostname makes the shell more user friendly: coder@my-workspace:~$
  hostname = data.coder_workspace.me.name
  # Use the docker gateway if the access URL is 127.0.0.1
  entrypoint = ["sh", "-c", replace(coder_agent.main.init_script, "/localhost|127\\.0\\.0\\.1/", "host.docker.internal")]
  env = [
    "CODER_AGENT_TOKEN=${coder_agent.main.token}",
  ]
  host {
    host = "host.docker.internal"
    ip   = "host-gateway"
  }
  volumes {
    container_path = "/home/${local.username}"
    volume_name    = docker_volume.home_volume.name
    read_only      = false
  }
}
```

## Create the template in Coder <a href="#id-7-create-the-template-in-coder" id="id-7-create-the-template-in-coder"></a>

Save `main.tf` and exit the editor.

Now that we've created the files for our template, we can add them to our Coder deployment.

We can do this with the Coder CLI or the Coder dashboard. In this example, we'll use the Coder CLI.

1.  Log in to your Coder deployment from the CLI. This is where you need the URL for your deployment:

    ```
    $ coder login https://coder.example.com
    Attempting to authenticate with config URL: 'https://coder.example.com'
    Open the following in your browser:

        https://coder.example.com/cli-auth

    > Paste your token here:
    ```
2.  In your web browser, enter your credentials:

    <img src="https://coder.com/docs/images/screenshots/coder-login.png" alt="Log in to your Coder deployment" height="512" width="896">
3.  Copy the session token to the clipboard:

    <img src="https://coder.com/docs/images/templates/coder-session-token.png" alt="Copy session token" height="342" width="469">
4.  Paste it into the CLI:

    ```
    > Welcome to Coder, marc! You're authenticated.
    $
    ```

### Add the template files to Coder <a href="#add-the-template-files-to-coder" id="add-the-template-files-to-coder"></a>

Add your template files to your Coder deployment. You can upload the template through the CLI, or through the Coder dashboard:

{% tabs %}
{% tab title="CLI" %}
1.  Run `coder templates push` from the directory with your template files:

    ```
    $ pwd
    /home/docs/template-tour
    $ coder templates push
    > Upload "."? (yes/no) yes
    ```
2.  The Coder CLI tool gives progress information then prompts you to confirm:

    ```
    > Confirm create? (yes/no) yes

    The template-tour template has been created! Developers can provision a workspace with this template using:

    coder create --template="template-tour" [workspace name]
    ```
3. In your web browser, log in to your Coder dashboard, select **Templates**.
4.  Once the upload completes, select **Templates** from the top to deploy it to a new workspace.

    <img src="https://coder.com/docs/images/templates/template-tour.png" alt="Your new template, ready to use" height="557" width="1365">
{% endtab %}

{% tab title="Dashboard" %}
1. Create a `.zip` of the template files.
   * On Mac or Windows, highlight the files and then right click. A "compress" option is available through the right-click context menu.
   *   To zip the files through the command line, run this from the `template-tour` directory:

       ```
       zip -r templates.zip main.tf build
       ```
2. Select **Templates** from the top of the Coder dashboard, then **Create template**.
3.  Select **Upload template**:

    <img src="https://coder.com/docs/images/templates/upload-create-your-first-template.png" alt="Upload your first template" height="483" width="886">
4.  Drag the `.zip` file into the **Upload template** section and fill out the details, then select **Create template**.

    <img src="https://coder.com/docs/images/templates/upload-create-template-form.png" alt="Upload the template files" height="751" width="846">
5.  Once the upload completes, select **Templates** from the top to deploy it to a new workspace.

    <img src="https://coder.com/docs/images/templates/template-tour.png" alt="Your new template, ready to use" height="557" width="1365">
{% endtab %}
{% endtabs %}

### Next steps <a href="#next-steps" id="next-steps"></a>

* [Setting up templates](./)
* [Customizing templates](extend-templates/)
* [Troubleshooting template](troubleshoot-templates.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/template-from-scratch.md" target="_blank">Edit on GitHub</a>
