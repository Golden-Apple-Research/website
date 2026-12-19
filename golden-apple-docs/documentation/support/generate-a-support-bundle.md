# Generate a support bundle

Generate a support bundle and share workspace and deployment diagnostics with Coder support to troubleshoot issues.

<details open>

<summary>On this page</summary>



</details>

To troubleshoot a deployment or workspace issue with Coder support, you can collect a support bundle from the CLI, VS Code, or JetBrains Toolbox. A support bundle is a ZIP archive of deployment, workspace, agent, and connection diagnostics.

{% hint style="warning" %}
Review the archive before sharing it through a trusted channel. Redaction cannot guarantee that logs, settings, template source, or workspace files are free of credentials or other sensitive data.
{% endhint %}

## Bundle contents <a href="#bundle-contents" id="bundle-contents"></a>

The CLI collects deployment and connection diagnostics, plus workspace and agent details when you specify a workspace. With workspace agent version 2.35.0 or later, agent logs include up to 10 MiB of the active log plus retained rotated logs modified in the last 24 hours, capped at 100 MiB in total. Older agents return only the active log. The lookback doesn't guarantee a full 24 hours of history because rotation can remove older logs. Additional workspace files are opt-in through `--workspace-file`. IDE integrations add their own diagnostics, which aren't included by the CLI alone.

Any authenticated user can generate a bundle. Your permissions, deployment configuration, and agent connectivity determine which data is available. Users with the Owner role get the most complete bundle. Unavailable data can leave files empty or JSON values `null`.

Choose a collection method:

* [CLI](generate-a-support-bundle.md#generate-with-the-cli)
* [VS Code](generate-a-support-bundle.md#vs-code)
* [JetBrains Toolbox](generate-a-support-bundle.md#jetbrains-toolbox)

### Detailed archive contents

## Generate with the CLI <a href="#generate-with-the-cli" id="generate-with-the-cli"></a>

Use a machine on the network where you connect to your workspace so that the bundle captures that machine's connection diagnostics. Your Coder deployment must be available. A running, reachable workspace provides the most complete agent diagnostics.

1. [Install the Coder CLI](../install-coder-in-your-infrastructure/) on your local machine.
2. [Log in](/broken/pages/5f253eb09ef0470d640903e01cefa9e811053a11) to your deployment.
3.  Run the following command, replacing `owner/workspace` with your workspace's owner and name:

    ```
    coder support bundle owner/workspace
    ```
4. Review the collection notice and enter `yes` to confirm.

The CLI saves `coder-support-<timestamp>.zip` in the current directory and prints `Wrote support bundle to` followed by its path. To select an agent in a workspace with multiple agents, append its name: `coder support bundle owner/workspace agent-name`. If you omit the workspace when running inside one, the CLI infers the workspace and agent from the environment. Network diagnostics then reflect the workspace rather than your local machine. Outside a workspace, omitting the workspace produces deployment and local network diagnostics without workspace-specific data.

### Include workspace files <a href="#include-workspace-files" id="include-workspace-files"></a>

To include editor or service logs from the workspace, add one `--workspace-file` flag per path or glob. These files come from the remote workspace, not from the machine running the CLI. Workspace file collection requires Coder version 2.36.0 or later for both the CLI and the workspace agent. The workspace agent must be reachable.

{% hint style="warning" %}
Requested workspace files are not redacted and can contain tokens, credentials, or source code. Review `agent/workspace_files/` before sharing the archive to avoid exposing sensitive data.
{% endhint %}

Run the following command with the paths you want to collect. Quote each pattern so that your local shell doesn't expand it:

```
coder support bundle owner/workspace \
  --workspace-file '$HOME/.vscode-server/data/logs/**/*.log' \
  --workspace-file '$HOME/.local/share/code-server/coder-logs/**/*.log'
```

After confirmation, the CLI writes a ZIP archive with collected files under `agent/workspace_files/files/`. The `agent/workspace_files/manifest.json` file records requested patterns, collected files, errors, truncation, and limits. An agent that doesn't support collection records that limitation in the manifest instead of collecting the requested files.

The workspace agent evaluates paths and globs:

* Environment variables such as `$HOME` expand inside the workspace.
* Paths must resolve to absolute paths or start with `~/`, which resolves to the agent user's home directory.
* Direct paths follow symlinks. Glob traversal doesn't follow symlinks.
* Collection is limited to 10,000 files and 100 MiB in total.
* Each file contributes at most its last 10 MiB, or less if the total budget is nearly exhausted, with truncation recorded in the manifest.

### Customize collection <a href="#customize-collection" id="customize-collection"></a>

Use these options to adjust the bundle:

| Option                           | Effect                                                                                                                                                                                                      |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--output-file <path>`           | Choose where to save the ZIP archive.                                                                                                                                                                       |
| `--workspaces-total-cap <count>` | Set the maximum number of entries in `deployment/workspaces.json`. Defaults to 10; zero or a negative value removes the cap.                                                                                |
| `--template <name>`              | Include a template's active version and source, independently of the selected workspace. Use `org_name/template_name` if the name exists in multiple organizations.                                         |
| `--pprof`                        | Include control plane and agent profiling data. Requires Coder version 2.28.0 or later. CPU and trace profiles sample 30 seconds per target; collecting both control plane and agent profiles takes longer. |

For all options, refer to the [`coder support bundle` reference](/broken/pages/6977b1b9c529d98834f3d7f1cb7bcf1253482e40).

## Generate from your IDE <a href="#generate-from-your-ide" id="generate-from-your-ide"></a>

Use the VS Code or JetBrains Toolbox collection action to include local diagnostics alongside the Coder bundle. Running the CLI separately doesn't collect those local IDE files.

### VS Code <a href="#vs-code" id="vs-code"></a>

Use the [Coder Remote extension](../user-guides/access-your-workspace/visual-studio-code.md) version 1.16.0 or later for this workflow. Sign in to your Coder deployment in the extension before collecting a bundle.

* Bundle generation requires Coder CLI version 2.10.0 or later.
* Remote editor server log collection requires Coder CLI and workspace agent v2.36.0 or later. The workspace agent must be reachable.

The extension normally manages the CLI for you. If you configure a custom CLI, make sure it meets these requirements.

{% hint style="warning" %}
Remote workspace logs are not redacted and can contain credentials or source code. Review these files before sharing the archive to avoid exposing sensitive data.
{% endhint %}

1. Open the Command Palette.
2. Run **Coder: Create Support Bundle**.
3. If prompted, select a running workspace.
4. Review **Create a support bundle?** and select **Continue**.
5. Choose a local destination in **Save Support Bundle**. The extension confirms the saved archive's location and offers **Reveal in File Explorer**.
6. [Review the archive before sharing it](generate-a-support-bundle.md#review-and-share-the-bundle).

You can also open the context menu for a running workspace or one of its agents in the Coder sidebar and select **Support Bundle**. To target a specific agent when you aren't connected, start from that agent's context menu.

The extension runs `coder support bundle` and adds local diagnostics under `vscode-logs/`:

* Coder extension logs from recent windows and sessions.
* SSH proxy and Remote-SSH logs.
* Selected VS Code settings.
* Local telemetry files, when available.

Local log and telemetry collection includes files modified within the last 3 days, with at most the last 50 MiB of each file.

The extension masks configured values for `coder.globalFlags`, `coder.headerCommand`, and `coder.tlsCertRefreshCommand`. Other collected settings, including deployment URLs, TLS file paths, and SSH flags, are included unchanged. Review these values before sharing.

Extension version 1.16.1 or later adds session identifiers and logs workspace and agent state changes. With extension version 1.16.4 or later, bundles can include recent connection logs even if you didn't turn on debug logging. Collection is best effort, so the latest entries might be missing. To turn off buffering, set `coder.connectionLogBuffer.size` to `0`.

Remote editor server logs appear under `agent/workspace_files/`, separately from the local VS Code diagnostics.

For telemetry controls and retention, refer to [VS Code local telemetry](../user-guides/access-your-workspace/visual-studio-code.md#local-telemetry). For extension installation and settings, refer to the <a href="https://github.com/coder/vscode-coder/blob/main/README.md#getting-started" target="_blank">Coder Remote README</a>.

### JetBrains Toolbox <a href="#jetbrains-toolbox" id="jetbrains-toolbox"></a>

Workspace support-bundle collection requires all of the following:

| Component                          | Minimum version |
| ---------------------------------- | --------------- |
| Coder plugin for JetBrains Toolbox | 0.9.5           |
| JetBrains Toolbox                  | 3.9.0           |

Coder plugin version 0.9.4 and earlier collect Toolbox logs without generating a Coder support bundle. Upgrading Toolbox alone doesn't add bundle collection to those plugin versions. For installation, refer to the [JetBrains Toolbox guide](/broken/pages/b64bc8cd511cae32b0838b64a9a70fb238fb5936#install-the-coder-provider-for-toolbox).

Sign in to your Coder deployment in the plugin before collecting a bundle. After sign-in, Coder's main page lists your environments. Each environment represents a workspace and agent pair. The plugin uses the deployment's CLI and existing login. A running, reachable workspace provides the most complete agent diagnostics, but collection doesn't start a stopped workspace.

1. On Coder's main page, find the environment you want to troubleshoot.
2. Open the environment's action menu. The same action menu is available in the individual environment view.
3. Select **Collect logs** to generate the Toolbox diagnostic ZIP archive.
4. [Review the archive before sharing it](generate-a-support-bundle.md#review-and-share-the-bundle), including the nested Coder bundle and local SSH logs.

{% hint style="info" %}
The general **Settings** > **About** > **Collect logs and diagnostic data** action does not generate a Coder support bundle.
{% endhint %}

The Toolbox archive contains `coder-support.zip` inside the selected workspace's diagnostic directory. This nested archive contains the [Coder bundle contents](generate-a-support-bundle.md#bundle-contents) for the selected workspace and its agent, when available. Available data depends on your permissions and connectivity.

The plugin also adds local CLI SSH logs under `toolbox-logs/ssh/` in `coder-support.zip`:

* Files modified within the last 3 days, plus the identified active session's log regardless of age.
* At most the last 50 MiB of each file.
* Logs from the configured SSH log directory, `CODER_SSH_LOG_DIR`, or `ssh-logs/` inside the deployment's plugin data directory, in that order. Logs in a directory shared by multiple workspaces can include other workspaces' sessions.

The plugin collects matching `coder-ssh*-<pid>.log` files directly in that directory, where `<pid>` contains only digits. It skips subdirectories, symbolic links, and rotated `.log.<number>` files. The size limit applies to archived copies and leaves the original logs unchanged.

Collection runs until the CLI finishes or you cancel it. If bundle generation fails, the plugin removes the partial bundle and tries to write `coder-support-error.txt` in the workspace's diagnostic directory. Local SSH logs go into a separate `coder-ssh.zip` when no usable Coder bundle is available. Toolbox's other diagnostics remain available.

## Review and share the bundle <a href="#review-and-share-the-bundle" id="review-and-share-the-bundle"></a>

1. Extract the ZIP archive.
2. Review its contents and remove sensitive information before sharing.
3. Create a new ZIP archive from the reviewed contents.
4. Upload the reviewed archive through the link Coder support provides.

Include a description of the issue and any supporting files requested by Coder support.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/support/support-bundle.md" target="_blank">Edit on GitHub</a>
