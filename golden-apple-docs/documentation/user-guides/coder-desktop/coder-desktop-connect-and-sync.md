# Coder Desktop Connect and Sync

<details open>

<summary>On this page</summary>



</details>

Use Coder Desktop to work on your workspaces and files as though they're on your local area network (LAN).

{% hint style="info" %}
Coder Desktop requires a Coder deployment running <a href="https://github.com/coder/coder/releases/tag/v2.20.0" target="_blank">v2.20.0</a> or later.
{% endhint %}

## Coder Connect <a href="#coder-connect" id="coder-connect"></a>

While active, Coder Connect will list the workspaces you own and will configure your system to connect to them over private IPv6 addresses and custom hostnames ending in `.coder`.

<img src="https://coder.com/docs/images/user-guides/desktop/coder-desktop-workspaces.png" alt="Coder Desktop list of workspaces" height="526" width="788">

To copy the `.coder` hostname of a workspace agent, select the copy icon beside it.

You can also connect to the SSH server in your workspace using any SSH client, such as OpenSSH or PuTTY:

```
ssh your-workspace.coder
```

### Automatic port forwarding <a href="#automatic-port-forwarding" id="automatic-port-forwarding"></a>

Any services listening on ports in your workspace are automatically available on the same hostname, with no manual port forwarding required. For example, you can access a web server on port `8080` by visiting `http://your-workspace.coder:8080` in your browser.

This works for all Transmission Control Protocol (TCP) ports. Start a service in your workspace and access it immediately from your local machine at `http://your-workspace.coder:PORT`.

For other port forwarding methods (CLI, dashboard, SSH), see [Workspace Ports](../access-your-workspace/workspace-ports.md).

{% hint style="info" %}
For Coder versions v2.21.3 and earlier: the Coder IDE extensions for VSCode and JetBrains create their own tunnel and do not utilize the Coder Connect tunnel to connect to workspaces.
{% endhint %}

### Ping your workspace <a href="#ping-your-workspace" id="ping-your-workspace"></a>

{% tabs %}
{% tab title="macOS" %}
Use `ping6` in your terminal to verify the connection to your workspace:

```
ping6 -c 5 your-workspace.coder
```
{% endtab %}

{% tab title="Windows" %}
Use `ping` in a Command Prompt or PowerShell terminal to verify the connection to your workspace:

```
ping -n 5 your-workspace.coder
```
{% endtab %}
{% endtabs %}

## Sync a local directory with your workspace <a href="#sync-a-local-directory-with-your-workspace" id="sync-a-local-directory-with-your-workspace"></a>

Coder Desktop file sync provides bidirectional synchronization between a local directory and your workspace. You can work offline, add screenshots to documentation, or use local development tools while keeping your files in sync with your workspace.

1.  Create a new local directory.

    If you select an existing clone of your repository, Desktop will recognize it as conflicting files.
2.  In the Coder Desktop app, select **File sync**.

    <img src="https://coder.com/docs/images/user-guides/desktop/coder-desktop-file-sync.png" alt="Coder Desktop File Sync screen" height="403" width="644">
3.  Select the **+** in the corner to select the local path, workspace, and remote path, then select **Add**:

    <img src="https://coder.com/docs/images/user-guides/desktop/coder-desktop-file-sync-add.png" alt="Coder Desktop File Sync add paths" height="470" width="751">
4.  File sync clones your workspace directory to your local directory, then watches for changes:

    <img src="https://coder.com/docs/images/user-guides/desktop/coder-desktop-file-sync-watching.png" alt="Coder Desktop File Sync watching" height="470" width="751">

    For more information about the current status, hover your mouse over the status.

File sync excludes version control system directories like `.git/` from synchronization, so keep your Git-cloned repository wherever you run Git commands. This means that if you use an IDE with a built-in terminal to edit files on your remote workspace, that should be the Git clone and your local directory should be for file syncs.

{% hint style="info" %}
Coder Desktop uses `alpha` and `beta` to distinguish between the:

* Local directory: `alpha`
* Remote directory: `beta`
{% endhint %}

### File sync conflicts <a href="#file-sync-conflicts" id="file-sync-conflicts"></a>

File sync shows a `Conflicts` status when it detects conflicting files.

You can hover your mouse over the status for the list of conflicts:

<img src="https://coder.com/docs/images/user-guides/desktop/coder-desktop-file-sync-conflicts-mouseover.png" alt="Desktop file sync conflicts mouseover" height="504" width="1009">

If you encounter a synchronization conflict, delete the conflicting file that contains changes you don't want to keep.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Access web apps in a secure browser context <a href="#access-web-apps-in-a-secure-browser-context" id="access-web-apps-in-a-secure-browser-context"></a>

Some web applications require a <a href="https://developer.mozilla.org/en-US/docs/Web/Security/Secure_Contexts" target="_blank">secure context</a> to function correctly. A browser typically considers an origin secure if the connection is to `localhost`, or over `HTTPS`.

Because Coder Connect uses its own hostnames and does not provide TLS to the browser, Google Chrome and Firefox will not allow any web APIs that require a secure context. Even though the browser displays a warning about an insecure connection without `HTTPS`, the underlying tunnel is encrypted with WireGuard in the same fashion as other Coder workspace connections (for example, `coder port-forward`).

### If you require secure context web APIs, identify the workspace hostnames as secure in your browser settings.

We are planning some changes to Coder Desktop that will make accessing secure context web apps easier in future versions.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/desktop/desktop-connect-sync.md" target="_blank">Edit on GitHub</a>
