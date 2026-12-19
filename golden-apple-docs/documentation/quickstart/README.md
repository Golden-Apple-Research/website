# Quickstart

<details>

<summary>On this page</summary>



</details>

Follow this guide to get your first Coder development environment running in under 10 minutes. This guide covers the essential concepts and shows you how to create your first workspace and open it in your preferred editor. This workspace includes a basic set of tools to edit most code bases.

## What you'll do <a href="#what-youll-do" id="what-youll-do"></a>

In this quickstart, you'll:

* Check mark Install the Coder control plane.
* Check mark Create a **template** (blueprint for dev environments).
* Check mark Launch a **workspace** (your actual dev environment).
* Check mark Connect from your favorite IDE.

## A 30-second metaphor for Coder <a href="#a-30-second-metaphor-for-coder" id="a-30-second-metaphor-for-coder"></a>

Before diving in, the following table breaks down the core concepts that power Coder, explained through a cooking analogy:

| Component      | What It Is                                                                           | Real-World Analogy             |
| -------------- | ------------------------------------------------------------------------------------ | ------------------------------ |
| **You**        | The engineer/developer/builder working                                               | The head chef cooking the meal |
| **Templates**  | A Terraform blueprint that defines your dev environment (OS, tools, resources)       | Recipe for a meal              |
| **Workspaces** | The actual running environment created from the template                             | The cooked meal                |
| **Users**      | A developer who launches the workspace from a template and does their work inside it | The people eating the meal     |

**Putting it Together:** Coder separates who _defines_ environments from who _uses_ them. Admins create and manage Templates, the recipes, while developers use those Templates to launch Workspaces, the meals.

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* A machine with 2+ CPU cores and 4 GB+ RAM (ideally a separate machine or VM, not your primary dev machine)
* Familiarity with running commands in the terminal
* 10 minutes of your time

### Why a separate machine?

{% hint style="success" %}
If you use a coding agent like Claude Code, the <a href="https://github.com/coder/skills" target="_blank">coder/skills</a> `setup` skill can train the coding agent on the following steps (install a container runtime, install Coder, create your first template, and launch a workspace).
{% endhint %}

## Install a container runtime <a href="#step-1-install-a-container-runtime" id="step-1-install-a-container-runtime"></a>

Coder needs a Docker-compatible container runtime running on the host, such as <a href="https://colima.run/" target="_blank">Colima</a>, <a href="https://rancherdesktop.io/" target="_blank">Rancher Desktop</a>, <a href="https://podman.io/" target="_blank">Podman</a>, or <a href="https://www.docker.com/products/docker-desktop/" target="_blank">Docker Desktop</a>. If you already have one installed and running, skip ahead to [Step 2](./#step-2-install-and-start-coder). Otherwise, follow the steps below to install a free runtime quickly on your platform.

{% tabs %}
{% tab title="Linux" %}
1.  Install Docker Engine:

    ```
    curl -sSL https://get.docker.com | sh
    ```

    For more details, visit <a href="https://docs.docker.com/desktop/install/linux-install/" target="_blank">Docker's docs on installing Docker on Linux</a>.
2.  Assign your user to the Docker group:

    ```
    sudo usermod -aG docker $USER
    ```
3.  Run `newgrp` to activate the groups changes:

    ```
    newgrp docker
    ```

    You might need to log out of and back into your machine or restart your machine for changes to take effect.
4.  Launch the Docker daemon:

    ```
    sudo systemctl start docker
    ```
{% endtab %}

{% tab title="macOS" %}
<a href="https://colima.run/" target="_blank">Colima</a> is a free, lightweight container runtime that provides the Docker daemon on macOS without the overhead of Docker Desktop.

1.  Install Colima and the Docker CLI with <a href="https://brew.sh/" target="_blank">Homebrew</a>:

    ```
    brew install colima docker
    ```
2.  Start Colima to launch the Docker daemon:

    ```
    colima start
    ```
3.  Point `DOCKER_HOST` at the Colima socket so Coder can reach the daemon:

    ```
    export DOCKER_HOST="unix://${HOME}/.colima/default/docker.sock"
    ```

    Colima exposes its Docker socket at `~/.colima/default/docker.sock`, not `/var/run/docker.sock`, so Coder needs `DOCKER_HOST` to find it. Set it in the same terminal where you'll run `coder server` in the next step. To persist it across new terminals and restarts, add the `export` line to your shell's startup file, such as `~/.zshrc`, `~/.bashrc`, or `~/.config/fish/config.fish`.
{% endtab %}

{% tab title="Windows" %}
If you plan to use the built-in PostgreSQL database, make sure that the <a href="https://learn.microsoft.com/en-US/cpp/windows/latest-supported-vc-redist#latest-microsoft-visual-c-redistributable-version" target="_blank">Visual C++ Runtime</a> is installed.

<a href="https://podman-desktop.io/" target="_blank">Podman Desktop</a> is a free graphical user interface (GUI) for the Podman container runtime. Its onboarding installs and configures the required Windows Subsystem for Linux (WSL2) or Hyper-V layer if it isn't already enabled.

1. Download and install <a href="https://podman-desktop.io/downloads" target="_blank">Podman Desktop</a>.
2. Follow the onboarding to configure Podman.
3.  If you configured Podman to use WSL2, upgrade WSL2 to version 2.5.1 or later, or create a `.wslconfig` file.

    WSL2 version 2.5.1 and later use <a href="https://wikipedia.org/wiki/Cgroups" target="_blank">cgroups</a> v2 by default. Create the `.wslconfig` file in the `%USERPROFILE%` directory with the following contents:

    ```
    [wsl2]
    kernelCommandLine=cgroup_no_v1=all
    ```

    This is not required for Podman with Hyper-V.
4.  Open Podman Desktop and complete the onboarding to create and start a Podman machine.

    Podman Desktop enables Docker socket compatibility by default, so tools that expect the Docker daemon work without additional configuration.
{% endtab %}
{% endtabs %}

## Install and start Coder <a href="#step-2-install-and-start-coder" id="step-2-install-and-start-coder"></a>

Install the `coder` CLI to get started:

{% tabs %}
{% tab title="Linux" %}
1.  Install Coder:

    ```
    curl -fsSL https://coder.com/install.sh | sh
    ```

    * For standalone binaries, system packages, or other alternate installation methods, visit the <a href="https://coder.com/downloads" target="_blank">Coder downloads page</a>.
2.  Start Coder:

    ```
    coder server
    ```
{% endtab %}

{% tab title="macOS" %}
1.  Install Coder:

    ```
    curl -fsSL https://coder.com/install.sh | sh
    ```

    * For standalone binaries, system packages, or other alternate installation methods, visit the <a href="https://coder.com/downloads" target="_blank">Coder downloads page</a>.
2.  Start Coder:

    ```
    coder server
    ```
{% endtab %}

{% tab title="Windows" %}
If you plan to use the built-in PostgreSQL database, make sure that the <a href="https://learn.microsoft.com/en-US/cpp/windows/latest-supported-vc-redist#latest-microsoft-visual-c-redistributable-version" target="_blank">Visual C++ Runtime</a> is installed.

1.  Use the <a href="https://learn.microsoft.com/en-us/windows/package-manager/winget/#use-winget" target="_blank">`winget`</a> package manager to install Coder:

    ```
    winget install Coder.Coder
    ```
2.  Start Coder:

    ```
    coder server
    ```
{% endtab %}
{% endtabs %}

Coder will attempt to open the setup page in your browser. If it doesn't open automatically, go to <a href="http://localhost:3000/" target="_blank">http://localhost:3000</a>.

* If you get a browser warning similar to `Secure Site Not Available`, you can ignore the warning and continue to the setup page.

If your control plane is on a network or cloud device, or you are having trouble viewing the page, locate the web UI URL in Coder logs in your terminal. It looks like `https://<CUSTOM-STRING>.<TUNNEL>.try.coder.app`. It's one of the first lines of output, so you might have to scroll up to find it.

The setup page asks for a setup token, whichever URL you use. Copy it from the line that starts with `Setup token:` in the same output.

This section includes some of the quicker ways to install Coder. For more detailed options, visit the [Install](../install-coder-in-your-infrastructure/) page.

## Initial setup <a href="#step-3-initial-setup" id="step-3-initial-setup"></a>

1.  Create your admin account:

    * Setup token: Copy it from the line that starts with `Setup token:` in the `coder server` output.
    * Email: `your.email@example.com`
    * Password: Choose a strong password.

    Coder automatically grants admin permissions to the first user. To sign in with GitHub later, create the account with your GitHub account's primary email. After setup, switch the account to GitHub sign-in under **Account** > **Security**.

    <img src="https://coder.com/docs/images/screenshots/welcome-create-admin-user.png" alt="Welcome to Coder - Create admin user" height="512" width="896">

## Create your first template and workspace <a href="#step-4-create-your-first-template-and-workspace" id="step-4-create-your-first-template-and-workspace"></a>

{% hint style="success" %}
If you use an AI coding assistant, the <a href="https://github.com/coder/registry/blob/main/.agents/skills/coder-templates/SKILL.md" target="_blank">coder-templates</a> agent skill can guide you through creating and customizing templates with best practices built-in.
{% endhint %}

Templates define what's in your development environment. The template builder guides you through creating one without writing any Terraform.

1. Coder opens the template builder after initial setup. To open it again later, select **Templates** > **New Template**.
2.  Select the **Docker** base template from the list.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>This template requires Docker to be running in the background, so make sure Docker is running.</p></div>
3.  Skip or configure any base template parameters, then select modules to add IDEs and tools.

    For example, add **code-server** to get VS Code in the browser. You can skip module selection for now and add modules later.
4. On the final step, name your template:
   * **Name**: `my-docker-template`
   * **Display name** and **Description**: fill in as you like.
5.  Select **Create template**. Coder composes and validates the Terraform configuration, then creates your template.

    <img src="https://coder.com/docs/images/templatebuilder_01_bases.png" alt="Template builder base selection step" height="1248" width="2574">

**What just happened?** The template builder selected a base infrastructure template, composed it with any modules you chose, and generated a valid Terraform configuration. Coder validated the configuration server-side, then created a reusable template in your organization's template list. You and any teammates in the same organization can now create workspaces from it.

### What happens under the hood?

Now it's time to launch a workspace.

## Launch your workspace <a href="#step-5-launch-your-workspace" id="step-5-launch-your-workspace"></a>

1. After the template is ready, select **+ Create workspace**.
2.  Give the workspace a name.

    If you need a suggestion, you can select the automatically generated name next to the **Need a suggestion?** label.
3.  If the template has any [parameters](../templates/extend-templates/parameters/), fill them in.

    Parameters vary by template and the modules you selected in the builder.
4. Select **Create workspace**.

After a short wait (10-15 seconds on most modern computers), Coder will start your new workspace:

_Workspace is running_

## Connect your IDE <a href="#step-6-connect-your-ide" id="step-6-connect-your-ide"></a>

Each button in the workspace view is a different **agent app**. The buttons in the UI reflect the modules you added in the template builder (such as code-server, Claude Code, or any of the JetBrains editors). Select your preferred IDE from the list of agent apps.

This guide uses **VS Code Desktop**, which opens the workspace in the VS Code installed on your local machine, using the Coder extension. To stay in the browser instead, select the browser-based VS Code option. The remaining steps are similar for other IDEs and editors.

After VS Code loads the remote environment, you can select **Open Folder** to explore directories in the Docker container or work on something new.

<img src="https://coder.com/docs/images/screenshots/change-directory-vscode.png" alt="Changing directories in VS Code" height="344" width="1202">

If you didn't clone an existing Git repository when you created your workspace, you can clone it manually if you want:

1.  Select **Clone Repository** and enter the repository URL.

    For example, to clone the Coder repo, enter `https://github.com/coder/coder.git`.

    Learn more about how to find the repository URL in the <a href="https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository" target="_blank">GitHub documentation</a>.
2.  Choose the folder to which VS Code should clone the repo.

    It will be in its own directory within this folder.

    Note that you cannot create a new parent directory in this step.
3. After VS Code completes the clone, select **Open** to open the directory.
4. You are now using VS Code in your Coder environment!

## What's next? <a href="#whats-next" id="whats-next"></a>

You now have:

* A control plane running locally.
* A template defining your environment.
* A workspace running that environment.
* IDE access to code remotely.

Pick the goal that matches what you want to do next. Each path starts from the deployment you just built.

### Hand a task to a coding agent <a href="#hand-a-task-to-a-coding-agent" id="hand-a-task-to-a-coding-agent"></a>

[Coder Agents](../coder-agents/) is a chat interface where you first describe the work you want performed, and then an agent provisions a workspace from your templates and does it. Community deployments can run up to five agents at a time at no cost, so you can try Coder Agents on this deployment right away. You need an API key for a [supported large language model (LLM) provider](../coder-agents/models.md). Follow [Get started with Coder Agents](../coder-agents/getting-started.md) to configure a provider and run your first agent.

If you don't have a project in mind, ask the agent to generate something small you can check in a few minutes, such as a command-line to-do app in the language you picked for your workspace, or a README for a repository you cloned.

### Make the workspace fit how you work <a href="#make-the-workspace-fit-how-you-work" id="make-the-workspace-fit-how-you-work"></a>

The Quickstart template is a starting point. [Customize your template](customize-your-template/) walks you through adding a language, installing your own command-line tools, and cloning private repositories. Each task takes about 10 minutes.

To carry your shell and editor settings into every workspace without editing the template, use [dotfiles](../user-guides/dotfiles.md).

### Bring in your team <a href="#bring-in-your-team" id="bring-in-your-team"></a>

Coder is built for shared, remote infrastructure. When you're ready for other people to use it:

1. Install the control plane on a separate machine by following the [Install guide](../install-coder-in-your-infrastructure/).
2. [Create users](../administration/users/#create-a-user) for your teammates, or connect a single sign-on (SSO) provider.
3.  Have each teammate launch their own workspace from your template.

    Everyone in the organization can use the template by default. Refer to [Workspace management](../user-guides/manage-workspaces.md).

## Learn more <a href="#learn-more" id="learn-more"></a>

* [Monitor your Coder deployment](../administration/monitor-coder/)
* <a href="https://registry.coder.com/" target="_blank">Browse the Coder Registry</a> for templates and modules you can add to your own deployment.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Cannot connect to the Docker daemon <a href="#cannot-connect-to-the-docker-daemon" id="cannot-connect-to-the-docker-daemon"></a>

When creating a workspace from a Docker template, you might see an error like:

```
Error: Error pinging Docker server: Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?
```

This usually means a container runtime is either not installed or not running on the machine where Coder is running. A runtime must be running before you create a workspace from a Docker-based template.

If the runtime is running but Coder still cannot connect, the daemon might expose its socket at a path other than `/var/run/docker.sock`. This is common with Colima on macOS and with rootless Docker on Linux. In that case, point Coder at the socket with the `DOCKER_HOST` environment variable, then restart the control plane.

{% tabs %}
{% tab title="Linux" %}
1.  Install Docker, if you haven't already:

    ```
    curl -sSL https://get.docker.com | sh
    ```
2.  Start the Docker daemon:

    ```
    sudo systemctl start docker
    ```
3.  Assign your user to the `docker` group so Coder can access the daemon without root:

    ```
    sudo usermod -aG docker $USER
    newgrp docker
    ```
4.  Confirm the group membership:

    ```
    $ groups
    docker sudo users
    ```
{% endtab %}

{% tab title="macOS" %}
1.  If Colima is not installed, install it with <a href="https://brew.sh/" target="_blank">Homebrew</a>:

    ```
    brew install colima docker
    ```
2.  Start Colima to launch the Docker daemon:

    ```
    colima start
    ```
3.  Verify that the daemon is reachable:

    ```
    docker ps
    ```
4.  If `docker ps` works but Coder still cannot connect, point `DOCKER_HOST` at the Colima socket, then restart the control plane:

    ```
    export DOCKER_HOST="unix://${HOME}/.colima/default/docker.sock"
    ```

    To persist the setting across restarts, add that `export` line to your shell's startup file, such as `~/.zshrc`, `~/.bashrc`, or `~/.config/fish/config.fish`.
{% endtab %}

{% tab title="Windows" %}
1. If Podman Desktop is not installed, <a href="https://podman-desktop.io/downloads" target="_blank">download and install it</a>.
2. Open Podman Desktop and verify that a Podman machine is running.
{% endtab %}
{% endtabs %}

### Can't start `coder server`: Address already in use <a href="#cant-start-coder-server-address-already-in-use" id="cant-start-coder-server-address-already-in-use"></a>

```
Encountered an error running "coder server", see "coder server --help" for more information
error: configure http(s): listen tcp 127.0.0.1:3000: bind: address already in use
```

Another process is already listening on port 3000. Identify and stop it, then start the control plane again.

{% tabs %}
{% tab title="Linux" %}
1.  Stop the process:

    ```
    sudo systemctl stop coder
    ```
2.  Start Coder:

    ```
    coder server
    ```
{% endtab %}

{% tab title="macOS" %}
1.  Identify the process using port 3000:

    ```
    lsof -i :3000
    ```
2.  Stop the process using the process ID (PID) from the previous command:

    ```
    kill <PID>
    ```

    If the process does not exit, force-kill it:

    ```
    kill -9 <PID>
    ```
3.  Start Coder:

    ```
    coder server
    ```
{% endtab %}

{% tab title="Windows" %}
1.  Identify the process using port 3000 in PowerShell:

    ```
    Get-NetTCPConnection -LocalPort 3000 | Select-Object OwningProcess
    ```
2.  Stop the process using the PID from the previous command:

    ```
    Stop-Process -Id <PID>
    ```
3.  Start Coder:

    ```
    coder server
    ```
{% endtab %}
{% endtabs %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/get-started/index.md" target="_blank">Edit on GitHub</a>
