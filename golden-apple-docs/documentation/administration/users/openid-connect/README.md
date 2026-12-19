# OpenID Connect

<details>

<summary>On this page</summary>



</details>

The following steps through how to integrate any OpenID Connect provider (Okta, Active Directory, and so on) to Coder.

## Set Redirect URI with your OIDC provider <a href="#step-1-set-redirect-uri-with-your-oidc-provider" id="step-1-set-redirect-uri-with-your-oidc-provider"></a>

Your OpenID Connect (OIDC) provider will ask you for the following parameter:

* **Redirect URI**: Set to the Uniform Resource Identifier (URI) `https://coder.domain.com/api/v2/users/oidc/callback`

## Configure Coder with the OpenID Connect credentials <a href="#step-2-configure-coder-with-the-openid-connect-credentials" id="step-2-configure-coder-with-the-openid-connect-credentials"></a>

Set the following environment variables on your Coder deployment and restart Coder:

```
CODER_OIDC_ISSUER_URL="https://issuer.corp.com"
CODER_OIDC_EMAIL_DOMAIN="your-domain-1,your-domain-2"
CODER_OIDC_CLIENT_ID="533...des"
CODER_OIDC_CLIENT_SECRET="G0CSP...7qSM"
```

## OIDC Claims <a href="#oidc-claims" id="oidc-claims"></a>

When a user logs in for the first time via OIDC, Coder will merge both the claims from the ID token and the claims obtained from hitting the upstream provider's `userinfo` endpoint, and use the resulting data as a basis for creating a new user or looking up an existing user.

To troubleshoot claims, set `CODER_LOG_FILTER=".*got oidc claims.*"` and follow the logs while signing in via OIDC as a new user. Coder will log the claim fields returned by the upstream identity provider in a message containing the string `got oidc claims`, as well as the user info returned.

{% hint style="info" %}
If you need to make sure that Coder only uses information from the ID token and does not hit the UserInfo endpoint, you can set the configuration option `CODER_OIDC_IGNORE_USERINFO=true`.
{% endhint %}

### Email Addresses <a href="#email-addresses" id="email-addresses"></a>

By default, Coder will look for the OIDC claim named `email` and use that value for the newly created user's email address.

If your upstream identity provider users a different claim, you can set `CODER_OIDC_EMAIL_FIELD` to the desired claim.

{% hint style="info" %}
If this field is not present, Coder will attempt to use the claim field configured for `username` as an email address. If this field is not a valid email address, OIDC logins will fail.
{% endhint %}

### Email Address Verification <a href="#email-address-verification" id="email-address-verification"></a>

Coder requires all OIDC email addresses to be verified by default. The identity provider must send the `email_verified` claim with the value `true`. Coder also accepts the string form of `true`, such as `"true"`. Some identity providers omit this claim. If the claim is missing, Coder rejects the login unless you disable this check with the following setting:

```
CODER_OIDC_IGNORE_EMAIL_VERIFIED=true
```

{% hint style="info" %}
This will cause Coder to implicitly treat all OIDC emails as "verified", regardless of what the upstream identity provider says.
{% endhint %}

### Usernames <a href="#usernames" id="usernames"></a>

When a new user logs in via OIDC, Coder will by default use the value of the claim field named `preferred_username` as the username.

If your upstream identity provider uses a different claim, you can set `CODER_OIDC_USERNAME_FIELD` to the desired claim.

{% hint style="info" %}
If this claim is empty, the email address will be stripped of the domain, and become the username (for example, `example@coder.com` becomes `example`). To avoid conflicts, Coder might also append a random word to the resulting username.
{% endhint %}

## OIDC Login Customization <a href="#oidc-login-customization" id="oidc-login-customization"></a>

If you'd like to change the OpenID Connect button text and/or icon, you can configure them like so:

```
CODER_OIDC_SIGN_IN_TEXT="Sign in with Gitea"
CODER_OIDC_ICON_URL=https://gitea.io/images/gitea.png
```

To change the icon and text above the OpenID Connect button, see application name and logo url in [appearance](../../configure-control-plane-access/appearance.md) settings.

## Configure Refresh Tokens <a href="#configure-refresh-tokens" id="configure-refresh-tokens"></a>

By default, OIDC access tokens typically expire after a short period. This is typically after one hour, but varies by provider.

Without refresh tokens, users will be automatically logged out when their access token expires.

Follow [Configure OIDC Refresh Tokens](configure-oidc-refresh-tokens.md) for provider-specific steps.

The general steps to configure persistent user sessions are:

1.  Configure your Coder OIDC settings:

    For most providers, add the `offline_access` scope:

    ```
    CODER_OIDC_SCOPES=openid,profile,email,offline_access
    ```

    For Google, add auth URL parameters (`CODER_OIDC_AUTH_URL_PARAMS`) too:

    ```
    CODER_OIDC_SCOPES=openid,profile,email
    CODER_OIDC_AUTH_URL_PARAMS='{"access_type": "offline", "prompt": "consent"}'
    ```
2. Configure your identity provider to issue refresh tokens.
3. After configuration, have users log out and back in once to obtain refresh tokens

{% hint style="warning" %}
Misconfigured refresh tokens can lead to frequent user authentication prompts.
{% endhint %}

## Disable Built-in Authentication <a href="#disable-built-in-authentication" id="disable-built-in-authentication"></a>

To remove email and password login, set the following environment variable on your Coder deployment:

```
CODER_DISABLE_PASSWORD_AUTH=true
```

## SCIM <a href="#scim" id="scim"></a>

{% hint style="warning" %}
System for Cross-domain Identity Management (SCIM) is a Premium feature (<a href="https://coder.com/pricing#compare-plans" target="_blank">learn more</a>).

Coder's SCIM 2.0 implementation is not a fully certified or guaranteed implementation of the <a href="https://datatracker.ietf.org/doc/html/rfc7644" target="_blank">SCIM 2.0 specification</a>. It is intended to cover common user provisioning and deprovisioning flows with the major identity providers (Okta, Microsoft Entra ID, and so on). Specific attributes, endpoints, or behaviors required by your IdP might not be supported, and compatibility might change between releases. If you depend on a specific SCIM behavior, <a href="https://coder.com/contact" target="_blank">contact us</a> before rolling it out broadly. See <a href="https://github.com/coder/coder/issues/15830" target="_blank">coder/coder#15830</a> for tracked gaps and ongoing work.
{% endhint %}

Coder supports user provisioning and deprovisioning via SCIM 2.0 with header authentication. Upon deactivation, users are [suspended](../#suspend-a-user) and are not deleted. [Configure](../../configure-control-plane-access/) your SCIM application with an auth key and supply it to the control plane.

```
CODER_SCIM_AUTH_HEADER="your-api-key"
```

### SCIM 2.0 handler <a href="#scim-20-handler" id="scim-20-handler"></a>

Coder includes an opt-in SCIM 2.0 handler that follows <a href="https://datatracker.ietf.org/doc/html/rfc7644" target="_blank">Request for Comments (RFC) 7644</a> and has been verified against an external SCIM 2.0 compliance suite. It supports the following:

* User provisioning and deprovisioning
* User listing

To opt in, set:

```
CODER_SCIM_USE_LEGACY=false
```

This is also available as the `--scim-use-legacy` server flag and the `scimUseLegacy` YAML option. Changing it requires a restart of the control plane.

Behavior notes:

* Coder never hard-deletes users. `DELETE /scim/v2/Users/{id}` and deactivation (`active: false`) both [suspend](../#suspend-a-user) the user.
* Re-activating or re-creating a previously suspended user places them in the dormant state, and they become active again on their next login.
* Usernames are immutable. Coder does not change `userName` through `PUT` or `PATCH`. A `PUT` request that changes `userName` returns a 400 error.

The SCIM 2.0 handler will eventually become the default behavior.

## TLS <a href="#tls" id="tls"></a>

If your OpenID Connect provider requires client TLS certificates for authentication, you can configure them like so:

```
CODER_TLS_CLIENT_CERT_FILE=/path/to/cert.pem
CODER_TLS_CLIENT_KEY_FILE=/path/to/key.pem
```

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Group Sync](../idp-sync.md)
* [Groups & Roles](../groups-and-roles.md)
* [Configure OIDC Refresh Tokens](configure-oidc-refresh-tokens.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/users/oidc-auth/index.md" target="_blank">Edit on GitHub</a>
