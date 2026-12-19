# OAuth2 provider

<details open>

<summary>On this page</summary>



</details>

{% hint style="info" %}
The OAuth2 provider is off by default. Set `CODER_OAUTH2_PROVIDER_ENABLE=true` to turn it on. The `oauth2` experiment has been removed, and adding `oauth2` to `CODER_EXPERIMENTS` now only logs a warning and does nothing. Switch to `CODER_OAUTH2_PROVIDER_ENABLE=true` instead.
{% endhint %}

Coder can act as an OAuth2 authorization server, allowing third-party applications to authenticate users through Coder and access the Coder API on their behalf. This enables integrations where external applications can leverage Coder's authentication and user management.

## Requirements <a href="#requirements" id="requirements"></a>

* Admin privileges in Coder
* `CODER_OAUTH2_PROVIDER_ENABLE=true` set on the control plane
* HTTPS recommended for production deployments

## Enable OAuth2 provider <a href="#enable-oauth2-provider" id="enable-oauth2-provider"></a>

The provider is off by default. While it is off, the OAuth2 endpoints and discovery documents return 404 and the **OAuth2 applications** page is hidden. Turn it on with the CLI flag:

```
coder server --oauth2-provider-enable
```

Or set the environment variable:

```
CODER_OAUTH2_PROVIDER_ENABLE=true
```

Or set it in the YAML configuration file:

```
oauth2:
  provider:
    enable: true
```

For Kubernetes deployments that use the Helm chart, add the environment variable to `coder.env` in your values file:

```
coder:
  env:
    - name: CODER_OAUTH2_PROVIDER_ENABLE
      value: "true"
```

Existing applications, secrets, and user authorizations are kept while the provider is off and work again when you turn it on. Turning the provider off does not invalidate access tokens it already issued. Those tokens keep authenticating to the regular Coder API while the OAuth2 refresh and revocation endpoints return 404. Treat the setting as a way to stop new authorizations rather than as a way to revoke access, and delete the application before you disable the provider if you need to cut off every user's existing tokens too.

## Create OAuth2 applications <a href="#create-oauth2-applications" id="create-oauth2-applications"></a>

### Create an application in the web UI <a href="#create-an-application-in-the-web-ui" id="create-an-application-in-the-web-ui"></a>

1. Navigate to **Deployment Settings** > **OAuth2 applications**.
2. On the **Applications** tab, select **Add application**.
3. Fill in the application details:
   * **Name**: Your application name
   * **Default callback**: `https://yourapp.example.com/callback` (web) or `myapp://callback` (native/desktop). Select **Add redirect URI** to add another callback Uniform Resource Identifier (URI).
   * **Icon**: Optional icon URL
   * **Allowed scopes**: Optional. Refer to [Scopes](/broken/pages/16f7138cdab444809eae542e36bb9ca3a2bd48ff).
4. Select **Create application**.

Coder creates the application and takes you to its details page, which prompts you to generate a client secret.

### Create an application with the API <a href="#create-an-application-with-the-api" id="create-an-application-with-the-api"></a>

Create an application using the Coder API:

```
curl -X POST \
  -H "Authorization: Bearer $CODER_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Application",
    "redirect_uris": [
      "https://myapp.example.com/callback",
      "http://localhost:8080/callback"
    ],
    "icon": "https://myapp.example.com/icon.png"
  }' \
  "$CODER_URL/api/v2/oauth2-provider/apps"
```

`callback_url` is still accepted and still returned, but it is deprecated: it is equal to the first entry in `redirect_uris`. New scripts should send and read `redirect_uris` instead.

Update an application with `PUT`. Fetch it first and edit the fields you want to change, then send the result back:

```
curl -X PUT \
  -H "Authorization: Bearer $CODER_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Application",
    "redirect_uris": ["https://myapp.example.com/callback"],
    "icon": "https://myapp.example.com/icon.png"
  }' \
  "$CODER_URL/api/v2/oauth2-provider/apps/$APP_ID"
```

`name` is required on every `PUT`, and `icon` is cleared if you leave it out. `redirect_uris` replaces the stored list when present and keeps it when omitted. `scope` is kept when omitted. Refer to [Scopes](/broken/pages/16f7138cdab444809eae542e36bb9ca3a2bd48ff) for how to change it.

Add an optional `scope` field to restrict which scopes the application's clients can request. Refer to [Scopes](/broken/pages/16f7138cdab444809eae542e36bb9ca3a2bd48ff) for how the allowlist is applied and how to change it later.

Generate a client secret:

```
curl -X POST \
  -H "Authorization: Bearer $CODER_SESSION_TOKEN" \
  "$CODER_URL/api/v2/oauth2-provider/apps/$APP_ID/secrets"
```

The response includes `client_secret_full`, the plaintext secret. Save it now: later reads of this application return only a truncated version.

Every client, whichever method you used to create its application, must complete Proof Key for Code Exchange (PKCE) to exchange a code for a token. Refer to [Authorization code flow](/broken/pages/b6379d5cefd50fc5c0514b5663c16a2ab31e8a30#authorization-code-flow) before you start integrating.

## Dynamic Client Registration <a href="#dynamic-client-registration" id="dynamic-client-registration"></a>

Dynamic Client Registration, defined in <a href="https://datatracker.ietf.org/doc/html/rfc7591" target="_blank">Request for Comments (RFC) 7591</a>, lets a client register itself against `/oauth2/register` instead of an admin creating the application manually. It's **disabled by default**. An owner must turn it on before any client can self-register.

Change the setting in the web UI:

1. Navigate to **Deployment Settings** > **OAuth2 applications**.
2. Select the **Settings** tab.
3. Select **Enable** or **Disable** next to **Dynamic Client Registration**.

Enabling asks you to confirm first. Disabling does not. The tab is linkable directly at `https://$CODER_ACCESS_URL/deployment/oauth2-provider/apps?tab=settings`.

Viewing the tab requires permission to view deployment configuration, and changing the setting requires permission to edit it. Without edit permission the button is present but inactive, and the page says why.

Check or change the setting with the CLI:

```
coder oauth2-provider dcr enable
coder oauth2-provider dcr disable
```

Or with the management API:

```
curl -X PUT \
  -H "Authorization: Bearer $CODER_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"dynamic_client_registration_enabled": true}' \
  "$CODER_URL/api/v2/oauth2-provider/settings"
```

```
curl -H "Authorization: Bearer $CODER_SESSION_TOKEN" \
  "$CODER_URL/api/v2/oauth2-provider/settings"
```

Disabling only blocks _new_ self-registrations. Applications that already registered while it was enabled keep authorizing and exchanging tokens normally. Disabling does not revoke or otherwise affect them.

An application can list several `redirect_uris`, whether it registered itself or an admin created it. A request can present any of them, and the code it receives can only be exchanged with that same URI. The first entry is the primary callback: it is what the web UI shows for the application, and what a request that omits `redirect_uri` is sent to. An admin can edit the list through the management API, and a self-registered client can update its own list with its registration access token. The admin `PUT` also validates the stored name, so a self-registered client whose name has leading or trailing whitespace can only be updated with its registration access token.

## Learn more <a href="#learn-more" id="learn-more"></a>

* [Integration patterns](/broken/pages/b6379d5cefd50fc5c0514b5663c16a2ab31e8a30): client authentication methods, the PKCE flow, and discovery endpoints
  * [Client authentication methods](/broken/pages/b6379d5cefd50fc5c0514b5663c16a2ab31e8a30#client-authentication-methods)
  * [Authorization code flow](/broken/pages/b6379d5cefd50fc5c0514b5663c16a2ab31e8a30#authorization-code-flow)
  * [Discovery endpoints](/broken/pages/b6379d5cefd50fc5c0514b5663c16a2ab31e8a30#discovery-endpoints)
* [Scopes](/broken/pages/16f7138cdab444809eae542e36bb9ca3a2bd48ff): how access is bounded
* [Token management](/broken/pages/c05d2c575fa4451fcc9ce2bab89396aeba197cc4): refresh, revocation, and deletion
  * [Refresh tokens](/broken/pages/c05d2c575fa4451fcc9ce2bab89396aeba197cc4#refresh-tokens)
  * [Revoke a token](/broken/pages/c05d2c575fa4451fcc9ce2bab89396aeba197cc4#revoke-a-token)
  * [Revoke your authorization](/broken/pages/c05d2c575fa4451fcc9ce2bab89396aeba197cc4#revoke-your-authorization-for-an-application)
  * [Delete an application](/broken/pages/c05d2c575fa4451fcc9ce2bab89396aeba197cc4#delete-an-application)
* [Callback URL schemes](/broken/pages/9bea2393508e856e48480743ac5b02572c2fb7c4): accepted redirect URIs
* [Troubleshooting](/broken/pages/80e95e3d39821590e19e5a2ebffcc4f8bd4614c6): look up an error by its exact code or message
* [Security and limitations](/broken/pages/65a24361153af7b5a46e658e1949142b08a9b344): security considerations and current limitations
  * [Security considerations](/broken/pages/65a24361153af7b5a46e658e1949142b08a9b344#security-considerations)
  * [Limitations](/broken/pages/65a24361153af7b5a46e658e1949142b08a9b344#limitations)
* Check [External Authentication](../external-authentication.md) for configuring Coder as an OAuth2 client
* Review the [API Reference](../../reference/rest-api/) for complete endpoint documentation

## Feedback <a href="#feedback" id="feedback"></a>

Report issues and feedback through <a href="https://github.com/coder/coder/issues" target="_blank">GitHub Issues</a> with the `oauth2` label.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/integrations/oauth2-provider/index.md" target="_blank">Edit on GitHub</a>
