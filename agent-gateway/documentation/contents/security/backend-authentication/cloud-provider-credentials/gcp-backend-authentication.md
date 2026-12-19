# GCP backend authentication

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Authenticate to Google Cloud Platform (GCP) backends from the gateway using GCP authentication.

Configure authentication for backends in Google Cloud Platform (GCP) with an AgentgatewayPolicy.

By default, the proxy uses ambient credentials from the cluster provider environment, such as <a href="https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity" target="_blank">Workload Identity on GKE</a>, or the `GOOGLE_APPLICATION_CREDENTIALS` environment variable set to a service account key file. To use token-based credentials, apply an AgentgatewayPolicy with GCP auth to your backend.

## Before you begin

1. Set up an [agentgateway proxy](../../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../../install/sample-app.md).

## Configure GCP backend authentication

Create an AgentgatewayPolicy that uses GCP authentication to sign requests to your backend.

For **access token** authentication (used for most GCP services):

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: gcp-backend-auth
  namespace: agentgateway-system
spec:
  targetRefs:
    - group: agentgateway.dev
      kind: AgentgatewayBackend
      name: my-gcp-backend
  backend:
    auth:
      gcp:
        type: AccessToken
EOF
```

For **ID token** authentication (used for Cloud Run and other audience-based services):

```yaml
kubectl apply -f- <<EOF
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: gcp-backend-auth
  namespace: agentgateway-system
spec:
  targetRefs:
    - group: agentgateway.dev
      kind: AgentgatewayBackend
      name: my-gcp-backend
  backend:
    auth:
      gcp:
        type: IdToken
        audience: "https://my-cloudrun-service-xyz.run.app"
EOF
```

| Field                       | Description                                                                                                            |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `backend.auth.gcp.type`     | The type of token to generate. `AccessToken` is used for most GCP services; `IdToken` is used for Cloud Run.           |
| `backend.auth.gcp.audience` | Explicit `aud` claim for the ID token. Only valid with `IdToken` type. Derived from the backend hostname when omitted. |

To send the Google token in a different header, such as `Proxy-Authorization`, use `backend.auth.credentials[].gcp`. Google Cloud Identity-Aware Proxy (IAP) accepts that header. For more information, see [Send more than one credential](../static-keys-and-passthrough.md#send-more-than-one-credential).

To use a service account key instead of ambient credentials, set `backend.auth.gcp.secretRef` to a Secret key that contains the Google credential JSON. If the JSON is malformed or incomplete, the controller accepts the policy with a non-fatal warning. The policy status can still report `Valid`. Requests to the backend that uses the invalid credential fail closed with `backend authentication failed`, and the proxy logs record `GCP credential configuration is invalid`. Routes to other backends keep serving, and warning and response messages do not include values from the credential JSON.

## Cleanup

```sh
kubectl delete AgentgatewayPolicy gcp-backend-auth -n agentgateway-system
```

[AWS backend authentication](aws-backend-authentication.md)[Azure backend authentication](/broken/pages/292c534e561a8c48c1df3857e7f9e8f0363377d7)
