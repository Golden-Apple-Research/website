---
description: >-
  Create and manage your API keys, SSH keys, S3 API keys, container registry
  credentials, and secrets from the Credentials page.
---

# Manage credentials

All Runpod credentials live in one place: the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> in the console. The page has five tabs, one for each credential type.

| Credential                  | What it’s for                                                                   |
| --------------------------- | ------------------------------------------------------------------------------- |
| **API keys**                | Authenticate requests to the Runpod API, CLI, and SDKs.                         |
| **S3 API keys**             | Access network volumes using S3-compatible tools.                               |
| **SSH public keys**         | Connect to Pods over SSH from your local machine.                               |
| **Container Registry Auth** | Pull private container images when creating a Pod or template.                  |
| **Secrets**                 | Store sensitive values to inject into Pods without exposing them in plain text. |

Setting up your credentials before your first deployment will save you time. API keys and SSH keys in particular are required before you can interact with Runpod programmatically or connect to a running Pod.

***

## API keys <a href="#api-keys" id="api-keys"></a>

{% hint style="info" %}
Legacy API keys generated before November 11, 2024 have either Read/Write or Read Only access to GraphQL based on what was set for that key. All legacy keys have full access to AI API. To improve security, generate a new key with **Restricted** permission and select the minimum permission needed for your use case.
{% endhint %}

### Create an API key <a href="#create-an-api-key" id="create-an-api-key"></a>

1. In the Runpod console, navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a>.
2. Select the **API Keys** tab and click **Create API Key**.
3. Give your key a name and set its permissions (**All**, **Restricted**, or **Read Only**). If you choose **Restricted**, you can customize access for each Runpod API:
   * **None**: No access.
   * **Restricted**: Customize access for each of your Serverless endpoints. (Default: None.)
   * **Read/Write**: Full access to your endpoints.
   * **Read Only**: Read access without write access.
4. Click **Create**, then click your newly-generated key to copy it to your clipboard.

{% hint style="warning" %}
Runpod does not store your API key, so save it somewhere secure (for example, your password manager or a GitHub secret). Treat your API key like a password and don’t share it with anyone.
{% endhint %}

### Edit API key permissions <a href="#edit-api-key-permissions" id="edit-api-key-permissions"></a>

1. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **API Keys** tab.
2. Click the pencil icon for the key you want to update.
3. Update the permissions and click **Update**.

### Enable or disable an API key <a href="#enable-or-disable-an-api-key" id="enable-or-disable-an-api-key"></a>

1. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **API Keys** tab.
2. Click the toggle for the key you want to enable or disable, then click **Yes** in the confirmation modal.

### Delete an API key <a href="#delete-an-api-key" id="delete-an-api-key"></a>

1. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **API Keys** tab.
2. Click the trash icon for the key you want to delete.
3. Click **Revoke Key** to confirm.

***

## S3 API keys <a href="#s3-api-keys" id="s3-api-keys"></a>

S3 API keys give you access to your [network volumes](https://docs.runpod.io/storage/network-volumes) using S3-compatible tools like the AWS CLI and Boto3, without launching a Pod. For full usage instructions, see the [S3-compatible API](https://docs.runpod.io/storage/s3-api) guide.

### Create an S3 API key <a href="#create-an-s3-api-key" id="create-an-s3-api-key"></a>

1. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **S3 API Keys** tab.
2. Click **Create an S3 API key**.
3. Give your key a name and click **Create**.
4. Copy the **access key** and **secret** shown. You’ll need both to configure your S3 client.

{% hint style="warning" %}
Runpod shows your S3 API key secret only once. Save it somewhere secure before closing the dialog.
{% endhint %}

***

## SSH public keys <a href="#ssh-public-keys" id="ssh-public-keys"></a>

SSH public keys let you connect to your Pods over SSH from your local machine. In individual and team accounts, all SSH keys in your account are injected into all your Pods. If you add a new key while a Pod is already running, it is injected dynamically without a restart. For full connection instructions, see [Connect to a Pod with SSH](https://docs.runpod.io/pods/configuration/use-ssh).

### Generate an SSH key pair <a href="#generate-an-ssh-key-pair" id="generate-an-ssh-key-pair"></a>

Run this command in your local terminal, replacing `YOUR_EMAIL@DOMAIN.COM` with your email:

```
ssh-keygen -t ed25519 -C "YOUR_EMAIL@DOMAIN.COM"
```

This saves a public/private key pair to `~/.ssh/id_ed25519.pub` and `~/.ssh/id_ed25519`.

{% hint style="warning" %}
On Windows Command Prompt (not WSL), the keys are saved to `C:\Users\YOUR_USER_ACCOUNT\.ssh\id_ed25519.pub` and `C:\Users\YOUR_USER_ACCOUNT\.ssh\id_ed25519`.
{% endhint %}

### Add your public key to Runpod <a href="#add-your-public-key-to-runpod" id="add-your-public-key-to-runpod"></a>

{% tabs %}
{% tab title="Web" %}
1. Run `cat ~/.ssh/id_ed25519.pub` to display your public key.
2. Copy the output (it starts with `ssh-ed25519`).
3. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **SSH Public Keys** tab.
4. Click **Add SSH Key**, paste your public key, give it a name, and save.

{% hint style="info" %}
If you add multiple SSH keys, each key must be on its own line.
{% endhint %}
{% endtab %}

{% tab title="CLI" %}
Use [runpodctl](https://docs.runpod.io/runpodctl/overview) to add your key directly:

```
runpodctl ssh add-key --key-file ~/.ssh/id_ed25519.pub
```

Verify it was added:

```
runpodctl ssh list-keys
```
{% endtab %}
{% endtabs %}

***

## Container Registry Auth <a href="#container-registry-auth" id="container-registry-auth"></a>

Container Registry Auth lets you pull private container images when creating a Pod or template. Runpod supports Docker Hub, GitHub Container Registry (GHCR), Amazon ECR, and other registries.

### Add a credential <a href="#add-a-credential" id="add-a-credential"></a>

1. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **Container Registry Auth** tab.
2. Click **Add Credential**.
3. Enter a name, the registry URL, your username, and your password or access token.
4. Click **Save**.

The credential is available when configuring a Pod or template.

***

## Secrets <a href="#secrets" id="secrets"></a>

Secrets let you store sensitive values and inject them into Pods without exposing them in plain text. For full usage instructions, see [Manage secrets](https://docs.runpod.io/pods/templates/secrets).

### Create a secret <a href="#create-a-secret" id="create-a-secret"></a>

1. Navigate to the <a href="https://console.runpod.io/user/credentials" target="_blank">Credentials page</a> and select the **Secrets** tab.
2. Click **Add Secret**.
3. Enter a key name and value, then click **Save**.

Secret keys must start with `RUNPOD_SECRET_` — for example, `RUNPOD_SECRET_HF_TOKEN`. The secret is injected into your Pod as an environment variable with the key name you set.

***

## Next steps <a href="#next-steps" id="next-steps"></a>

## Connect to a Pod with SSH <a href="#r_dqimndq6lkn4t9" id="r_dqimndq6lkn4t9"></a>

Set up SSH access to your Pods.

## S3-compatible API <a href="#r_lqimndq6lkn4t9" id="r_lqimndq6lkn4t9"></a>

Use S3 tools to access your network volumes without a Pod.

## Manage secrets <a href="#r_tqimndq6lkn4t9" id="r_tqimndq6lkn4t9"></a>

Inject secrets into Pods and templates.

## Create a custom template <a href="#r_15qimndq6lkn4t9" id="r_15qimndq6lkn4t9"></a>

Build reusable container configurations.Last modified on September 25, 2026<a href="https://github.com/runpod/docs/edit/main/get-started/credentials.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/get-started/credentials" target="_blank">Raise issue</a>
