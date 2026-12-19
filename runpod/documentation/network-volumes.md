---
description: >-
  Persistent, portable storage for your AI workloads. Review configuration,
  access methods, and usage guidance for managing storage on Runpod.
---

# Network volumes

Network volumes provide persistent storage that exists independently of your compute resources. Data is retained when terminate or scale to zero. Use them to share data across multiple machines and Runpod products. Network volumes are backed by high-performance NVMe SSDs with transfer speeds of 200-400 MB/s (up to 10 GB/s peak).

## Storage tiers <a href="#storage-tiers" id="storage-tiers"></a>

Network volumes are available in two tiers:

* **Standard storage**: Cost-effective storage for general-purpose work, development, and workloads where storage isn’t the bottleneck.
* [**High-performance storage**](high-performance-storage.md): Premium tier with up to 3x throughput and 4x IOPS, optimized for training, fine-tuning, and latency-sensitive inference.

Select the storage tier when creating a network volume. For details on choosing between tiers, see [High-performance storage](high-performance-storage.md).

## Pricing <a href="#pricing" id="pricing"></a>

**Standard storage:**

* $0.09/GB/month

**High-performance storage** is priced at a premium. See the [High-performance storage](high-performance-storage.md#pricing) page for details.

{% hint style="warning" %}
When your account balance reaches $0, Pods with an attached network volume are stopped and your data is preserved on the volume. Storage charges continue to accrue while the Pod is stopped, so if your balance stays at $0 and these charges can’t be covered, the network volume may eventually be terminated and its data cannot be recovered. Enable [low balance notifications](https://docs.runpod.io/accounts-billing/billing#low-balance-notifications) to get alerted before this happens.
{% endhint %}

## Create a network volume <a href="#create-a-network-volume" id="create-a-network-volume"></a>

{% hint style="info" %}
Volume size can be increased later but cannot be decreased. For volumes beyond 4 TB, <a href="https://www.runpod.io/contact" target="_blank">contact support</a>.
{% endhint %}

{% tabs %}
{% tab title="Web console" %}
1. Navigate to the <a href="https://www.console.runpod.io/user/storage" target="_blank">Storage page</a>.
2. Click **New Network Volume**.
3. Select a data center, enter a name, and specify size in GB.
4. Select a storage tier: **Standard** or **High-Performance** (available in select data centers).
5. Click **Create Network Volume**.
{% endtab %}

{% tab title="REST API" %}
```
curl --request POST \
  --url https://api.runpod.io/v2/network-volumes \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{
  "name": "my-network-volume",
  "size": 100,
  "dataCenter": "US-KS-2"
}'
```

See the [Create a network volume reference](https://docs.runpod.io/api-reference-v2/network-volumes/create-a-network-volume) for details.
{% endtab %}
{% endtabs %}

## Network volumes for Serverless <a href="#network-volumes-for-serverless" id="network-volumes-for-serverless"></a>

Network volumes mount at `/runpod-volume` within Serverless workers. Benefits include reduced times (no re-downloading models), lower costs, and centralized data management. **Attach to an endpoint:**

1. Go to <a href="https://www.console.runpod.io/serverless/user/endpoints" target="_blank">Serverless</a> and select your endpoint.
2. Click **Manage** → **Edit Endpoint**.
3. Expand **Advanced**, click **Network Volumes**, and select volumes to attach.
4. Click **Save Endpoint**.

{% hint style="warning" %}
Writing to the same volume from multiple workers simultaneously may cause data corruption. Handle concurrent write access in your application logic.
{% endhint %}

### Attach multiple volumes <a href="#attach-multiple-volumes" id="attach-multiple-volumes"></a>

Attaching a single network volume constrains worker deployments to that volume’s datacenter, which may limit GPU availability and reduce failover options. To improve availability and reduce downtime during datacenter maintenance, attach multiple network volumes from different datacenters. Workers are distributed across these datacenters, with each worker receiving exactly one volume based on its assigned location.

{% hint style="info" %}
You can only select one network volume per datacenter.
{% endhint %}

{% hint style="warning" %}
**Data does not sync automatically between volumes.** To make the same data available to all workers regardless of datacenter, manually copy data using the [S3-compatible API](s3-compatible-api.md) or [runpodctl](network-volumes.md#using-runpodctl).
{% endhint %}

## Network volumes for Pods <a href="#network-volumes-for-pods" id="network-volumes-for-pods"></a>

Network volumes replace the Pod’s default volume disk, typically mounted at `/workspace`.

{% hint style="info" %}
Network volumes are only available for Pods in the [Secure Cloud](https://docs.runpod.io/pods/overview#pod-types).
{% endhint %}

**Attach to a Pod:**

1. Navigate to <a href="https://www.console.runpod.io/pods" target="_blank">Pods</a> and click **Deploy**.
2. Select **Network Volume** and choose your volume.
3. Select a GPU type (available options depend on volume location).
4. Configure template and other settings, then click **Deploy On-Demand**.

You can also mount or unmount a network volume on an existing Pod with `mounts` in [Update a Pod](https://docs.runpod.io/api-reference-v2/pods/update-a-pod).

## Network volumes for Instant Clusters <a href="#network-volumes-for-instant-clusters" id="network-volumes-for-instant-clusters"></a>

Network volumes for s work like Pods. Attach during cluster creation; mounts at `/workspace` on each node.

1. Go to <a href="https://www.console.runpod.io/cluster" target="_blank">Instant Clusters</a> and click **Create Cluster**.
2. Click **Network Volume** and select the volume to attach.
3. Configure other settings and click **Deploy Cluster**.

## S3-compatible API <a href="#s3-compatible-api" id="s3-compatible-api"></a>

The [S3-compatible API](s3-compatible-api.md) lets you manage files on network volumes without launching compute resources. Upload datasets before launching Pods, automate workflows with standard S3 tools, or pre-populate volumes to improve cold start performance.

## Migrate files between volumes <a href="#migrate-files-between-volumes" id="migrate-files-between-volumes"></a>

### Using runpodctl <a href="#using-runpodctl" id="using-runpodctl"></a>

The simplest way to migrate files between network volumes is to use `runpodctl send` and `receive` on two running Pods: 1

Deploy two Pods

Deploy Pods with the source and destination volumes attached. Open web terminals on both.2

Send from source

On the source Pod:

```
cd /workspace
runpodctl send *
```

Copy the receive command from the output.3

Receive on destination

On the destination Pod:

```
cd /workspace
runpodctl receive 8338-galileo-collect-fidel  # Use your code
```

### Using rsync over SSH <a href="#using-rsync-over-ssh" id="using-rsync-over-ssh"></a>

For faster migration speed and more reliability for large transfers, you can use `rsync` over SSH on two running Pods: 1

Deploy two Pods

Deploy Pods with source and destination volumes attached.2

Generate SSH key on source

On the source Pod, install required packages and generate an SSH key pair:

```
apt update && apt install -y rsync
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519 -N "" -q
cat ~/.ssh/id_ed25519.pub
```

Copy the public key.3

Configure destination Pod

On the destination Pod, install required packages and add the source Pod’s public key to `authorized_keys`:

```
apt update && apt install -y vim rsync && \
ip=$(printenv RUNPOD_PUBLIC_IP) && \
port=$(printenv RUNPOD_TCP_PORT_22) && \
echo "rsync -avzP --inplace -e \"ssh -p $port\" /workspace/ root@$ip:/workspace" && \
vi ~/.ssh/authorized_keys
```

In the editor that opens, paste the public key you copied from the source Pod, then save and exit (press `Esc`, type `:wq`, and press `Enter`).The command above also displays the `rsync` command you’ll need to run on the source Pod. Copy this command for the next step.4

Run rsync on source Pod

On the source Pod, run the `rsync` command from the previous step.If you didn’t copy it, you can construct it manually using the destination Pod’s IP address and port number:

```
# Replace DESTINATION_PORT and DESTINATION_IP with values from the destination Pod
rsync -avzP --inplace -e "ssh -p DESTINATION_PORT" /workspace/ root@DESTINATION_IP:/workspace

# Example:
rsync -avzP --inplace -e "ssh -p 18598" /workspace/ root@157.66.254.13:/workspace
```

{% hint style="success" %}
You can run the `rsync` command multiple times if the transfer is interrupted. The `--inplace` flag ensures that `rsync` resumes from where it left off rather than starting over.
{% endhint %}

Last modified on December 16, 2026<a href="https://github.com/runpod/docs/edit/main/storage/network-volumes.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/storage/network-volumes" target="_blank">Raise issue</a>
