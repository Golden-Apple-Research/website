# Dotfiles

Personalize your Coder workspaces by applying your dotfiles repository with the coder dotfiles command.

<details open>

<summary>On this page</summary>



</details>

Coder offers the `coder dotfiles <repo>` command which simplifies workspace personalization. Our behavior is consistent with Codespaces, so <a href="https://docs.github.com/en/codespaces/customizing-your-codespace/personalizing-codespaces-for-your-account#dotfiles" target="_blank">their documentation</a> explains how it loads your repo.

You can read more on dotfiles best practices <a href="https://dotfiles.github.io/" target="_blank">here</a>.

## From templates <a href="#from-templates" id="from-templates"></a>

Templates can prompt users for their dotfiles repo URL, which will personalize your workspace automatically.

<img src="https://coder.com/docs/images/user-guides/dotfiles-module.png" alt="Dotfiles in workspace creation" height="1490" width="2134">

{% hint style="info" %}
Template admins: this can be enabled quite easily with a our <a href="https://registry.coder.com/modules/dotfiles" target="_blank">dotfiles module</a> using just a few lines in the template.
{% endhint %}

## Personalize script <a href="#personalize-script" id="personalize-script"></a>

Templates can be configured to support executing a `~/personalize` script on startup which users can populate with commands to customize their workspaces.

You can even fill `personalize` with `coder dotfiles <repo>`, but those looking for a simpler approach can inline commands like so:

```
#!/bin/bash
sudo apt update
# Install some of my favorite tools every time my workspace boots
sudo apt install -y neovim fish cargo
```

The script can read the [environment variables the agent sets](../templates/extend-templates/environment-variables.md#variables-the-agent-sets) to adapt to the workspace it runs in. For example, this script installs the Go language server only in workspaces created from the `go` template, which provides the Go toolchain:

```
#!/bin/bash
if [ "$CODER_WORKSPACE_TEMPLATE_NAME" = "go" ]; then
  go install golang.org/x/tools/gopls@latest
fi
```

{% hint style="info" %}
Template admins: refer to <a href="https://registry.coder.com/modules/personalize" target="_blank">this module</a> to enable the `~/personalize` script on templates.
{% endhint %}

## Setup script support <a href="#setup-script-support" id="setup-script-support"></a>

Users set up their dotfiles by creating one of the following script files in their dotfiles repo. The files Coder looks for depend on the operating system of the workspace.

On non-Windows workspaces:

* `install.sh`
* `install`
* `bootstrap.sh`
* `bootstrap`
* `setup.sh`
* `setup`
* `script/install.sh`
* `script/install`
* `script/bootstrap.sh`
* `script/bootstrap`
* `script/setup.sh`
* `script/setup`

On Windows workspaces:

* `install.ps1`
* `bootstrap.ps1`
* `setup.ps1`
* `script/install.ps1`
* `script/bootstrap.ps1`
* `script/setup.ps1`

If any of the above files are found (in the specified order), Coder will try to execute the first match. After the first match is found, other files will be ignored.

On Windows workspaces, Coder runs the script with PowerShell and does not check for executable permissions.

On non-Windows workspaces, the setup script must be executable, otherwise the dotfiles setup will fail. If you encounter this issue, you can fix it by making the script executable using the following commands:

```
cd <path_to_dotfiles_repo>
chmod +x <script_name>
git commit -m "Make <script_name> executable" <script_name>
git push
```

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-dotfiles.md" target="_blank">Edit on GitHub</a>
