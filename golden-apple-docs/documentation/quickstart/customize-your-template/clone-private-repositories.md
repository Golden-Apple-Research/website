# Clone private repositories

<details>

<summary>On this page</summary>



</details>

Now that you've finished [Launch your first workspace](../), you can let your workspaces clone private GitHub repositories without a manual login each time.

The Quickstart template already clones **public** repositories through its **Git Repository (Optional)** parameter with no extra setup. A **private** repository needs authentication, which is what you add here. In this guide, you add the `coder_external_auth` data source, connect your workspace to GitHub, and clone a private repository with no manual login. This guide uses GitHub, and the same external-auth pattern works for other providers.

{% hint style="info" %}
This guide assumes your Quickstart template is open for editing. If it's not, you can edit the template from the web by finding the template, selecting the three dots menu, and selecting **Edit files**. Refer to [Customize workspace startup](./#open-the-template-for-editing) for more information.
{% endhint %}

## What you'll do <a href="#what-youll-do" id="what-youll-do"></a>

* Check mark Add the `coder_external_auth` data source to the template.
* Check mark Connect your workspace to GitHub with the **Login with GitHub** button.
* Check mark Clone a private repository without a manual login.

## Data sources for their side effect <a href="#data-sources-for-their-side-effect" id="data-sources-for-their-side-effect"></a>

You already met one <a href="https://developer.hashicorp.com/terraform/language/data-sources" target="_blank">data source</a> in [Add a programming language](add-a-programming-language-to-your-template.md): `coder_parameter` reads a choice from the workspace owner.

`coder_external_auth` is a data source you add for its side effect rather than its value. Its presence tells Coder that a workspace requires an authenticated session with a provider before it starts. The `id` points at a provider configured on the Coder deployment, and the local control plane you started in Part 1 already has a `github` provider available.

{% hint style="info" %}
External authentication lets a workspace sign in to an outside service, such as a Git provider, before it starts. A default Coder install includes a built-in GitHub app, so `id = "github"` works without extra setup. An admin can configure other providers (GitLab, Bitbucket, Azure DevOps, or generic OpenID Connect (OIDC)) or replace the built-in GitHub app. To learn more, refer to [External authentication](../../administration/external-authentication.md).
{% endhint %}

## Require GitHub authentication <a href="#step-1-require-github-authentication" id="step-1-require-github-authentication"></a>

Add this `coder_external_auth` block to `main.tf`:

```
data "coder_external_auth" "github" {
  id = "github"
}
```

Then publish a new version of the template:

{% tabs %}
{% tab title="UI" %}
In the web editor, add the `coder_external_auth` block to `main.tf`. Select **Build**, wait for the build to pass, then select **Publish**.
{% endtab %}

{% tab title="CLI" %}
Add the block to `~/coder-quickstart/main.tf`, then publish a new version:

```
coder templates push -d ~/coder-quickstart -y quickstart
```
{% endtab %}
{% endtabs %}

{% hint style="warning" %}
Adding this block makes GitHub authentication required: a workspace on this template can't start until you authenticate, with no option to skip. If you'd rather leave it optional, set `optional = true` in the `coder_external_auth` block so users can skip authentication when they create or update a workspace.
{% endhint %}

## Connect your workspace to GitHub <a href="#step-2-connect-your-workspace-to-github" id="step-2-connect-your-workspace-to-github"></a>

Update the workspace you built in [Launch your first workspace](../) to the version you just published. Because the local control plane is already connected to GitHub, you don't configure an OAuth app. You only authorize the workspace.

{% tabs %}
{% tab title="UI" %}
On your workspace, select **Update**. The update form shows a **Login with GitHub** button: select it, follow the prompts to authorize Coder, then select **Update and restart**. The following screenshot shows the **External authentication** section of the workspace creation screen before connecting GitHub:

_External Authentication with GitHub before logging in_
{% endtab %}

{% tab title="CLI" %}
Update the workspace:

```
coder update <your-workspace>
```

If you aren't authenticated yet, Coder prints a URL to log in with GitHub. Open it, authorize Coder, then run the command again.
{% endtab %}
{% endtabs %}

Once you authorize Coder, the workspace starts, and Coder stores and refreshes your GitHub token for later builds. After authorizing Coder, Coder replaces the **Login with GitHub** button with an **Authenticated** message:

_External Authentication with GitHub after logging in_

## Clone a private repository <a href="#step-3-clone-a-private-repository" id="step-3-clone-a-private-repository"></a>

Now that your workspace is connected to GitHub, point the **Git Repository (Optional)** parameter at a private repository.

{% tabs %}
{% tab title="UI" %}
On your workspace, set **Git Repository (Optional)** to your private repository URL in the update form, then select **Update and restart**.
{% endtab %}

{% tab title="CLI" %}
Update the workspace and re-select its parameters:

```
coder update <your-workspace> --always-prompt
```

When prompted for **Git Repository (Optional)**, enter your private repository URL, then let the workspace rebuild.
{% endtab %}
{% endtabs %}

On the next build, the workspace clones the private repository with no manual login, because Coder supplies your GitHub token to `git`.

## What just happened <a href="#what-just-happened" id="what-just-happened"></a>

You added one data source and connected your workspace to GitHub:

* `coder_external_auth` declared that the workspace needs an authenticated GitHub session before it starts.
* Selecting **Login with GitHub** authorized Coder, and Coder now supplies a GitHub token to `git` for every build.

A `coder_parameter` reads an answer from the workspace owner. A `coder_external_auth` data source reaches outside the template for a prerequisite the deployment provides. Both are data sources, and neither creates infrastructure.

## Final code <a href="#final-code" id="final-code"></a>

### The complete main.tf

## What's next? <a href="#whats-next" id="whats-next"></a>

You finished the Customize your template series, and your workspaces can now clone private repositories.

This is the last guide in the series. To keep going, explore more of what Coder offers:

* [Manage workspaces for your team](../../user-guides/manage-workspaces.md).
* [Try Coder Agents](../../coder-agents/getting-started.md), the chat interface and API for delegating work to coding agents.

Or revisit the [Customize your template overview](./) for the full list of guides.

## Learn more <a href="#learn-more" id="learn-more"></a>

* [External authentication](../../administration/external-authentication.md) in the Coder documentation
* <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/data-sources/external_auth" target="_blank">coder\_external\_auth data source</a> in the Terraform Registry
* <a href="https://developer.hashicorp.com/terraform/language/data-sources" target="_blank">Terraform data sources</a>

<a href="https://github.com/coder/coder/blob/release/2.40/docs/get-started/customize-your-template/authenticate-to-github.md" target="_blank">Edit on GitHub</a>
