# Install your own command-line tools

<details>

<summary>On this page</summary>



</details>

Now that you [launched your first workspace](../), you can add your favorite command-line tools to every workspace.

The Quickstart template installs system languages through the **Programming Languages** parameter, but it doesn't carry the small command-line tools you often use, such as <a href="https://github.com/sharkdp/bat" target="_blank">`bat`</a> or <a href="https://github.com/BurntSushi/ripgrep" target="_blank">`ripgrep`</a>. You can install those yourself with a package manager like <a href="https://brew.sh/" target="_blank">Homebrew</a> or <a href="https://mise.jdx.dev/" target="_blank">mise</a>.

In this guide, you install both Homebrew and mise, install a tool with each, and learn which installs survive a workspace restart and why. You then change the template so the Homebrew tools persist too, and finish by making your tools install in every new workspace automatically.

{% hint style="info" %}
This guide works inside a running workspace from the Quickstart template. Most of it runs in the workspace, but the last two steps edit the template so Homebrew persists and every new workspace ships with your tools.
{% endhint %}

## What you'll do <a href="#what-youll-do" id="what-youll-do"></a>

* Check mark Install command-line tools with <a href="https://brew.sh/" target="_blank">Homebrew</a> and <a href="https://mise.jdx.dev/" target="_blank">mise</a> into your workspace.
* Check mark Restart the workspace and see which tools persist.
* Check mark Learn why one persists and the other doesn't.
* Check mark Wire up Homebrew so its tools persist too.
* Check mark Preinstall your tools in every new workspace from the template.

## What persists in a workspace <a href="#what-persists-in-a-workspace" id="what-persists-in-a-workspace"></a>

A Quickstart workspace keeps your home directory, `/home/coder`, on a persistent volume. Everything outside `/home/coder` comes from the workspace image, and Coder rebuilds it from that image every time the workspace starts.

A tool survives a restart only when both of these are true:

* The tool installs into `/home/coder`.
* Your shell finds the tool through a file in `/home/coder`, such as `.bashrc`.

You'll install tools two ways and restart to see this rule decide which ones stay, change the template so Homebrew follows the rule too, then preinstall your tools in every new workspace.

## Install Homebrew and mise <a href="#step-1-install-homebrew-and-mise" id="step-1-install-homebrew-and-mise"></a>

Open a terminal in your workspace.

Install <a href="https://brew.sh/" target="_blank">Homebrew</a> with its setup script:

```
NONINTERACTIVE=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Homebrew installs to `/home/linuxbrew/.linuxbrew`. Add it to your shell so the `brew` command is available:

```
echo 'eval "$(/home/linuxbrew/.linuxbrew/bin/brew shellenv)"' >> ~/.bashrc
eval "$(/home/linuxbrew/.linuxbrew/bin/brew shellenv)"
```

Confirm Homebrew is available before you continue:

```
brew --version
```

Install <a href="https://mise.jdx.dev/" target="_blank">mise</a> with its setup script:

```
curl -fsSL https://mise.run | sh
```

mise installs to `~/.local/bin/mise`, inside your home directory. Activate it so every new shell loads it:

```
echo 'eval "$(~/.local/bin/mise activate bash)"' >> ~/.bashrc
```

Activation only takes effect in shells that start after this change, so open a new terminal (or run `source ~/.bashrc`) before you use mise. Until you do, `mise doctor` reports that mise isn't activated, which is expected at this point. For other shells, refer to <a href="https://mise.jdx.dev/getting-started.html#activate-mise" target="_blank">Activate mise</a>.

Open a new terminal so both the Homebrew and mise changes take effect, then confirm each manager runs:

```
brew --version
mise --version
```

{% hint style="info" %}
If you manage `~/.bashrc` with [dotfiles](../../user-guides/dotfiles.md), add the `brew shellenv` and `mise activate` lines to the `.bashrc` in your dotfiles repository instead, so applying your dotfiles doesn't overwrite them.
{% endhint %}

## Install a tool with each manager <a href="#step-2-install-a-tool-with-each-manager" id="step-2-install-a-tool-with-each-manager"></a>

Install <a href="https://github.com/BurntSushi/ripgrep" target="_blank">`ripgrep`</a> with Homebrew:

```
brew install ripgrep
```

Install <a href="https://github.com/sharkdp/bat" target="_blank">`bat`</a> with mise:

```
mise use -g bat
```

Confirm both tools run:

```
rg --version
bat --version
```

Both work. So far, the two package managers look interchangeable.

## Restart the workspace and compare <a href="#step-3-restart-the-workspace-and-compare" id="step-3-restart-the-workspace-and-compare"></a>

Restart the workspace. The restart rebuilds the container from the image and keeps only your home directory.

{% tabs %}
{% tab title="UI" %}
Open your workspace in the Coder dashboard and select **Restart**. When it's back, reconnect by reopening the web terminal.
{% endtab %}

{% tab title="CLI" %}
From a terminal on your own machine, restart the workspace by name, then reconnect when it's back:

```
coder restart <your-workspace>
coder ssh <your-workspace>
```
{% endtab %}
{% endtabs %}

When you reconnect, your shell prints an error before you run anything:

```
bash: /home/linuxbrew/.linuxbrew/bin/brew: No such file or directory
```

That's the first sign something changed. Your `.bashrc` still tries to load Homebrew, but the restart removed it. Check each tool to see what survived.

`bat`, installed with mise, still works:

```
bat --version
```

```
bat 0.26.1
```

`rg`, installed with Homebrew, is gone:

```
rg --version
```

```
bash: rg: command not found
```

So is `brew` itself:

```
brew --version
```

```
bash: brew: command not found
```

mise installed `bat` under `/home/coder`, which persists, so `bat` survived. Homebrew installed `ripgrep` to `/home/linuxbrew`, outside `/home/coder`, so the rebuild discarded Homebrew and every formula you installed with it. The `brew shellenv` line stayed in your `.bashrc` because it lives in `/home/coder`, which is why your shell still tries to load the missing `brew` and prints the error above.

## Make Homebrew survive restarts <a href="#step-4-make-homebrew-survive-restarts" id="step-4-make-homebrew-survive-restarts"></a>

To make Homebrew survive a restart, you'll edit the template and add a persistent volume. The volume backs `/home/linuxbrew`, the prefix where Homebrew installs, so Homebrew and its formulae stay between restarts.

{% hint style="info" %}
This step assumes your Quickstart template is open for editing. If it's not, you can edit the template from the web by finding the template, selecting the three dots menu, and selecting **Edit files**. Refer to [Customize workspace startup](./#open-the-template-for-editing) for more information.
{% endhint %}

In `main.tf`, add a volume for Homebrew's directory next to the existing `home_volume`:

```
resource "docker_volume" "homebrew_volume" {
  name = "coder-${data.coder_workspace.me.id}-homebrew"
  lifecycle {
    ignore_changes = all
  }
}
```

Then mount it in the `docker_container "workspace"` resource, alongside the block that mounts `/home/coder`:

```
  volumes {
    container_path = "/home/linuxbrew"
    volume_name    = docker_volume.homebrew_volume.name
    read_only      = false
  }
```

Publish the change and restart the workspace:

{% tabs %}
{% tab title="UI" %}
In the web editor, make the edits above in `main.tf`. Select **Build**, wait for the build to pass, then select **Publish**. On your workspace's home tab, select **Update and restart**.
{% endtab %}

{% tab title="CLI" %}
Make the edits in `~/coder-quickstart/main.tf`, then publish and update by name:

```
coder templates push -d ~/coder-quickstart -y quickstart
coder update <your-workspace>
```
{% endtab %}
{% endtabs %}

The restart gives you a persistent but empty `/home/linuxbrew`. Your earlier Homebrew install is gone, so install it once more. This time it lands on the volume:

```
NONINTERACTIVE=1 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

The `brew shellenv` line is still in your `.bashrc` from Step 1, so open a new terminal to load it, then reinstall `ripgrep`:

```
brew install ripgrep
```

Restart the workspace once more and reconnect. This time the startup error is gone, and both tools report their versions:

```
rg --version
brew --version
```

Homebrew now persists because `/home/linuxbrew` lives on its own volume, the same way mise's tools persist because they live in `/home/coder`.

## Install your tools in every new workspace <a href="#step-5-install-your-tools-in-every-new-workspace" id="step-5-install-your-tools-in-every-new-workspace"></a>

Steps 1 through 4 set up your tools in this workspace. To give everyone who uses the template the same tools, install them from the template so every new workspace starts with them.

The template already installs languages on every start with the `install_languages` script. You'll add a second script that installs your command-line tools the same way.

{% hint style="info" %}
This step edits the template. If it isn't open for editing, refer to [Customize workspace startup](./#open-the-template-for-editing).
{% endhint %}

mise is the lighter choice here. It installs prebuilt binaries into `/home/coder`, which already persists, so the first start stays quick and later starts reuse the tools.

In `main.tf`, add a script next to the existing `install_languages` resource:

```
resource "coder_script" "install_tools" {
  agent_id     = coder_agent.main.id
  display_name = "Install Tools"
  icon         = "/icon/terminal.svg"
  run_on_start = true
  script       = <<-EOT
    #!/usr/bin/env bash
    set -e

    # Install mise on first start. It lives in /home/coder, so later starts reuse it.
    if [ ! -x "$HOME/.local/bin/mise" ]; then
      curl -fsSL https://mise.run | sh
    fi
    export PATH="$HOME/.local/bin:$HOME/.local/share/mise/shims:$PATH"

    # Install the tools for everyone who uses the template, tracking the latest release.
    mise use -g ripgrep@latest bat@latest

    # Load mise in new interactive shells so the tools are on PATH.
    if ! grep -qs 'mise activate' "$HOME/.bashrc"; then
      echo 'eval "$(mise activate bash)"' >> "$HOME/.bashrc"
    fi
  EOT
}
```

`mise use -g ripgrep@latest bat@latest` writes the tools to mise's global config at `~/.config/mise/config.toml` and installs them, so every workspace from the template resolves the same versions.

Publish the change and apply it to your workspace:

{% tabs %}
{% tab title="UI" %}
In the web editor, add the `install_tools` resource to `main.tf`. Select **Build**, wait for the build to pass, then select **Publish**. On your workspace's home tab, select **Update and restart**.
{% endtab %}

{% tab title="CLI" %}
Add the resource in `~/coder-quickstart/main.tf`, then publish and update by name:

```
coder templates push -d ~/coder-quickstart -y quickstart
coder update <your-workspace>
```
{% endtab %}
{% endtabs %}

When the workspace is back, confirm both tools run without installing anything by hand:

```
rg --version
bat --version
```

The script runs on every start, so every new workspace from the template now ships with `ripgrep` and `bat`.

### Use Homebrew and a Brewfile instead

## What just happened <a href="#what-just-happened" id="what-just-happened"></a>

The two package managers behaved differently for one reason: where each one installs.

* mise installs into `~/.local/share/mise`, inside your home directory, and activates from `~/.bashrc`. Both are in `/home/coder`, so its tools persist with no template change.
* Homebrew installs to `/home/linuxbrew`, outside `/home/coder`, so its tools are discarded on every restart until you mount that path on a persistent volume.

To keep a tool, choose the approach that matches who needs it:

* For a tool that's yours alone, install it with mise. It persists through restarts with no template change.
* To keep your Homebrew tools, mount `/home/linuxbrew` on a persistent volume, as you did in Step 4. This is a template change, so it affects everyone who uses the template.
* To preinstall a tool in every new workspace, add it to the template's startup script, as you did in Step 5 with mise. You can also install system packages with `apt-get`, as in [Add a programming language](add-a-programming-language-to-your-template.md), or bake the tool into the workspace image.

The rule underneath all of these: a tool persists when it lives in a part of the workspace that persists. Refer to [Resource persistence](../../templates/extend-templates/resource-persistence.md) for how Coder decides what survives a restart.

## Final code <a href="#final-code" id="final-code"></a>

### The complete main.tf

## What's next? <a href="#whats-next" id="whats-next"></a>

Now that you can install your own tools, [clone private repositories](clone-private-repositories.md) so your workspaces can reach your private GitHub code.

## Learn more <a href="#learn-more" id="learn-more"></a>

* <a href="https://brew.sh/" target="_blank">Homebrew documentation</a> for the package manager
* <a href="https://mise.jdx.dev/" target="_blank">mise documentation</a> for the version manager
* [Resource persistence](../../templates/extend-templates/resource-persistence.md) in the Coder documentation
* [Dotfiles](../../user-guides/dotfiles.md) in the Coder documentation

<a href="https://github.com/coder/coder/blob/release/2.40/docs/get-started/customize-your-template/install-command-line-tools.md" target="_blank">Edit on GitHub</a>
