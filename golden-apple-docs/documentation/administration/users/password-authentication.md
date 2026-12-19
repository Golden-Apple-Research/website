# Password authentication

<details open>

<summary>On this page</summary>



</details>

Coder has password authentication enabled by default. The account created during setup is a username/password account.

## Disable password authentication <a href="#disable-password-authentication" id="disable-password-authentication"></a>

To disable password authentication, use the [`CODER_DISABLE_PASSWORD_AUTH`](../../reference/command-line/coder-server.md#--disable-password-auth) flag on the control plane.

This blocks password sign-in and password resets for all users, including owners. Before you enable it, make sure at least one owner can sign in through your identity provider.

## Restore the `Owner` user <a href="#restore-the-owner-user" id="restore-the-owner-user"></a>

If you remove the admin user account (or forget the password), you can run the [`coder server create-admin-user`](/broken/pages/2ecd80b10a4e3c4b93776d2ad8e2945bd4ff0344)command on your server. If password authentication is disabled, unset `CODER_DISABLE_PASSWORD_AUTH` and restart the server first, or the new admin will not be able to sign in.

{% hint style="warning" %}
You must run this command on the same machine running the control plane. If you are running Coder on Kubernetes, this means using <a href="https://kubernetes.io/docs/reference/kubectl/generated/kubectl_exec/" target="_blank">kubectl exec</a> to exec into the pod.
{% endhint %}

## Reset a user's password <a href="#reset-a-users-password" id="reset-a-users-password"></a>

An admin must reset passwords on behalf of users. This can be done in the web UI in the Users page or CLI: [`coder reset-password`](/broken/pages/cbe472abf0529e6b8cafc3e0c156ddcea0d3d3af)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/users/password-auth.md" target="_blank">Edit on GitHub</a>
