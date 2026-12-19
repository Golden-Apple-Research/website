# External authentication

<details>

<summary>On this page</summary>



</details>

Coder supports external authentication via OAuth2.0. This allows enabling any OAuth provider as well as integrations with Git providers, such as GitHub, GitLab, and Bitbucket.

External authentication can also be used to integrate with external services like JFrog Artifactory and others.

To add an external authentication provider, you'll need to create an OAuth application. The following providers have been tested and work with Coder:

* <a href="https://learn.microsoft.com/en-us/azure/devops/integrate/get-started/authentication/oauth?view=azure-devops" target="_blank">Azure DevOps</a>
* <a href="https://learn.microsoft.com/en-us/entra/architecture/auth-oauth2" target="_blank">Azure DevOps (via Entra ID)</a>
* <a href="https://support.atlassian.com/bitbucket-cloud/docs/use-oauth-on-bitbucket-cloud/" target="_blank">BitBucket</a>
* [GitHub](external-authentication.md#configure-a-github-oauth-app)
* <a href="https://docs.gitlab.com/ee/integration/oauth_provider.html" target="_blank">GitLab</a>

If you have experience with a provider that is not listed here, <a href="https://github.com/coder/internal/issues/new?title=request%28docs%29%3A+external-auth+-+request+title+here%0D%0A&amp;labels=%5B%22customer-feedback%22,%22docs%22%5D&amp;body=doc%3A+%5Bexternal-auth%5D%28https%3A%2F%2Fcoder.com%2Fdocs%2Fadmin%2Fexternal-auth%29%0D%0A%0D%0Aplease+enter+your+request+here%0D%0A" target="_blank">file an issue</a>

## Configuration <a href="#configuration" id="configuration"></a>

### Set environment variables <a href="#set-environment-variables" id="set-environment-variables"></a>

After you create an OAuth application, set environment variables to configure the control plane to use it:

```
CODER_EXTERNAL_AUTH_0_ID="<USER_DEFINED_ID>"
CODER_EXTERNAL_AUTH_0_TYPE=<github|gitlab|azure-devops|bitbucket-cloud|bitbucket-server|etc>
CODER_EXTERNAL_AUTH_0_CLIENT_ID=<OAuth app client ID>
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=<OAuth app client secret>

# Optionally, configure a custom display name and icon:
CODER_EXTERNAL_AUTH_0_DISPLAY_NAME="Google Calendar"
CODER_EXTERNAL_AUTH_0_DISPLAY_ICON="https://mycustomicon.com/google.svg"
```

The `CODER_EXTERNAL_AUTH_0_ID` environment variable is used as an identifier for the authentication provider.

This variable is used as part of the callback URL path that you must configure in your OAuth provider settings. If the value in your callback URL doesn't match the `CODER_EXTERNAL_AUTH_0_ID` value, authentication will fail with `redirect URI is not valid`. Set it with a value that helps you identify the provider. For example, if you use `CODER_EXTERNAL_AUTH_0_ID="primary-github"` for your GitHub provider, configure your callback URL as `https://example.com/external-auth/primary-github/callback`.

By default, the redirect URL is built from the access URL Coder is configured with. You can override the base URL with:

```
CODER_EXTERNAL_AUTH_0_REDIRECT_URL=https://my.tld
```

This would change the callback in the above example to `https://my.tld/external-auth/primary-github/callback` (any path component on the redirect URL is ignored).

Using this setting can break OAuth, so use with caution. The override is intended to be used when the access URL is internal and either:

* Users access Coder via some other URL that proxies to the internal one.
* The redirect URL redirects to the internal access URL (this can be used to work around providers that require public domains for the callback).

Ultimately, the user must end up on the same domain they were on when the authentication flow was initiated.

### Add an authentication button to the workspace template <a href="#add-an-authentication-button-to-the-workspace-template" id="add-an-authentication-button-to-the-workspace-template"></a>

Add the following code to any template to add a button to the workspace setup page which will allow you to authenticate with your provider:

```
data "coder_external_auth" "<github|gitlab|azure-devops|bitbucket-cloud|bitbucket-server|other>" {
    id = "<USER_DEFINED_ID>"
}

# GitHub Example (CODER_EXTERNAL_AUTH_0_ID="primary-github")
# makes a GitHub authentication token available at data.coder_external_auth.github.access_token
data "coder_external_auth" "github" {
   id = "primary-github"
}
```

Inside your Terraform code, you now have access to authentication variables. Reference the documentation for your chosen provider for more information on how to supply it with a token.

### Workspace CLI <a href="#workspace-cli" id="workspace-cli"></a>

Use [`external-auth`](/broken/pages/f2cac378ab8c3c183ffaa08d9292f5a435d60a69) in the Coder CLI to access a token within the workspace:

```
coder external-auth access-token <USER_DEFINED_ID>
```

## Git Authentication in Workspaces <a href="#git-authentication-in-workspaces" id="git-authentication-in-workspaces"></a>

Coder provides automatic Git authentication for workspaces through SSH authentication and Git-provider specific env variables.

When performing Git operations, Coder first attempts to use external auth provider tokens if available. If no tokens are available, it defaults to SSH authentication.

### OAuth (external auth) <a href="#oauth-external-auth" id="oauth-external-auth"></a>

For Git providers configured with [external authentication](external-authentication.md#configuration), Coder can use OAuth tokens for Git operations over HTTPS. When using SSH URLs (like `git@github.com:organization/repo.git`), Coder uses SSH keys as described in the [SSH Authentication](external-authentication.md#ssh-authentication) section instead.

For Git operations over HTTPS, Coder automatically injects an external auth provider token. This works through Git's `GIT_ASKPASS` mechanism, which Coder configures in each workspace.

`GIT_ASKPASS` tells Coder which Git host the operation is for, but never which provider to use. Coder resolves the provider in two steps:

1. Coder considers only the providers the workspace's template declares with `data "coder_external_auth"`, and selects the one whose `CODER_EXTERNAL_AUTH_<N>_REGEX` matches the host.
2.  If every declared provider is configured and none match the host, Coder matches the host against all deployment providers.

    This includes the case where the template declares no providers at all. This fallback keeps hosts that the template never declares, such as an unrelated Git server, reachable from the workspace.

Because the first step is scoped to the template, two workspaces built from different templates receive their own template's token for the same Git host, regardless of the order the providers appear in the deployment configuration.

To use OAuth tokens for Git authentication over HTTPS:

1. Complete the OAuth authentication flow (**Login with GitHub**, **Login with GitLab**).
2. Use HTTPS URLs when interacting with repositories (`https://github.com/organization/repo.git`).
3. Coder automatically handles authentication. You can perform your Git operations as you normally would.

Behind the scenes, Coder:

* Stores your OAuth token securely in its database
* Sets up `GIT_ASKPASS` at `/tmp/coder.<random-string>/coder` in your workspaces
* Retrieves and injects the appropriate token when Git operations require authentication

To manually access these tokens within a workspace:

```
coder external-auth access-token <USER_DEFINED_ID>
```

### SSH Authentication <a href="#ssh-authentication" id="ssh-authentication"></a>

Coder automatically generates an SSH key pair for each user that can be used for Git operations. When you use SSH URLs for Git repositories, for example, `git@github.com:organization/repo.git`, Coder checks for and uses an existing SSH key. If one is not available, it uses the Coder-generated one.

The `coder gitssh` command wraps the standard `ssh` command and injects the SSH key during Git operations. This works automatically when you:

1. Clone a repository using SSH URLs
2. Pull/push changes to remote repositories
3. Use any Git command that requires SSH authentication

You must add the SSH key to your Git provider.

#### Add your Coder SSH key to your Git provider <a href="#add-your-coder-ssh-key-to-your-git-provider" id="add-your-coder-ssh-key-to-your-git-provider"></a>

1.  View your Coder Git SSH key:

    ```
    coder publickey
    ```
2. Add the key to your Git provider accounts:
   * <a href="https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account#adding-a-new-ssh-key-to-your-account" target="_blank">GitHub</a>
   * <a href="https://docs.gitlab.com/user/ssh/#add-an-ssh-key-to-your-gitlab-account" target="_blank">GitLab</a>

## PKCE Support <a href="#pkce-support" id="pkce-support"></a>

<a href="https://datatracker.ietf.org/doc/html/rfc7636" target="_blank">Proof Key for Code Exchange (PKCE)</a> is an OAuth 2.0 security extension that prevents authorization code interception attacks. Coder supports PKCE when acting as an OAuth client to external identity providers.

Coder will usually assume PKCE support is available with "S256" as the code challenge method. Manual configuration is available to override any default behavior.

```
# Enable PKCE with S256 (recommended when supported)
CODER_EXTERNAL_AUTH_0_PKCE_METHODS="S256"

# Disable PKCE entirely
CODER_EXTERNAL_AUTH_0_PKCE_METHODS="none"
```

## Git-provider specific env variables <a href="#git-provider-specific-env-variables" id="git-provider-specific-env-variables"></a>

### Azure DevOps <a href="#azure-devops" id="azure-devops"></a>

Azure DevOps requires the following environment variables:

```
CODER_EXTERNAL_AUTH_0_ID="primary-azure-devops"
CODER_EXTERNAL_AUTH_0_TYPE=azure-devops
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxx
# Ensure this value is your "Client Secret", not "App Secret"
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_0_AUTH_URL="https://app.vssps.visualstudio.com/oauth2/authorize"
CODER_EXTERNAL_AUTH_0_TOKEN_URL="https://app.vssps.visualstudio.com/oauth2/token"
```

### Azure DevOps (via Entra ID) <a href="#azure-devops-via-entra-id" id="azure-devops-via-entra-id"></a>

Azure DevOps (via Entra ID) requires the following environment variables:

```
CODER_EXTERNAL_AUTH_0_ID="primary-azure-devops"
CODER_EXTERNAL_AUTH_0_TYPE=azure-devops-entra
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_0_AUTH_URL="https://login.microsoftonline.com/<TENANT ID>/oauth2/authorize"
```

{% hint style="info" %}
Your app registration in Entra ID requires the `vso.code_write` scope
{% endhint %}

### Bitbucket Server <a href="#bitbucket-server" id="bitbucket-server"></a>

Bitbucket Server requires the following environment variables:

```
CODER_EXTERNAL_AUTH_0_ID="primary-bitbucket-server"
CODER_EXTERNAL_AUTH_0_TYPE=bitbucket-server
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxx
CODER_EXTERNAL_AUTH_0_AUTH_URL=https://bitbucket.example.com/rest/oauth2/latest/authorize
```

When configuring your Bitbucket OAuth application, set the redirect Uniform Resource Identifier (URI) to `https://example.com/external-auth/primary-bitbucket-server/callback`. This callback path includes the value of `CODER_EXTERNAL_AUTH_0_ID`.

### Gitea <a href="#gitea" id="gitea"></a>

```
CODER_EXTERNAL_AUTH_0_ID="gitea"
CODER_EXTERNAL_AUTH_0_TYPE=gitea
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
# If self managed, set the Auth URL to your Gitea instance
CODER_EXTERNAL_AUTH_0_AUTH_URL="https://gitea.com/login/oauth/authorize"
```

The redirect URI for Gitea is `https://coder.example.com/external-auth/gitea/callback`.

### GitHub <a href="#github" id="github"></a>

Use this section as a reference for environment variables to customize your setup or to integrate with an existing GitHub authentication.

For a more complete, step-by-step guide, follow the [configure a GitHub OAuth app](external-authentication.md#configure-a-github-oauth-app) section instead.

```
CODER_EXTERNAL_AUTH_0_ID="primary-github"
CODER_EXTERNAL_AUTH_0_TYPE=github
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_0_REVOKE_URL=https://api.github.com/applications/<CLIENT ID>/grant
```

When configuring your GitHub OAuth application, set the <a href="https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/about-the-user-authorization-callback-url" target="_blank">authorization callback URL</a> as `https://example.com/external-auth/primary-github/callback`, where `primary-github` matches your `CODER_EXTERNAL_AUTH_0_ID` value.

### GitHub Enterprise <a href="#github-enterprise" id="github-enterprise"></a>

GitHub Enterprise requires the following environment variables:

```
CODER_EXTERNAL_AUTH_0_ID="primary-github"
CODER_EXTERNAL_AUTH_0_TYPE=github
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_0_VALIDATE_URL="https://github.example.com/api/v3/user"
CODER_EXTERNAL_AUTH_0_AUTH_URL="https://github.example.com/login/oauth/authorize"
CODER_EXTERNAL_AUTH_0_TOKEN_URL="https://github.example.com/login/oauth/access_token"
CODER_EXTERNAL_AUTH_0_REGEX=^(https?://)?github\.example\.com(/.*)?$
```

The default regex matches only `github.com`, so set `CODER_EXTERNAL_AUTH_0_REGEX` to match your GitHub Enterprise host. Anchor the expression with `^` and `$` as in the example, so that it does not also match a look-alike host such as `github.example.com.attacker.example`.

When configuring your GitHub Enterprise OAuth application, set the <a href="https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/about-the-user-authorization-callback-url" target="_blank">authorization callback URL</a> as `https://example.com/external-auth/primary-github/callback`, where `primary-github` matches your `CODER_EXTERNAL_AUTH_0_ID` value.

### GitLab self-managed <a href="#gitlab-self-managed" id="gitlab-self-managed"></a>

GitLab self-managed requires the following environment variables:

```
CODER_EXTERNAL_AUTH_0_ID="primary-gitlab"
CODER_EXTERNAL_AUTH_0_TYPE=gitlab
# This value is the "Application ID"
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_0_VALIDATE_URL="https://gitlab.example.com/oauth/token/info"
CODER_EXTERNAL_AUTH_0_AUTH_URL="https://gitlab.example.com/oauth/authorize"
CODER_EXTERNAL_AUTH_0_TOKEN_URL="https://gitlab.example.com/oauth/token"
CODER_EXTERNAL_AUTH_0_REVOKE_URL="https://gitlab.example.com/oauth/revoke"
CODER_EXTERNAL_AUTH_0_REGEX=gitlab\.example\.com
```

When <a href="https://docs.gitlab.com/17.5/integration/oauth_provider/" target="_blank">configuring your GitLab OAuth application</a>, set the redirect URI to `https://example.com/external-auth/primary-gitlab/callback`. Note that the redirect URI must include the value of `CODER_EXTERNAL_AUTH_0_ID` (in this example, `primary-gitlab`).

### JFrog Artifactory <a href="#jfrog-artifactory" id="jfrog-artifactory"></a>

Visit the [JFrog Artifactory](/broken/pages/d63f653f3a9922869c1da4dc4427ce63555de3d3) guide for instructions on how to set up for JFrog Artifactory.

## Self-managed Git providers <a href="#self-managed-git-providers" id="self-managed-git-providers"></a>

Use custom authentication and token URLs for self-managed Git provider deployments.

```
CODER_EXTERNAL_AUTH_0_AUTH_URL="https://github.example.com/oauth/authorize"
CODER_EXTERNAL_AUTH_0_TOKEN_URL="https://github.example.com/oauth/token"
CODER_EXTERNAL_AUTH_0_REVOKE_URL="https://github.example.com/oauth/revoke"
CODER_EXTERNAL_AUTH_0_VALIDATE_URL="https://example.com/oauth/token/info"
CODER_EXTERNAL_AUTH_0_REGEX=github\.company\.com
```

{% hint style="info" %}
The `REGEX` variable must be set if using a custom Git domain.
{% endhint %}

## Custom scopes <a href="#custom-scopes" id="custom-scopes"></a>

Optionally, you can request custom scopes:

```
CODER_EXTERNAL_AUTH_0_SCOPES="repo:read repo:write write:gpg_key"
```

## OAuth provider <a href="#oauth-provider" id="oauth-provider"></a>

### Configure a GitHub OAuth app <a href="#configure-a-github-oauth-app" id="configure-a-github-oauth-app"></a>

1.  <a href="https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app" target="_blank">Create a GitHub App</a>

    * Set the authorization callback URL to `https://coder.example.com/external-auth/primary-github/callback`, where `primary-github` is the value you set for `CODER_EXTERNAL_AUTH_0_ID`.
    * Deactivate Webhooks.
    * Enable fine-grained access to specific repositories or a subset of permissions for security.

    <img src="https://coder.com/docs/images/admin/github-app-register.png" alt="Register GitHub App" height="574" width="1172">
2.  Adjust the GitHub app permissions.

    You can use more or fewer permissions than are listed here, this example allows users to clone repositories:

    <img src="https://coder.com/docs/images/admin/github-app-permissions.png" alt="Adjust GitHub App Permissions" height="476" width="1329">

    | Name          | Permission   | Description                                            |
    | ------------- | ------------ | ------------------------------------------------------ |
    | Contents      | Read & Write | Grants access to code and commit statuses.             |
    | Pull requests | Read & Write | Grants access to create and update pull requests.      |
    | Workflows     | Read & Write | Grants access to update files in `.github/workflows/`. |
    | Metadata      | Read-only    | Grants access to metadata written by GitHub Apps.      |
    | Members       | Read-only    | Grants access to organization members and teams.       |
3.  Install the App for your organization. You can grant access to a subset of repositories.

    <img src="https://coder.com/docs/images/admin/github-app-install.png" alt="Install GitHub App" height="897" width="1233">
4.  Make the app installable by other users. In the app's **Advanced** tab, select **Make this GitHub App public**.

    Without this, anyone outside the app's owning account or owning organization gets a GitHub 404 when they select **Link GitHub** in Coder. Each user must also install the app on their own account before linking. To surface an **Install GitHub App** link in the Coder UI, set the following environment variable:

    ```
    CODER_EXTERNAL_AUTH_0_APP_INSTALL_URL=https://github.com/apps/<your-app-slug>/installations/new
    ```

## Multiple External Providers (Premium) <a href="#multiple-external-providers-premium" id="multiple-external-providers-premium"></a>

{% hint style="info" %}
Configuring more than one external authentication provider requires a <a href="https://coder.com/pricing#compare-plans" target="_blank">Premium license</a>. For more details, <a href="https://coder.com/contact" target="_blank">contact your account team</a>.
{% endhint %}

Below is an example configuration with multiple providers:

{% hint style="warning" %}
To support regex matching for paths like `github\.com/org`, add the following `git config` line to the <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/agent#startup_script" target="_blank">Coder agent startup script</a>:

```
git config --global credential.useHttpPath true
```
{% endhint %}

```
# Provider 1) github.com
CODER_EXTERNAL_AUTH_0_ID=primary-github
CODER_EXTERNAL_AUTH_0_TYPE=github
CODER_EXTERNAL_AUTH_0_CLIENT_ID=xxxxxx
CODER_EXTERNAL_AUTH_0_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_0_REGEX=github\.com/org

# Provider 2) github.example.com
CODER_EXTERNAL_AUTH_1_ID=secondary-github
CODER_EXTERNAL_AUTH_1_TYPE=github
CODER_EXTERNAL_AUTH_1_CLIENT_ID=xxxxxx
CODER_EXTERNAL_AUTH_1_CLIENT_SECRET=xxxxxxx
CODER_EXTERNAL_AUTH_1_REGEX=github\.example\.com
CODER_EXTERNAL_AUTH_1_AUTH_URL="https://github.example.com/login/oauth/authorize"
CODER_EXTERNAL_AUTH_1_TOKEN_URL="https://github.example.com/login/oauth/access_token"
CODER_EXTERNAL_AUTH_1_REVOKE_URL="https://github.example.com/login/oauth/revoke"
CODER_EXTERNAL_AUTH_1_VALIDATE_URL="https://github.example.com/api/v3/user"
```

### When Coder can't resolve a single provider <a href="#when-coder-cant-resolve-a-single-provider" id="when-coder-cant-resolve-a-single-provider"></a>

When several providers serve the same Git host, HTTPS Git operations resolve the provider from the workspace template's declared providers, as described in [OAuth (external auth)](external-authentication.md#oauth-external-auth). Coder stops in two cases rather than pick a provider the template didn't ask for. In both, the request fails and `coder gitaskpass` prints a warning and falls back to Git's own credential behavior, so the Git operation prompts for credentials or fails instead of using an unexpected token.

* **Several of the template's declared providers match the host.** Coder can't tell which one the operation needs, so it returns an HTTP 404 naming each match. Give the providers non-overlapping `CODER_EXTERNAL_AUTH_<N>_REGEX` values so that only one matches the host, or fetch a token with an explicit provider ID using `coder external-auth access-token <USER_DEFINED_ID>` in your template's startup script.
* **The template declares a provider that the deployment no longer configures, and none of its other declared providers match the host.** This happens when a provider is renamed or removed after a template started declaring it. Coder returns an HTTP 404 naming the missing provider instead of falling back to a provider the template never declared. A provider that the template declares and the deployment still configures keeps serving its own host, so only the hosts that relied on the missing provider are affected. Restore that provider's configuration, or update the template to declare a provider that the deployment configures.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/external-auth.md" target="_blank">Edit on GitHub</a>
