# Google authentication (OIDC)

<details open>

<summary>On this page</summary>



</details>

This guide shows how to configure Coder to authenticate users with Google using OpenID Connect (OIDC).

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* A Google Cloud project with the OAuth consent screen configured
* Permission to create OAuth 2.0 Client IDs in Google Cloud

## Create an OAuth client in Google Cloud <a href="#step-1-create-an-oauth-client-in-google-cloud" id="step-1-create-an-oauth-client-in-google-cloud"></a>

1. Open Google Cloud Console → APIs & Services → Credentials → Create Credentials → OAuth client ID.
2. Application type: Web application.
3. Authorized redirect Uniform Resource Identifiers (URIs): add your Coder callback URL:
   * `https://coder.example.com/api/v2/users/oidc/callback`
4. Save and note the Client ID and Client secret.

## Configure Coder OIDC for Google <a href="#step-2-configure-coder-oidc-for-google" id="step-2-configure-coder-oidc-for-google"></a>

Set the following environment variables on your Coder deployment and restart Coder:

```
CODER_OIDC_ISSUER_URL=https://accounts.google.com
CODER_OIDC_CLIENT_ID=<client id>
CODER_OIDC_CLIENT_SECRET=<client secret>
# Restrict to one or more email domains (comma-separated)
CODER_OIDC_EMAIL_DOMAIN="example.com"
# Standard OIDC scopes for Google
CODER_OIDC_SCOPES=openid,profile,email
# Optional: customize the login button
CODER_OIDC_SIGN_IN_TEXT="Sign in with Google"
CODER_OIDC_ICON_URL=/icon/google.svg
```

{% hint style="info" %}
The redirect URI must exactly match what you configured in Google Cloud.
{% endhint %}

## Enable refresh tokens (recommended) <a href="#enable-refresh-tokens-recommended" id="enable-refresh-tokens-recommended"></a>

Google uses auth URL parameters to issue refresh tokens. Configure:

```
# Keep standard scopes
CODER_OIDC_SCOPES=openid,profile,email
# Add Google-specific auth URL params
CODER_OIDC_AUTH_URL_PARAMS='{"access_type": "offline", "prompt": "consent"}'
```

After changing settings, users must log out and back in once to obtain refresh tokens.

Learn more in [Configure OIDC refresh tokens](configure-oidc-refresh-tokens.md).

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

* "invalid redirect\_uri": make sure the redirect URI in Google Cloud matches `https://<your-coder-host>/api/v2/users/oidc/callback`.
* Domain restriction: if users from unexpected domains can log in, verify `CODER_OIDC_EMAIL_DOMAIN`.
* Claims: to inspect claims returned by Google, see guidance in the [OIDC overview](./#oidc-claims).

## See also <a href="#see-also" id="see-also"></a>

* [OIDC overview](./)
* [Configure OIDC refresh tokens](configure-oidc-refresh-tokens.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/users/oidc-auth/google.md" target="_blank">Edit on GitHub</a>
