# Add a programming language to your template

<details>

<summary>On this page</summary>



</details>

Now that you've finished [Launch your first workspace](../), you can add another language toolchain to every workspace you create.

The Quickstart template installs a language only when the workspace owner selects it from the **Programming Languages** parameter. In this guide, you add Ruby as an option.

{% hint style="info" %}
This guide assumes your Quickstart template is open for editing. If it's not, you can edit the template from the web by finding the template, selecting the three dots menu, and selecting **Edit files**. Refer to [Customize workspace startup](./#open-the-template-for-editing) for more information.
{% endhint %}

## What you'll do <a href="#what-youll-do" id="what-youll-do"></a>

* Check mark Add a Ruby option to the **Programming Languages** parameter.
* Check mark Publish the change and apply it to your running workspace.
* Check mark Install the Ruby toolchain so selecting Ruby works.

## Parameters in brief <a href="#parameters-in-brief" id="parameters-in-brief"></a>

A parameter is a question Coder asks when someone creates a workspace. Each parameter comes from a `coder_parameter` <a href="https://developer.hashicorp.com/terraform/language/data-sources" target="_blank">data source</a> in the template. The **Programming Languages** parameter is a multi-select list, and each language the reader can choose is an `option` block:

```
data "coder_parameter" "languages" {
  name         = "languages"
  display_name = "Programming Languages"
  description  = "Select the languages to pre-install in your workspace"
  type         = "list(string)"
  form_type    = "multi-select"
  default      = jsonencode(["python"])
  mutable      = true
  icon         = "/icon/code.svg"
  order        = 1

  option {
    name  = "Python"
    value = "python"
    icon  = "/icon/python.svg"
  }
  # ...more options
}
```

This produces the following multi-select parameter:

_Programming Languages multi-select parameter from the Quickstart template_

Adding an `option` adds a choice to that list.

## Add the Ruby option <a href="#step-1-add-the-ruby-option" id="step-1-add-the-ruby-option"></a>

In `main.tf`, find the `data "coder_parameter" "languages"` block. Add a Ruby `option` after the last existing option, before the parameter's closing brace:

```
  option {
    name  = "Ruby"
    value = "ruby"
    icon  = "/icon/ruby.svg"
  }
```

{% hint style="warning" %}
The `option` block must sit at the same indentation as the other `option` blocks inside the parameter. Coder reads the parameter's choices from these blocks, so a misplaced `option` doesn't appear in the form.
{% endhint %}

The `icon` value points at an icon bundled with your Coder deployment. To browse the full set and copy a path, open `https://<your-coder-url>/icons`.

Now publish the change as a new template version:

{% tabs %}
{% tab title="UI" %}
In the web editor, make the edit above in `main.tf`. Select **Build**, wait for the build to pass, then select **Publish**.
{% endtab %}

{% tab title="CLI" %}
Make the edit in `~/coder-quickstart/main.tf`, then publish a new version:

```
coder templates push -d ~/coder-quickstart -y quickstart
```
{% endtab %}
{% endtabs %}

## Add Ruby to your workspace <a href="#step-2-add-ruby-to-your-workspace" id="step-2-add-ruby-to-your-workspace"></a>

Your workspace from [Launch your first workspace](../) is still on the old template version. Update it to the version you just published, and add Ruby to its **Programming Languages** selection:

{% tabs %}
{% tab title="UI" %}
1. From your workspace, open **Workspace settings** (top right), then select **Parameters**.
2. Add **Ruby** to the **Programming Languages** parameter.
3. Apply the change. Coder updates the workspace to the new template version and restarts it with Ruby selected.
{% endtab %}

{% tab title="CLI" %}
Update the workspace and re-select its parameters. Replace `<your-workspace>` with your workspace's name (run `coder list` to see it):

```
coder update <your-workspace> --always-prompt
```

When prompted for **Programming Languages**, add **Ruby**, then let the workspace rebuild.
{% endtab %}
{% endtabs %}

Adding the Ruby option to the parameter shows the following:

_Programming Languages multi-select parameter from the Quickstart template with Ruby_

## Check whether Ruby is installed <a href="#step-3-check-whether-ruby-is-installed" id="step-3-check-whether-ruby-is-installed"></a>

When the workspace restarts, open a terminal and ask for the Ruby version:

```
ruby --version
```

The command fails:

```
ruby: command not found
```

You added the option, selected it, and rebuilt the workspace, but Ruby isn't there. Adding the `option` only changed the form. It added Ruby to the list of choices, but nothing in the template acts on that choice yet. A separate startup script installs each selected toolchain, and you haven't taught it about Ruby.

## Install Ruby when the workspace starts <a href="#step-4-install-ruby-when-the-workspace-starts" id="step-4-install-ruby-when-the-workspace-starts"></a>

The template installs each selected language from `install-languages.sh.tftpl`, a startup script that runs when the workspace boots. Open that file and add a branch that installs Ruby when the reader selects it:

```
if has_language ruby; then
  if command -v ruby >/dev/null 2>&1; then
    echo "Ruby: $(ruby --version | head -1)"
  else
    echo "Installing Ruby toolchain..."
    apt_update
    sudo apt-get install -y -qq ruby-full
    echo "Installed Ruby: $(ruby --version | head -1)"
  fi
fi
```

The script installs Ruby with `apt-get`, the package manager built into the workspace image. `has_language` is a helper already defined at the top of the file. It matches whole entries in the comma-separated list of selected languages.

Because `apt-get` installs Ruby into the workspace container, not your home directory, and Coder recreates the container each time the workspace starts, the script reinstalls Ruby on every start. Tools installed under your home directory, such as with a version manager, persist across restarts.

{% hint style="warning" %}
Use the package manager the workspace image provides, not a personal one. If you replace the `apt-get` line with `brew install ruby`, the build fails: the `codercom/example-base:ubuntu` image doesn't include Homebrew, so the workspace logs `brew: command not found` and Ruby never installs. To install a personal tool like a Homebrew formula in your own workspace, refer to [Install your own command-line tools](install-your-own-command-line-tools.md).
{% endhint %}

Publish the change, then update your workspace again:

{% tabs %}
{% tab title="UI" %}
1. In the web editor, make the edit above in `install-languages.sh.tftpl`.
2. Select **Build**, wait for the build to pass, then select **Publish**.
3. On your workspace's home tab, select **Update and restart**.
{% endtab %}

{% tab title="CLI" %}
Make the edit in `~/coder-quickstart/install-languages.sh.tftpl`, then publish and update:

```
coder templates push -d ~/coder-quickstart -y quickstart
coder update <your-workspace>
```
{% endtab %}
{% endtabs %}

Ruby is already selected, so you don't change parameters this time. When the workspace restarts, open a terminal and check again:

```
ruby --version
```

This time the workspace reports a Ruby version.

## Add a Ruby preset <a href="#step-5-add-a-ruby-preset" id="step-5-add-a-ruby-preset"></a>

Steps 1 through 4 make Ruby selectable as a parameter and install it at startup. The Quickstart template also ships presets: named bundles of parameter values that appear on the workspace creation form:

_Default presets with the Quickstart template_

The shipped presets cover combinations like Go and Python, but none selects Ruby, so add one to keep the parameter and preset choices in sync.

In `main.tf`, find the `# --- Presets ---` section and add a Ruby preset next to the existing ones:

```
data "coder_workspace_preset" "ruby_dev" {
  name = "Ruby Development"
  icon = "/icon/ruby.svg"
  parameters = {
    languages      = jsonencode(["ruby"])
    ides           = jsonencode(["code-server", "jetbrains"])
    jetbrains_ides = jsonencode(["RM"])
    git_repo       = ""
  }
}
```

This preset adds JetBrains RubyMine as a default option for the language, but you can customize the preferred IDEs in this default based on your needs.

Publish the template again. The next time you create a workspace, **Ruby Development** appears in the preset list and preselects Ruby:

_Updated presets with the Quickstart template_

Expanding the preset parameters after selecting **Ruby Development** shows the parameter values Coder will use to create the workspace:

_Expanded parameter values for the Ruby Development preset_

## What just happened <a href="#what-just-happened" id="what-just-happened"></a>

You changed two different things to add one language:

* The `coder_parameter` `option` block added Ruby to the workspace creation form.
* The startup script installed the Ruby toolchain when a workspace owner selected Ruby.

A parameter collects a choice. A startup script acts on it. A new language needs both.

You also added support for a new preset, so workspace users can launch a workspace from this template quickly, without having to fill out the parameters manually.

### How does Coder install the language you pick?

### Why a .tftpl file instead of a plain script?

## Final code <a href="#final-code" id="final-code"></a>

### The complete template files

## What's next? <a href="#whats-next" id="whats-next"></a>

Now that you added a language, you can [install your own command-line tools](install-your-own-command-line-tools.md).

## Learn more <a href="#learn-more" id="learn-more"></a>

* [Parameters](../../templates/extend-templates/parameters/) in the Coder documentation
* <a href="https://developer.hashicorp.com/terraform/language/data-sources" target="_blank">Terraform data sources</a>
* <a href="https://developer.hashicorp.com/terraform/language/expressions/types" target="_blank">Terraform types</a> for parameter values

<a href="https://github.com/coder/coder/blob/release/2.40/docs/get-started/customize-your-template/add-a-language.md" target="_blank">Edit on GitHub</a>
