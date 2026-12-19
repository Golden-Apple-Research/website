# AWS Bedrock Guardrails

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Apply AWS Bedrock Guardrails to filter LLM requests and responses for policy-violating content.

<a href="https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html" target="_blank">AWS Bedrock Guardrails</a> provide content filtering, PII detection, topic restrictions, and word filters. You must create the guardrail policies in the AWS console and then apply them to LLM route that you want to protect. When a request or response violates a guardrail policy, the agentgateway proxy blocks the interaction and returns an error.

AWS Bedrock Guardrails are model-agnostic and can be applied to any Large Language Model (LLM), whether it is hosted on AWS Bedrock, another cloud provider (like Google or Azure), or on-premises.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

## Set up AWS Bedrock guardrails

{% hint style="warning" %}
These steps store the gateway’s credentials in `AGW_`-prefixed environment variables, as opposed to the standard `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_SESSION_TOKEN` variables that the `aws` CLI and the AWS SDKs read. This way, when you export the variables, you do not replace your own personal user identity for the rest of the shell session, which could lead to unexpected auth errors. To use the standard names anyway, set them in a subshell, or store the gateway’s credentials in a <a href="https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html" target="_blank">named AWS profile</a> and select that profile with `AWS_PROFILE` for the agentgateway process only.
{% endhint %}

1. Create a guardrail in the <a href="https://console.aws.amazon.com/bedrock/home#/guardrails" target="_blank">AWS console</a> or via the AWS CLI.
2.  Retrieve your guardrail identifier and version. For more information, see the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-components.html" target="_blank">AWS documentation</a>.

    ```sh
    aws bedrock list-guardrails --region <aws-region>
    ```

    Example output:

    ```console
    {
     "guardrails": [
         {
             "id": "a1aaaa11aa1a",
             "arn": "arn:aws:bedrock:us-west-2:11111111111:guardrail/a1aaaa11aa1a",
             "status": "READY",
             "name": "my-guardrail",
             "description": "Testing agentgateway bedrock guardrail integration ",
             "version": "DRAFT",
             "createdAt": "2026-02-09T17:59:29+00:00",
             "updatedAt": "2026-02-09T18:01:29.567223+00:00"
         }
     ]
    }
    ```
3.  Save the AWS credentials that the gateway uses to invoke the Bedrock Guardrails API as environment variables.

    ```bash
    export AGW_AWS_ACCESS_KEY_ID="<aws-access-key-id>"
    export AGW_AWS_SECRET_ACCESS_KEY="<aws-secret-access-key>"
    export AGW_AWS_SESSION_TOKEN="<aws-session-token>"
    ```
4.  Create a Kubernetes secret with those AWS credentials. Make sure that you have permission to invoke the Bedrock Guardrails API.

    ```sh
    kubectl create secret generic aws-secret \
      -n agentgateway-system \
      --from-literal=accessKey="$AGW_AWS_ACCESS_KEY_ID" \
      --from-literal=secretKey="$AGW_AWS_SECRET_ACCESS_KEY" \
      --from-literal=sessionToken="$AGW_AWS_SESSION_TOKEN" \
      --type=Opaque \
      --dry-run=client -o yaml | kubectl apply -f -
    ```
5.  Configure the prompt guard. Add the ID, version, and region of your guardrail.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>To run this guard without blocking traffic, set <code>bedrockGuardrails.action: Audit</code>. The guard records what it detects and forwards the content unchanged. For more information, see <a href="about-guardrails.md#audit">Audit mode</a>.</p></div>

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: bedrock-prompt-guard
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: openai
      backend:
        ai:
          promptGuard:
            request:
            - bedrockGuardrails:
                identifier: <guardrail-ID>
                version: "<version>"
                region: <region>
              policies:
                auth:
                  aws:
                    secretRef:
                      name: aws-secret
            response:
            - bedrockGuardrails:
                identifier: <guardrail-ID>
                version: "<version>"
                region: <region>
              policies:
                auth:
                  aws:
                    secretRef:
                      name: aws-secret
    EOF
    ```

    This example reads the AWS credentials from the `aws-secret` secret that you created earlier. To use the default <a href="https://docs.aws.amazon.com/sdk-for-go/api/aws/session/" target="_blank">AWS credential chain</a> (IAM role, environment variables, or instance profile) instead, set `aws: {}`. The `policies` field on the prompt guard entry supports more than the `aws` credential source shown here. You can choose a different authentication method or tune the connection that agentgateway opens to Bedrock, such as setting a request timeout or custom TLS. For all the options, see [Backend connection and authentication policies](aws-bedrock-guardrails.md#backend-connection-and-authentication-policies).
6.  Test the guardrail. The following commands assume that you set up your guardrail to block requests that contain email information.

    The response has the default `403` status code, and the body is the blocked messaging that you configured for the guardrail in AWS. For example, if the blocked message for prompts is `Your request contains an email address.`, the output is as follows.

    ```console
    Your request contains an email address.
    ```

    If Bedrock returns no blocked message, the body is `The request was rejected due to inappropriate content`. To return your own message instead, set `response.message` on the guard. If you set only `response.statusCode`, the status code changes, but the body is still the Bedrock message.

## Backend connection and authentication policies

The `policies` field on the prompt guard entry configures how agentgateway connects and authenticates to the AWS Bedrock Guardrails service when it evaluates a request or response. Set `policies` next to `bedrockGuardrails`, not inside it.

{% hint style="info" %}
The `bedrockGuardrails.policies` field is deprecated in favor of the `policies` field on the prompt guard entry. The API server rejects a guard that sets both fields.
{% endhint %}

### Authentication

Under `policies.auth`, set one credential source (`aws`, `secretRef`, or `key`). Optionally, set `location` to control where the credential is placed.

| Method      | Description                                                                                                                                                                                                           |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `aws`       | Authenticate with AWS credentials. Set `aws: {}` to use the default AWS credential chain (IAM role, environment variables, or instance profile), or set `aws.secretRef` to read credentials from a Kubernetes secret. |
| `secretRef` | Read the API key from a Kubernetes secret. By default, the value is read from the `Authorization` key of the secret. To use a different key, set `secretRef.key`.                                                     |
| `key`       | Send an inline API key in the `Authorization` header. This option is the least secure. Use a secret instead when possible.                                                                                            |
| `location`  | Where to place the credential. Defaults to the `Authorization` header with a `Bearer` prefix. To change it, set a `header`, `queryParameter`, or `cookie`.                                                            |

### Backend connection settings

You can also tune the connection that agentgateway opens to the Bedrock Guardrails backend by setting the following `BackendConnectionPolicy` fields under `policies`.

| Setting  | Description                                                              |
| -------- | ------------------------------------------------------------------------ |
| `tls`    | TLS settings for the connection, such as a custom CA certificate or SNI. |
| `http`   | HTTP settings, such as the `requestTimeout` and HTTP protocol `version`. |
| `tcp`    | TCP connection settings.                                                 |
| `tunnel` | Tunnel settings, such as an `HTTPS_PROXY`, used to reach the backend.    |

For example, the following prompt guard authenticates with a secret and sets a request timeout for the calls to Bedrock.

```yaml
- bedrockGuardrails:
    identifier: <guardrail-ID>
    version: "<version>"
    region: <region>
  policies:
    auth:
      aws:
        secretRef:
          name: aws-secret
    http:
      requestTimeout: 5s
```

For the full set of fields, see the [API reference](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy bedrock-prompt-guard -n agentgateway-system 
kubectl delete secret aws-secret -n agentgateway-system 
```

[OpenAI moderation](openai-moderation.md)[Azure AI Content Safety](azure-ai-content-safety.md)
