# Backend authentication

Attach the gateway’s own credential to requests that it forwards to a backend.

Backend authentication is how the gateway proves its own identity to an upstream service. Client authentication is the opposite direction: how a client proves its identity to the gateway. The two are separate settings, and most routes need both.

A request therefore carries up to two credentials at different points in its life. The client sends one to the gateway, and the gateway sends a different one to the backend. What connects them is that the client credential is often what the gateway uses to get the backend credential.

## Choose a method

Start from what the upstream expects, not from what the client sends.

| The upstream expects                                                               | Use                            | Where the credential comes from                                   |
| ---------------------------------------------------------------------------------- | ------------------------------ | ----------------------------------------------------------------- |
| A fixed API key or token                                                           | **Static key**                 | A value that you configure, or a Secret or file that you control  |
| The JWT that the client already sent                                               | **Passthrough**                | The token that a JWT authentication policy on the route validated |
| A token issued by AWS, Azure, or Google Cloud                                      | **Cloud provider credentials** | The cloud provider, in exchange for the gateway’s own identity    |
| A GitHub Copilot token                                                             | **Cloud provider credentials** | A Kubernetes Secret, or local token discovery in standalone mode  |
| A JWT signed by your private key, fresh on every request                           | **Signed JWT**                 | The gateway signs one per request from a key that you supply      |
| A narrower token, derived from the client’s credential at one authorization server | **OAuth token exchange**       | An authorization server, in exchange for the client credential    |
| A token from an authorization server that did not authenticate the user            | **Cross App Access**           | Two authorization servers, across a trust boundary                |

The families in more detail:

* **Static key.** The simplest case, and the right one whenever the backend issues you a long-lived credential. Prefer a Secret or a file over an inline value, so that the credential is not stored in the configuration.
* **Passthrough.** Sends the client JWT on to the backend unchanged. Use it when the backend validates the same JWT that the gateway validated, such as two services that trust the same issuer.
* **Cloud provider credentials.** The gateway authenticates as itself, using the identity of the workload it runs as. This is the method to reach for on a managed cluster, because it needs no stored secret: the cloud supplies the identity and the gateway exchanges it for a token. Each provider also accepts an explicit credential when the ambient identity is not the one you want.
* **Signed JWT.** For an upstream that rejects durable credentials outright and wants a fresh keypair-signed JWT on each call. The Snowflake SQL API is the common example.
* **OAuth token exchange.** Narrows or re-scopes the client’s credential. Use it when the client identity should reach the backend, but not the client’s original token, and when one authorization server can issue the new token.
* **Cross App Access.** Token exchange across a trust boundary, using the OAuth Identity Assertion Authorization Grant. The identity provider that authenticated the user and the authorization server that guards the resource are different parties, so the gateway performs two exchanges and holds a client registration at each. For a single-leg exchange, use OAuth token exchange instead.

Availability and configuration vary by mode and version. For example, Signed JWT arrived in 1.5.x. For the full matrix, see [Method availability](./#method-availability-and-field-differences).

To use [GitHub Copilot](/broken/pages/a25fd3f4b08e43054230186d81aacabaf3d8c8e6) in Kubernetes, store the token in a Secret and reference it from the backend with `policies.auth.secretRef`.

## Combine methods

A policy sets **at most one** of the methods above. They are alternatives, not layers, and configuring two is rejected rather than applied in some order.

One mechanism is additive. A `credentials` list injects extra credentials, each to its own location, and it works either on its own or alongside a primary method. Use it for an upstream that wants two credentials on the same request, such as a bearer token and a subscription key.

## Backend authentication and client authentication

The two directions interact in one way that is easy to miss: **a client authentication policy removes the credential it validates.**

A JWT, API key, or basic auth policy reads the client credential from a location, validates it, and then strips it from the request so that the backend does not see it. A credential that the policy reads with a CEL expression is the exception, as described in [Credentials that a CEL expression reads](./#expression-location). Stripping the credential is usually what you want. It also means the credential is gone by the time backend authentication runs, which matters for two of the methods:

* **Passthrough puts a JWT back.** The method re-sends the token that a JWT authentication policy on the route validated. An API key or basic auth credential stays stripped. On a route with no client authentication policy, passthrough does nothing because nothing removed the credential in the first place.
* **Token exchange and Cross App Access read the request.** Both take the subject token from a location on the incoming request, defaulting to the `Authorization` header with a `Bearer` prefix. If a client authentication policy on the same route has already stripped that header, the exchange finds nothing to exchange.

{% hint style="warning" %}
Do not point a client authentication policy and a token exchange at the same location. The JWT policy validates the token and strips it, the exchange then has no subject token, and the request fails with a `400` and a body of `invalid request`. The policy status looks healthy, and the reason appears only in the gateway log at debug level.

```
debug http::auth::oauth oauth token exchange subject token missing source=Header { name: "authorization", prefix: Some("Bearer ") }
```

Any of the following fixes it.

* **Read the validated token instead of the header.** Set the exchange’s `subjectToken.source.expression` to the `jwt.rawToken.unredacted()` CEL expression, which reads the token from the JWT policy’s own result rather than from the request.
* **Move one of the two locations.** Read the client credential from a different header in the client authentication policy, or point `subjectToken.source` at wherever the credential actually is.
* **Keep the credential in place.** Set `preserveToken: true` on the client authentication policy so that it leaves the validated token where it found it, and the exchange reads it as usual. The token then stays in the request for every policy that runs later, so prefer one of the other two options when only the exchange needs it.
{% endhint %}

The other methods do not read the client credential at all, so they compose with any client authentication policy without further thought.

### Credentials that a CEL expression reads

The gateway strips a validated credential only from a `header`, `queryParameter`, or `cookie` location. When a JWT, API key, or basic auth policy reads the credential with a CEL `expression` location, an expression can read any part of the request, so the location to remove is not known. The credential stays in the request, and the backend receives the credential. The same is true for an `expression` source in the `subjectToken` of a token exchange or Cross App Access, and in the `actorToken` of a token exchange.

To keep a client authentication credential from the backend, read it from a `header` location if the expression reads only one header. Otherwise, remove the header with a request transformation, as in the following example. The client authentication policy validates the credential before the transformation removes the header, so a request with a missing or invalid credential still fails with a `401` response.

The following example updates the `apikey-auth` policy from the API key authentication guide, so that the policy reads the key with a CEL expression and removes the header.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: apikey-auth
  namespace: agentgateway-system
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: Gateway
    name: agentgateway-proxy
  traffic:
    apiKeyAuthentication:
      mode: Strict
      configMapSelector:
        matchLabels:
          app: httpbin
      location:
        expression: 'request.headers["x-api-key"]'
    transformation:
      request:
        remove:
        - x-api-key
```

| Field                                              | Description                                                                                                                                                                      |
| -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `traffic.apiKeyAuthentication.location.expression` | The CEL expression that reads the API key from the request. In this example, the expression reads the `x-api-key` header. The gateway validates the key, but does not remove it. |
| `traffic.transformation.request.remove`            | The request headers that the gateway removes before it forwards the request. List each header that the expression reads.                                                         |

For a token exchange or Cross App Access, do not remove the header with a route or gateway transformation. Those transformations run before the exchange, so the exchange finds no token and the request fails with a `400` response. Instead, read the token from a `header` source, or remove the header with a backend transformation, which runs after the exchange. To add a backend transformation, set `backend.transformation.request.remove` in an AgentgatewayPolicy that targets the backend.

## Backend authentication is not authorization

Backend authentication decides **what credential the gateway sends**. It does not decide **who is allowed through**. A route that attaches a static key to every backend request still forwards every request that reaches it.

To decide which callers are allowed, and which tools or models they may reach, use an authorization policy alongside backend authentication. The two are complementary: authorization runs on the way in, backend authentication on the way out.

## Configure backend authentication

In Kubernetes, backend authentication is the `auth` field of a backend policy. Three resources carry it, and they are not interchangeable.

Review the following example configuration.

```yaml
# Attach a policy to a backend, a route, or a gateway.
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
spec:
  targetRefs:
  - group: agentgateway.dev
    kind: AgentgatewayBackend
    name: my-backend
  backend:
    auth:
      secretRef:
        name: my-credentials
---
# Or set the credential inline on the backend that uses it.
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
spec:
  static:
    host: my-backend.example.com
    port: 80
  policies:
    auth:
      secretRef:
        name: my-credentials
```

| Resource            | Field                | Methods available                                  |
| ------------------- | -------------------- | -------------------------------------------------- |
| AgentgatewayPolicy  | `spec.backend.auth`  | All methods.                                       |
| AgentgatewayBackend | `spec.policies.auth` | All methods.                                       |
| AgentgatewayModel   | `spec.policies.auth` | All methods except `crossAppAccess` and `jwtSign`. |

Choose the AgentgatewayPolicy resource when one credential serves several backends, or when you want to attach the credential higher up, such as to a route or a gateway. Choose the inline `spec.policies.auth` field when the credential belongs to exactly one backend or model. For how the controller resolves a policy that targets more than one level, see [Targeting and merging](../../about/policies/targeting-and-merging.md).

{% hint style="warning" %}
A policy that targets an AgentgatewayBackend takes effect only if a route forwards traffic to that backend. If no route does, the policy reports `Attached=False` with the message `Policy is not attached`, and the gateway sends no credential. The `backendRefs` entry of the HTTPRoute must name the AgentgatewayBackend, not the Kubernetes Service behind it.
{% endhint %}

## Where the credential comes from

Every method except `key` and `passthrough` reads its credential from a Kubernetes Secret, through a `secretRef` field. The default resolver reads a specific key from the Secret, and the key differs by method.

| Field                        | Keys that the resolver reads                                                |
| ---------------------------- | --------------------------------------------------------------------------- |
| `auth.secretRef`             | `Authorization`. Set `secretRef.key` to read a different key.               |
| `auth.aws.secretRef`         | `accessKey` and `secretKey`, plus `sessionToken` for temporary credentials. |
| `auth.azure.secretRef`       | `clientID`, `tenantID`, and `clientSecret`.                                 |
| `auth.gcp.secretRef`         | `credentials.json`. Set `secretRef.key` to read a different key.            |
| `auth.jwtSign.signingKeyRef` | `signingKey`.                                                               |

The Secret must be in the same namespace as the policy or backend that names it.

The cloud methods do not need a Secret at all. When you omit `secretRef`, the gateway uses the ambient identity of the pod that it runs in, such as a Google service account through Workload Identity on GKE, an IAM role for a service account on EKS, or an Azure workload identity on AKS. Running without a long-lived secret is the recommended setup for each cloud, and each provider page describes the resolution order that the gateway follows.

## Next

Each method has its own page.

| Method                                                   | Page                                                                           |
| -------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Static keys, Secrets, passthrough, and extra credentials | [Static keys and passthrough](static-keys-and-passthrough.md)                  |
| AWS, Azure, and Google Cloud                             | [Cloud provider credentials](cloud-provider-credentials/)                      |
| Signed JWT                                               | [Signed JWT (jwtSign)](/broken/pages/2a5f5c660f766cdda1bb0241d24ce00b70f584c0) |
| Token exchange, including Cross App Access               | [Token exchange](/broken/pages/e0688e7c6dc31bc6ddd868d4233a9d682d7a79a0)       |

For the client side of authentication, see [JWT auth](/broken/pages/bdb5453b2949f00e0cb146aa9c407f708b4b4c6e) and [API key auth](/broken/pages/9457e6dcafdc40896ac60a0394fa2d79cd180a1f). To control which callers are allowed through, see [Authorization](/broken/pages/6ace62767ffe536e8dc64289140a3d895398b2e4).

## Method availability and field differences

The standalone binary and Kubernetes configure the same features, but they do not use the same field names, and in several places they do not use the same shape either. Expand the following section before you copy a configuration block from one mode to the other.

<details>

<summary><strong>Compare the standalone binary and Kubernetes</strong></summary>

Which methods each mode supports:

| Method               | Standalone                    | Kubernetes                                           |
| -------------------- | ----------------------------- | ---------------------------------------------------- |
| Static key           | `key`                         | `key` or `secretRef`                                 |
| Passthrough          | `passthrough`                 | `passthrough`                                        |
| AWS                  | `aws`                         | `aws`                                                |
| Azure                | `azure`                       | `azure`                                              |
| Google Cloud         | `gcp`                         | `gcp`                                                |
| GitHub Copilot       | `backendAuth: copilot`        | `ai.provider.copilot` with `policies.auth.secretRef` |
| Signed JWT           | `jwtSign`, in 1.5.x and later | `jwtSign`, in 1.5.x and later                        |
| OAuth token exchange | `oauthTokenExchange`          | `oauthTokenExchange`                                 |
| Cross App Access     | `crossAppAccess`              | `crossAppAccess`                                     |
| Extra credentials    | `credentials`                 | `credentials`                                        |

Where the two differ in shape:

| Concern                            | Standalone                                                                         | Kubernetes                                                   |
| ---------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Field that holds the settings      | `policies.backendAuth`                                                             | `spec.backend.auth` or `spec.policies.auth`                  |
| Static key                         | `key.value`, either inline or `{file: <path>}`                                     | `key`, an inline string                                      |
| Credential from a Secret           | Not available. Read the value from a file instead.                                 | `secretRef`                                                  |
| Credential location                | Nested under the method, such as `key.location`                                    | A sibling field, `auth.location`                             |
| Methods that accept `location`     | Every method that writes a credential                                              | `key`, `secretRef`, and `passthrough` only                   |
| Entry in the `credentials` list    | `location` and `key`                                                               | `location` and `secretRef`                                   |
| Google token type                  | `accessToken` and `idToken`                                                        | `AccessToken` and `IdToken`                                  |
| Azure credential source            | Nested under `explicitConfig`, plus an `implicit` and a `developerImplicit` method | Set directly on `azure`, with no `developerImplicit` method  |
| OAuth client authentication method | `clientSecretBasic`, `clientSecretPost`, and `privateKeyJwt`                       | `ClientSecretBasic`, `ClientSecretPost`, and `PrivateKeyJwt` |
| Signing key for `jwtSign`          | `signingKey`, either the PEM text or `{file: <path>}`                              | `signingKeyRef`, a Secret reference                          |

The capitalization differences are enforced, not cosmetic. The standalone binary rejects `AccessToken`, and the custom resources reject `accessToken`. A wrong case fails validation rather than falling back to a default.

</details>

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Static keys and passthrough</strong></td><td>Send a static credential to a backend, forward the credential that the client sent, or add extra …</td><td><a href="static-keys-and-passthrough.md">static-keys-and-passthrough.md</a></td></tr><tr><td><strong>Cloud provider credentials</strong></td><td>Authenticate to AWS, Azure, Google Cloud, or GitHub Copilot from the gateway.</td><td><a href="cloud-provider-credentials/">cloud-provider-credentials</a></td></tr><tr><td><strong>Signed JWT (jwtSign)</strong></td><td>Sign a short-lived JWT with your own private key on every request to a backend.</td><td><a href="/broken/pages/2a5f5c660f766cdda1bb0241d24ce00b70f584c0">Broken link</a></td></tr><tr><td><strong>Token exchange</strong></td><td>Exchange the token that a client sends to the gateway for a token that the backend accepts, by …</td><td><a href="/broken/pages/e0688e7c6dc31bc6ddd868d4233a9d682d7a79a0">Broken link</a></td></tr></tbody></table>

[BackendTLS](../backendtls.md)[Authentication](/broken/pages/78d2da29b00a1d80515e145da65950f9d77fd7e5)
