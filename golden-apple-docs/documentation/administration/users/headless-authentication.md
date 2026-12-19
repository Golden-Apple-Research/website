# Headless authentication

Premium

<details open>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Creating service accounts requires a <a href="https://coder.com/pricing" target="_blank">Premium license</a>.
{% endhint %}

Service accounts are headless user accounts that cannot use the web UI to log in to Coder. This is useful for creating accounts for automated systems, such as continuous integration and continuous delivery (CI/CD) pipelines or for users who only consume Coder via another client/API. Service accounts do not have passwords or associated email addresses.

You must have the User Admin role or above to create service accounts.

## Create a service account <a href="#create-a-service-account" id="create-a-service-account"></a>

{% tabs %}
{% tab title="CLI" %}
Use the `--service-account` flag to create a dedicated service account:

```
coder users create \
  --username="coder-bot" \
  --service-account
```
{% endtab %}

{% tab title="UI" %}
Navigate to **Deployment** > **Users** > **New user**, then select **Service account** as the login type.

<img src="https://coder.com/docs/images/admin/users/headless-user.png" alt="Create a user via the UI" height="1086" width="2362">
{% endtab %}
{% endtabs %}

## Authenticate as a service account <a href="#authenticate-as-a-service-account" id="authenticate-as-a-service-account"></a>

To make API or CLI requests on behalf of the headless user, learn how to [generate API tokens on behalf of a user](api-and-session-tokens.md#generate-a-long-lived-api-token-on-behalf-of-another-user).

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/users/headless-auth.md" target="_blank">Edit on GitHub</a>
