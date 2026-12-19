---
description: >-
  Mount your own S3-compatible bucket on Runpod Pods and Serverless endpoints as
  an external volume, without copying data or paying Runpod storage fees.
---

# External volumes

{% hint style="info" %}
External volumes are in beta and available to enterprise accounts only. Features and behavior may change before general availability.
{% endhint %}

An external volume lets you mount an S3-compatible bucket you already own on Pods and Serverless workers in any Secure Cloud data center. Your data stays in your bucket. Runpod doesn’t copy, move, or delete it, and doesn’t charge a storage fee. You pay your storage provider directly. Like a [global volume](overview-10.md), an external volume appears as a directory inside the container, so your code reads and writes files without an S3 client. The difference is where the data lives: Runpod provisions and manages a global volume for you, while an external volume is your own bucket, plus the credentials Runpod needs to reach it. Use an external volume when:

* Your datasets or model weights already live in a bucket and you don’t want to migrate them.
* Your data must stay with a specific provider or in a specific region.
* You want Pods in any Secure Cloud data center to read the same data, without duplicating volumes.

## Requirements <a href="#requirements" id="requirements"></a>

* An organization on the Enterprise plan. External volumes are included, so you don’t need to request access.
* The organization **admin** role to create, rename, or remove an external volume or update its credentials. By default, other roles can only view external volumes.
* An S3-compatible bucket.
* An access key for the bucket that can read and list objects under the path you want to mount. Add write access if your Pods will write to the bucket.
* To use the REST API, a [Runpod API key](https://docs.runpod.io/get-started/api-keys) with the scopes listed in [Manage external volumes with the REST API](external-volumes.md#manage-external-volumes-with-the-rest-api).

## Supported providers <a href="#supported-providers" id="supported-providers"></a>

External volumes support any storage that exposes an S3-compatible API with access key authentication, including:

| Provider                            | Endpoint URL                                         | Credential                                          |
| ----------------------------------- | ---------------------------------------------------- | --------------------------------------------------- |
| Amazon S3                           | Leave blank. Runpod uses `https://s3.amazonaws.com`. | IAM access key ID and secret access key.            |
| Google Cloud Storage                | `https://storage.googleapis.com`                     | HMAC key.                                           |
| Tigris, Wasabi, MinIO, Backblaze B2 | The provider’s S3-compatible endpoint.               | The provider’s access key ID and secret access key. |
| Oracle Cloud Infrastructure         | The provider’s S3-compatible endpoint.               | Customer secret key. You must also set **Region**.  |

Azure Blob Storage and native Google Cloud Storage authentication (service account JSON) aren’t supported.

## Create a credential for your bucket <a href="#create-a-credential-for-your-bucket" id="create-a-credential-for-your-bucket"></a>

Runpod needs a long-lived access key pair. Temporary credentials, such as AWS STS session tokens or assumed roles, aren’t supported. Scope the key to the smallest set of permissions your workload needs. At minimum, the key must be able to:

* List objects under the prefix you mount.
* Read objects under that prefix.

Add write and delete permissions if your Pods will create, change, or remove files.

### Amazon S3 <a href="#amazon-s3" id="amazon-s3"></a>

Create an IAM user with a policy scoped to your bucket, then create an access key for that user. The following example grants read, write, and list access to the `datasets/` prefix of `BUCKET_NAME`:

```
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::BUCKET_NAME",
      "Condition": { "StringLike": { "s3:prefix": ["datasets/*"] } }
    },
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::BUCKET_NAME/datasets/*"
    }
  ]
}
```

For read-only access, remove `s3:PutObject` and `s3:DeleteObject`. To mount the whole bucket, remove the `Condition` block and change the object resource to `arn:aws:s3:::BUCKET_NAME/*`. A key scoped to a prefix can only mount that prefix. Registering the same key at the bucket root fails the credential check.

### Google Cloud Storage <a href="#google-cloud-storage" id="google-cloud-storage"></a>

Google Cloud Storage connects through its S3-compatible API, which uses HMAC keys:

1. In the Google Cloud console, go to **Cloud Storage** > **Settings** > **Interoperability**.
2. Create an HMAC key for a service account that has access to your bucket.
3. Copy the **Access ID** and **Secret**. Use them as the access key ID and secret access key when you create the external volume.
4. Set the endpoint URL to `https://storage.googleapis.com`.

### Other providers <a href="#other-providers" id="other-providers"></a>

Create an access key in your provider’s console, and copy the provider’s S3-compatible endpoint URL. For Oracle Cloud, set **Region** to your OCI region identifier, such as `us-ashburn-1`. Region auto-detection doesn’t work with Oracle Cloud.

## Create an external volume <a href="#create-an-external-volume" id="create-an-external-volume"></a>

When you create an external volume, Runpod checks the credential against your bucket before saving it. If the key can’t reach, read, or list the location you entered, creation fails with a message describing what to fix. 1

Open the storage type selector

In the left nav, go to **Storage** and click **+ New volume**. Under **Storage type**, select **External volume**.2

Name the volume

Enter a **Name** to identify the volume in the console.3

Enter the storage location

* **Endpoint URL** (optional): leave blank for Amazon S3. For other providers, enter their S3-compatible endpoint.
* **Bucket**: the exact bucket name, not a URL or path.
* **Prefix** (optional): mount one folder instead of the whole bucket, for example `datasets/production`.
* **Region** (optional): leave blank to detect it automatically.

You can’t change these fields after you create the volume.4

Enter the credentials

Enter the **Access key ID** and **Secret access key**. You can’t view the secret again after saving.5

Connect the bucket

Click **Connect bucket**. The volume appears in your Storage list with the type **External**. Runpod can’t see how much data your bucket holds, so the list shows no capacity or price for external volumes. Check your provider’s console for usage.

## Attach an external volume <a href="#attach-an-external-volume" id="attach-an-external-volume"></a>

### Pods <a href="#pods" id="pods"></a>

Attach an external volume when you deploy a Pod, from the **Storage** section of the deploy page. On Pods:

* The volume mounts at `/workspace-external` by default. You can choose a different mount path.
* External volumes work on GPU and CPU Pods in Secure Cloud.
* A Pod can attach one external volume and one network volume.
* A Pod can’t attach a global volume and an external volume at the same time.
* You can attach, move, or detach an external volume on an existing Pod from the console or with the REST API. The change restarts the Pod.

### Serverless <a href="#serverless" id="serverless"></a>

On Serverless endpoints:

* External volumes work on GPU and CPU endpoints in Secure Cloud.
* The volume always mounts at `/runpod-volume`.
* An endpoint can attach one external volume, and can’t use it together with a network volume or a global volume.
* You can attach, replace, or detach the volume on an existing endpoint. Workers redeploy to pick up the change.

## Update credentials <a href="#update-credentials" id="update-credentials"></a>

You can replace the access key for an external volume without recreating it or redeploying endpoints. Runpod checks the new key against your bucket first. If the check fails, the existing key stays in place. Running Pods and workers switch to the new key within a few minutes, without a restart. Keep the old key active until then.

## Remove an external volume <a href="#remove-an-external-volume" id="remove-an-external-volume"></a>

Removing an external volume removes its registration from Runpod. It never touches your bucket or its data. You can’t remove an external volume while it’s in use. First:

* Detach it from every Pod, running or stopped, or terminate the Pod.
* Detach it from every Serverless endpoint.

## Manage external volumes with the REST API <a href="#manage-external-volumes-with-the-rest-api" id="manage-external-volumes-with-the-rest-api"></a>

You can manage the full lifecycle of an external volume with the REST API, which is useful for automating registration and key rotation. For request and response schemas, see the [External Volumes API reference](https://docs.runpod.io/api-reference-v2/external-volumes/list-external-volumes).

| Action                                                                                                                        | Request                                        | API key scope   |
| ----------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- | --------------- |
| [List external volumes](https://docs.runpod.io/api-reference-v2/external-volumes/list-external-volumes)                       | `GET /v2/external-volumes`                     | `volumes:read`  |
| [Register an external volume](https://docs.runpod.io/api-reference-v2/external-volumes/register-an-external-volume)           | `POST /v2/external-volumes`                    | `secrets:write` |
| [Get an external volume](https://docs.runpod.io/api-reference-v2/external-volumes/get-an-external-volume)                     | `GET /v2/external-volumes/{id}`                | `volumes:read`  |
| [Rename an external volume](https://docs.runpod.io/api-reference-v2/external-volumes/update-an-external-volume)               | `PATCH /v2/external-volumes/{id}`              | `volumes:write` |
| [Replace the credential](https://docs.runpod.io/api-reference-v2/external-volumes/replace-an-external-volumes-authentication) | `PUT /v2/external-volumes/{id}/authentication` | `secrets:write` |
| [Remove an external volume](https://docs.runpod.io/api-reference-v2/external-volumes/unregister-an-external-volume)           | `DELETE /v2/external-volumes/{id}`             | `volumes:write` |

To attach an external volume, pass its ID under `mounts.external`:

* **Pods:** when you [create a Pod](https://docs.runpod.io/api-reference-v2/pods/create-a-pod). To attach, move, or detach an external volume on an existing Pod, [update the Pod](https://docs.runpod.io/api-reference-v2/pods/update-a-pod). The change restarts the Pod.
* **Serverless endpoints:** when you [create](https://docs.runpod.io/api-reference-v2/serverless/create-a-serverless-endpoint) or [update](https://docs.runpod.io/api-reference-v2/serverless/update-a-serverless-endpoint) an endpoint.

Attaching a volume uses the `pods:write` or `serverless:write` scope, the same as network and global volumes.

## Limitations <a href="#limitations" id="limitations"></a>

* **S3-compatible storage only:** Azure Blob Storage and native Google Cloud Storage authentication aren’t supported.
* **Access keys only:** Temporary credentials and role assumption aren’t supported.
* **Location is fixed:** You can’t change the endpoint, bucket, prefix, or region after creation. To change them, remove the volume and create a new one.
* **No usage reporting:** Runpod doesn’t show size, object count, or cost for external volumes.
* **One global or external volume per Pod:** A Pod can attach a global volume or an external volume, not both.
* **Some storage problems aren’t detected on running Pods:** If a key is revoked, its permissions are narrowed, or the bucket is deleted, file operations can hang or fail with I/O errors while the mount still appears healthy.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Creating the volume fails <a href="#creating-the-volume-fails" id="creating-the-volume-fails"></a>

Runpod checks the bucket before saving, and the error message names the problem. Common causes:

* **The bucket doesn’t exist:** check the bucket name for typos. Enter the name only, not a URL or path.
* **Wrong region:** clear the **Region** field to detect it automatically. For Oracle Cloud, set your OCI region identifier.
* **The key can’t read or list the prefix:** update the key’s permissions, or check that the prefix matches the one the key is scoped to.
* **Couldn’t reach the bucket:** check the endpoint URL and try again. The endpoint must be a public address.

### A Pod fails to start <a href="#a-pod-fails-to-start" id="a-pod-fails-to-start"></a>

If Runpod can’t mount an external volume, the Pod doesn’t start. Check the Pod’s system log for one of the following messages, where `<id>` is the volume ID. **The storage provider rejected the External Volume’s credentials** The key was revoked or its permissions changed after you created the volume. In your provider’s console, check that:

* The access key is active and the secret is correct.
* The key can list and read the bucket, and write to it if your Pods write files.
* The region matches the bucket.

If you created a new key, [update the credentials](external-volumes.md#update-credentials) on the volume. If the region is wrong, [remove the volume](external-volumes.md#remove-an-external-volume) and create a new one with the correct region, or leave **Region** blank to detect it automatically. **The bucket attached through the External Volume was not found** The bucket was deleted or renamed. Check the bucket name and endpoint URL in your provider’s console. You can’t change the bucket or endpoint on an existing volume, so restore the bucket, or remove the volume and create a new one that points to the right bucket. **Not available on this machine** Check that the bucket’s endpoint is reachable from the internet and that the volume’s region matches the endpoint, then start the Pod again. If it keeps failing, <a href="https://contact.runpod.io/hc/en-us/requests/new" target="_blank">contact support</a>. After you fix the cause, start the Pod again.

### Reads or writes hang or fail on a running Pod <a href="#reads-or-writes-hang-or-fail-on-a-running-pod" id="reads-or-writes-hang-or-fail-on-a-running-pod"></a>

If file operations hang or fail with I/O errors while the mount looks healthy, the key may have been revoked or its permissions narrowed, or the bucket deleted. Restore the key’s access or the bucket, or update the credentials on the volume. Running Pods pick up new credentials within a few minutes.

### Removing the volume fails <a href="#removing-the-volume-fails" id="removing-the-volume-fails"></a>

The volume is still attached. Detach it from every Pod that mounts it, including stopped Pods, or terminate those Pods. Then detach it from any Serverless endpoints.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Global volumes overview](overview-10.md)
* [Network volumes](network-volumes.md)
* [Deploy a Pod](https://docs.runpod.io/pods/manage-pods)

Last modified on December 11, 2026<a href="https://github.com/runpod/docs/edit/main/storage/external-volumes.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/storage/external-volumes" target="_blank">Raise issue</a>
