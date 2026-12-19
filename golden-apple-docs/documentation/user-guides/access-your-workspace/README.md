# Access your workspace

<details>

<summary>On this page</summary>



</details>

There are many ways to connect to your workspace, the options are only limited by the template configuration.

Deployment operators can learn more about different types of workspace connections and performance in our [networking docs](../../install-coder-in-your-infrastructure/plan-your-deployment/).

You can see the primary methods of connecting to your workspace in the workspace dashboard.

<img src="../../.gitbook/assets/workspace view connection annotated.png" alt="Workspace View" height="1104" width="2468">

## Web Terminal <a href="#web-terminal" id="web-terminal"></a>

The Web Terminal is a browser-based terminal that provides instant access to your workspace's shell environment. It uses <a href="https://xtermjs.org/" target="_blank">xterm.js</a> and WebSocket technology for a responsive terminal experience with features like persistent sessions, Unicode support, and clickable URLs.

<img src="../../.gitbook/assets/terminal access.png" alt="Terminal Access" height="2106" width="2534">

Read the complete [Web Terminal documentation](web-terminal.md) for customization options, keyboard shortcuts, and troubleshooting guides.

## Install the CLI <a href="#install-the-cli" id="install-the-cli"></a>

Download the `coder` CLI for your platform from the <a href="https://coder.com/downloads" target="_blank">Coder downloads page</a>.

On macOS and Linux, you can also install the CLI from your Coder deployment. The install script downloads the CLI from your deployment, so it works in air-gapped deployments and installs the same version as your control plane.

1. In the dashboard, open your user menu.
2. Select **Install CLI**.
3.  Copy the command on the page.

    <img src="../../.gitbook/assets/install_from_deployment.png" alt="Install Coder binary from your deployment" height="1770" width="2790">
4. Run the command in your terminal.

## SSH <a href="#ssh" id="ssh"></a>

### Through the CLI <a href="#through-the-cli" id="through-the-cli"></a>

Coder will use the optimal path for an SSH connection (determined by your deployment's [networking configuration](../../install-coder-in-your-infrastructure/plan-your-deployment/)) when using the CLI:

```
coder ssh my-workspace
```

Or, you can configure plain SSH on your client below.

{% hint style="info" %}
The `coder ssh` command does not have full parity with the standard SSH command. For users who need the full functionality of SSH, use the configuration method below.
{% endhint %}

### Run remote commands with quoting <a href="#run-remote-commands-with-quoting" id="run-remote-commands-with-quoting"></a>

Arguments after `--` are joined with spaces into a single command string before being sent to the workspace agent (per <a href="https://www.rfc-editor.org/rfc/rfc4254#section-6.5" target="_blank">Request for Comments (RFC) 4254 §6.5</a>, which defines the SSH exec request as a single string). Your local shell consumes outer quotes before the CLI ever sees the arguments, so inner quoting is not preserved on the wire.

This means a common pattern from interactive shells does not behave as you might expect:

```
# Surprising: prints an empty line, NOT "ready"
coder ssh my-workspace -- bash -c 'echo ready'
```

The local shell strips the single-quotes, the CLI receives the argv `[bash, -c, echo, ready]`, and the remote agent runs `bash -c echo ready`. `echo` gets no arguments and `ready` is bound to `$0`. The same caveat applies to plain `ssh user@host -- bash -c '...'`. This is SSH protocol semantics, not a `coder ssh` limitation.

For commands that need preserved quoting, use one of these patterns:

**Heredoc via stdin** (recommended for multi-line scripts):

```
coder ssh my-workspace -- bash <<'EOF'
echo ready
EOF
```

**A single-argument script payload**:

```
coder ssh my-workspace -- /path/to/script.sh
```

**Exit-code-only probe** (when you only need to know if the command succeeded):

```
coder ssh my-workspace -- true && echo "agent is reachable"
```

### Configure SSH <a href="#configure-ssh" id="configure-ssh"></a>

Coder generates [SSH key pairs](/broken/pages/1da33199efd84a645546e07b2c8bacd2c2dd9671#ssh-keys) for each user to simplify the setup process.

1.  Use your terminal to authenticate the CLI with Coder web UI and your workspaces:

    ```
    coder login <accessURL>
    ```
2.  Access Coder via SSH:

    ```
    coder config-ssh
    ```
3.  Run `coder config-ssh --dry-run` if you'd like to see the changes that will be before you proceed:

    ```
    coder config-ssh --dry-run
    ```
4.  Confirm that you want to continue by typing **yes** and pressing enter. If successful, you'll see the following message:

    ```
    You should now be able to ssh into your workspace.
    For example, try running:

    $ ssh <workspace_name>.coder
    ```

Your workspace is now accessible via `ssh <workspace_name>.coder` (for example, `ssh myEnv.coder` if your workspace is named `myEnv`). If your workspace has more than one agent, include the agent and owner: `ssh <agent>.<workspace_name>.<owner>.coder`. The **Connect via SSH** button on the workspace page shows the exact command for each agent.

`coder` is the default hostname suffix. Your administrator can change it with [`CODER_WORKSPACE_HOSTNAME_SUFFIX`](../../reference/command-line/coder-server.md#--workspace-hostname-suffix).

{% hint style="success" %}
If you use a third-party SSH client that discovers hosts by parsing `~/.ssh/config` (such as the VS Code Remote-SSH sidebar or scripts that enumerate known hosts), run `coder config-ssh --no-wildcard` instead. This generates an individual `Host` entry for each workspace and its known agents rather than a single wildcard block, making your workspaces visible to those tools.
{% endhint %}

For a stopped workspace, Coder uses agent names from its most recent successful start. If that start is unavailable or used a different version from the workspace's current template version, Coder generates only the workspace entry.

To populate missing agent entries:

1. Start the workspace successfully.
2. Run `coder config-ssh --no-wildcard` again to add the agent entries.

## Visual Studio Code <a href="#visual-studio-code" id="visual-studio-code"></a>

You can develop in your Coder workspace remotely with <a href="https://code.visualstudio.com/download" target="_blank">VS Code</a>. We support connecting with the desktop client and VS Code in the browser with [code-server](./#code-server).

![Demo](../../.gitbook/assets/demo.gif)

Read more details on [using VS Code in your workspace](visual-studio-code.md).

## Cursor <a href="#cursor" id="cursor"></a>

<a href="https://cursor.sh/" target="_blank">Cursor</a> is an IDE built on VS Code with enhanced AI capabilities. Cursor connects using the Coder extension.

Read more about [using Cursor with your workspace](cursor.md).

## Devin Desktop <a href="#devin-desktop" id="devin-desktop"></a>

[Devin Desktop](devin-desktop.md) (formerly Windsurf, formerly Codeium) is Cognition's AI-powered code editor designed for AI-assisted development. Devin Desktop connects using the Coder extension.

## Antigravity <a href="#antigravity" id="antigravity"></a>

<a href="https://antigravity.google/" target="_blank">Antigravity</a> is Google's desktop IDE. Antigravity connects using the Coder extension.

Read more about [using Antigravity with your workspace](antigravity.md).

## Claude Desktop <a href="#claude-desktop" id="claude-desktop"></a>

<a href="https://claude.com/download" target="_blank">Claude Desktop</a> is Anthropic's desktop app for Claude. Once the Coder CLI is installed and logged in, your running workspaces appear in Claude Desktop.

Read more about [using Claude Desktop with your workspace](claude-desktop.md).

## JetBrains IDEs <a href="#jetbrains-ides" id="jetbrains-ides"></a>

We support JetBrains IDEs using <a href="https://www.jetbrains.com/remote-development/gateway/" target="_blank">Gateway</a>. The following IDEs are supported for remote development:

* IntelliJ IDEA
* CLion
* GoLand
* PyCharm
* Rider
* RubyMine
* WebStorm

Read our [docs on JetBrains](jetbrains-ides.md) for more information on connecting your JetBrains IDEs.

## code-server <a href="#code-server" id="code-server"></a>

<a href="https://github.com/coder/code-server" target="_blank">code-server</a> is our supported method of running VS Code in the web browser. Learn more about [what makes code-server different from VS Code web](code-server.md) or visit the <a href="/broken/pages/49f18c59426fae99561197b558b858a961182189" target="_blank">documentation for code-server</a>.

<img src="../../.gitbook/assets/code server ide.png" alt="code-server in a workspace" height="739" width="1323">

## Other Web IDEs <a href="#other-web-ides" id="other-web-ides"></a>

We support a variety of other browser IDEs and tools to interact with your workspace. Each of these can be configured by your template admin using our [Web IDE guides](../../templates/extend-templates/web-ides-in-templates.md).

Supported IDEs:

* VS Code Web
* JupyterLab
* RStudio
* Airflow
* File Browser

Our <a href="https://registry.coder.com/modules" target="_blank">Module Registry</a> also hosts a variety of tools for extending the capability of your workspace. If you have a request for a new IDE or tool, file an issue in our <a href="https://github.com/coder/registry/issues" target="_blank">Modules repo</a>.

## Coder Desktop <a href="#coder-desktop" id="coder-desktop"></a>

[Coder Desktop](../coder-desktop/) is a native application that provides seamless access to your workspaces via a virtual private network (VPN) tunnel. With Coder Desktop, you get:

* **Automatic port forwarding**: All workspace ports are available at `workspace-name.coder:PORT` with no manual setup
* **SSH access**: Connect with `ssh workspace-name.coder` using any SSH client, or `ssh agent-name.workspace-name.owner.coder` for workspaces with more than one agent.
* **File sync**: Bidirectional file synchronization between local and remote directories

Coder Desktop is the recommended way to access workspace services for developers who want a seamless, native experience.

## Ports and Port forwarding <a href="#ports-and-port-forwarding" id="ports-and-port-forwarding"></a>

You can manage listening ports on your workspace page through the listening ports window in the dashboard. These ports are often used to run internal services or preview environments.

{% hint style="success" %}
For automatic access to all ports without manual configuration, use [Coder Desktop](../coder-desktop/).
{% endhint %}

You can also [share ports](workspace-ports.md#share-ports) with other users, or [port-forward](workspace-ports.md#the-coder-port-forward-command) through the CLI with `coder port-forward`. Read more in the [docs on workspace ports](workspace-ports.md).

<img src="https://coder.com/docs/images/networking/listeningports.png" alt="Open Ports window" height="734" width="1072">

## Remote Desktops <a href="#remote-desktops" id="remote-desktops"></a>

Coder also supports connecting with a Remote Desktop Protocol (RDP) solution, see our [RDP guide](remote-desktops.md) for details.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-access/index.md" target="_blank">Edit on GitHub</a>
