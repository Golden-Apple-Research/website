# Cloud provider credentials

Authenticate to AWS, Azure, Google Cloud, or GitHub Copilot from the gateway.

Some backends do not accept a credential that you can hold. A managed cloud service issues its own short-lived tokens, and it expects the caller to prove an identity that the cloud itself recognizes. The AWS, Azure, and Google Cloud methods cover that case: the gateway authenticates as itself and exchanges its own identity for a token that the service accepts. The GitHub Copilot method works differently, because the gateway sends an existing Copilot token instead of exchanging an identity.

## When to use a provider method

Use a provider method when the backend is an AWS, Azure, or Google Cloud service, or the GitHub Copilot API. Use a [static key](../static-keys-and-passthrough.md) instead when the service issues you a long-lived API key, even if that service happens to run on one of those clouds.

For AWS, Azure, and Google Cloud, workload identity lets the gateway authenticate without storing a credential. On a managed cluster the platform already gives the gateway an identity: a Google service account through Workload Identity on GKE, an IAM role for a service account on EKS, or an Azure workload identity on AKS. Each of these providers also accepts an explicit credential when the ambient identity is not the one you want, or when the gateway does not run on that cloud.

## What the gateway sends

Three of the four attach a bearer token to the request. AWS is the exception: it signs the whole request instead, so it runs last, after every other policy that changes the request.

| Provider       | What the gateway attaches                                              | Credential source                                                               |
| -------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| AWS            | An AWS Signature Version 4 signature                                   | An IAM role for a service account, EKS Pod Identity, or an EC2 instance profile |
| Azure          | A Microsoft Entra ID token in the `Authorization` header               | An Azure workload identity or a managed identity                                |
| GitHub Copilot | A Copilot token, plus the request headers that the Copilot API expects | A Kubernetes Secret, or local token discovery in standalone mode                |
| Google Cloud   | An access token or an ID token in the `Authorization` header           | A Google service account through Workload Identity, or the metadata server      |

The AWS, Azure, and Google Cloud methods resolve implicit credentials through a chain of sources, and stop at the first one that answers. The order matters whenever more than one source is present, so each page documents its own chain.

## First request latency

The AWS, Azure, and Google Cloud methods resolve implicit credentials on the first request that needs them, not at startup. That first request therefore pays the cost of the exchange, and can take several seconds. The gateway caches the result, so later requests do not. A route that is slow only on its first call after a restart is showing this, not a misconfiguration.

## Guides

The following guides cover AWS, Azure, and Google Cloud. The [GitHub Copilot guide](/broken/pages/a25fd3f4b08e43054230186d81aacabaf3d8c8e6) shows how to supply the token from a Kubernetes Secret.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>AWS backend authentication</strong></td><td>Sign requests to an AWS service with AWS Signature Version 4, optionally through an assumed IAM …</td><td><a href="aws-backend-authentication.md">aws-backend-authentication.md</a></td></tr><tr><td><strong>GCP backend authentication</strong></td><td>Authenticate to Google Cloud Platform (GCP) backends from the gateway using GCP authentication.</td><td><a href="gcp-backend-authentication.md">gcp-backend-authentication.md</a></td></tr><tr><td><strong>Azure backend authentication</strong></td><td>Authenticate to an Azure service from the gateway with a Microsoft Entra ID token.</td><td><a href="/broken/pages/292c534e561a8c48c1df3857e7f9e8f0363377d7">Broken link</a></td></tr><tr><td><strong>GitHub Copilot</strong></td><td>Authenticate to GitHub Copilot with a token from a Kubernetes Secret.</td><td><a href="/broken/pages/a25fd3f4b08e43054230186d81aacabaf3d8c8e6">Broken link</a></td></tr></tbody></table>

[Static keys and passthrough](../static-keys-and-passthrough.md)[Signed JWT (jwtSign)](/broken/pages/2a5f5c660f766cdda1bb0241d24ce00b70f584c0)
