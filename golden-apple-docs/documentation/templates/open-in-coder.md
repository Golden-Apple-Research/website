# Open in Coder

<details open>

<summary>On this page</summary>



</details>

You can embed an "Open in Coder" button into your git repos or internal wikis to let developers quickly launch a new workspace.

[/docs/images/templates/open-in-coder.mp4](/broken/pages/04e2f3604f95b6f42bd546f3d5257b7ac297ab45)

This screencast shows a developer selecting an "Open in Coder" button and launching a new workspace.

## How it works <a href="#how-it-works" id="how-it-works"></a>

To support any infrastructure and software stack, Coder provides a generic approach for "Open in Coder" flows.

### Set up git authentication <a href="#id-1-set-up-git-authentication" id="id-1-set-up-git-authentication"></a>

See [External Authentication](../administration/external-authentication.md) to set up Git authentication in your Coder deployment.

### Modify your template to auto-clone repos <a href="#id-2-modify-your-template-to-auto-clone-repos" id="id-2-modify-your-template-to-auto-clone-repos"></a>

The id in the template's `coder_external_auth` data source must match the `CODER_EXTERNAL_AUTH_X_ID` in the Coder deployment configuration.

If you want the template to clone a specific git repo:

```
# Require external authentication to use this template
data "coder_external_auth" "github" {
    id = "primary-github"
}

resource "coder_agent" "dev" {
    # ...
    dir = "~/coder"
    startup_script =<<EOF

    # Clone repo from GitHub
    if [ ! -d "coder" ]
    then
        git clone https://github.com/coder/coder
    fi

    EOF
}
```

{% hint style="info" %}
The `dir` attribute can be set in multiple ways, for example:

* `~/coder`
* `/home/coder/coder`
* `coder` (relative to the home directory)
{% endhint %}

If you want the template to support any repository via [parameters](extend-templates/parameters/)

```
# Require external authentication to use this template
data "coder_external_auth" "github" {
    id = "primary-github"
}

# Prompt the user for the git repo URL
data "coder_parameter" "git_repo" {
    name          = "git_repo"
    display_name  = "Git repository"
    default       = "https://github.com/coder/coder"
}

locals {
    folder_name = try(element(split("/", data.coder_parameter.git_repo.value), length(split("/", data.coder_parameter.git_repo.value)) - 1), "")
}

resource "coder_agent" "dev" {
    # ...
    dir = "~/${local.folder_name}"
    startup_script =<<EOF

    # Clone repo from GitHub
    if [ ! -d "${local.folder_name}" ]
    then
        git clone ${data.coder_parameter.git_repo.value}
    fi

    EOF
}
```

### Embed the "Open in Coder" button with Markdown <a href="#id-3-embed-the-open-in-coder-button-with-markdown" id="id-3-embed-the-open-in-coder-button-with-markdown"></a>

```
[![Open in Coder](https://YOUR_ACCESS_URL/open-in-coder.svg)](https://YOUR_ACCESS_URL/templates/YOUR_TEMPLATE/workspace)
```

Be sure to replace `YOUR_ACCESS_URL` with your Coder access url (for example, <a href="https://coder.example.com/" target="_blank">https://coder.example.com</a>) and `YOUR_TEMPLATE` with the name of your template.

### Optional: pre-fill parameter values in the "Create workspace" page <a href="#id-4-optional-pre-fill-parameter-values-in-the-create-workspace-page" id="id-4-optional-pre-fill-parameter-values-in-the-create-workspace-page"></a>

This can be used to pre-fill the git repo URL, disk size, image, and so on.

```
[![Open in Coder](https://YOUR_ACCESS_URL/open-in-coder.svg)](https://YOUR_ACCESS_URL/templates/YOUR_TEMPLATE/workspace?param.git_repo=https://github.com/coder/slog&param.home_disk_size%20%28GB%29=20)
```

<img src="https://coder.com/docs/images/templates/pre-filled-parameters.png" alt="Pre-filled parameters" height="371" width="1224">

### Optional: disable specific parameter fields by including their names as <a href="#id-5-optional-disable-specific-parameter-fields-by-including-their-names-as" id="id-5-optional-disable-specific-parameter-fields-by-including-their-names-as"></a>

specified in your template in the `disable_params` search params list

```
[![Open in Coder](https://YOUR_ACCESS_URL/open-in-coder.svg)](https://YOUR_ACCESS_URL/templates/YOUR_TEMPLATE/workspace?disable_params=first_parameter,second_parameter)
```

### Security: consent dialog for automatic creation <a href="#security-consent-dialog-for-automatic-creation" id="security-consent-dialog-for-automatic-creation"></a>

When using `mode=auto` with prefilled `param.*` values, Coder displays a security consent dialog before creating the workspace. This protects users from malicious links that could provision workspaces with untrusted configurations, such as dotfiles or startup scripts from unknown sources.

The dialog shows:

* A warning that a workspace is about to be created automatically from a link
* All prefilled `param.*` values from the URL
* **Confirm and create** and **Cancel** buttons

The workspace is only created if the user explicitly selects **Confirm and create**. Selecting **Cancel** falls back to the standard creation form where all parameters can be reviewed manually.

<img src="https://coder.com/docs/images/templates/auto-create-consent-dialog.png" alt="Consent dialog for automatic workspace creation" height="475" width="820">

### Example: Kubernetes <a href="#example-kubernetes" id="example-kubernetes"></a>

For a full example of the Open in Coder flow in Kubernetes, visit <a href="https://github.com/bpmct/coder-templates/tree/main/kubernetes-open-in-coder" target="_blank">this example template</a>.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/open-in-coder.md" target="_blank">Edit on GitHub</a>
