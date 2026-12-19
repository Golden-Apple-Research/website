---
description: >-
  Choose the right type of storage for your Pods. Review setup, configuration,
  storage, networking, and operations guidance for Runpod Pods.
---

# Storage options

Pods offer four storage types optimized for different use cases. Choose based on your data persistence, performance, and sharing needs. For a comparison of persistent storage across Pods, Serverless, and the Runpod SDK, see [Storage overview](https://docs.runpod.io/storage/overview).

## Comparison <a href="#comparison" id="comparison"></a>

|                 | Container disk        | Volume disk                   | Network volume                                     | Global volume                                                                                                                    |
| --------------- | --------------------- | ----------------------------- | -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| **Persistence** | Lost on stop/restart  | Retained until Pod deleted    | Retained independently                             | Retained independently                                                                                                           |
| **Mount path**  | System-managed        | `/workspace` (default)        | `/workspace` (replaces volume disk)                | `/workspace`, or `/workspace-global` when a network volume is also attached                                                      |
| **Performance** | Fastest (local)       | Fast (local)                  | Variable (network)                                 | Variable (optimized for reads)                                                                                                   |
| **Shareable**   | No                    | No                            | Yes (across Pods)                                  | Yes (across Pods in any data center)                                                                                             |
| **Resizable**   | Yes                   | Increase only                 | Yes                                                | Automatic (grows with stored data)                                                                                               |
| **Cost**        | $0.10/GB/month        | $0.10/GB/month (running)      | $0.07/GB/month (first 1 TB), $0.05/GB/month beyond | First 100 GB free, then $0.09/GB/month, plus [request costs](https://docs.runpod.io/storage/globalvolume/overview#request-costs) |
|                 |                       | $0.20/GB/month (stopped)      |                                                    |                                                                                                                                  |
| **Best for**    | OS, temp files, cache | Models, datasets, checkpoints | Shared data, portable storage                      | Model weights, read-heavy shared assets                                                                                          |

## Container disk <a href="#container-disk" id="container-disk"></a>

The container disk provides temporary storage for the operating system and session data. It’s created when a launches and is cleared when the Pod stops. Use it for temporary files, caches, and data that doesn’t need to persist between sessions.

## Volume disk <a href="#volume-disk" id="volume-disk"></a>

The volume disk provides persistent storage that is retained throughout the Pod’s lease. Data stored in the `/workspace` directory survives Pod stops and restarts, but is deleted when the Pod is terminated. This is ideal for storing models, datasets, and checkpoints that you need to access across multiple sessions.

### Encrypted volumes <a href="#encrypted-volumes" id="encrypted-volumes"></a>

You can encrypt your volume disk to protect sensitive data. When encryption is enabled, the volume is encrypted at rest on the host machine, and only your Pod can access the data. To enable encryption when creating a Pod, select the **Encrypt volume** checkbox in the Pod creation flow.

{% hint style="warning" %}
Your encryption key cannot be retrieved, and bring your own key is not supported. Runpod securely stores your key and passes it only to your container image at runtime.
{% endhint %}

{% hint style="info" %}
Encryption applies only to volume disk. Container disk and network volumes cannot be encrypted.
{% endhint %}

## Network volume <a href="#network-volume" id="network-volume"></a>

Network volumes provide permanent storage that exists independently from any Pod. You can attach a network volume to multiple Pods, transfer it between machines, and retain your data even after deleting a Pod. This makes network volumes ideal for shared datasets, collaborative workflows, and portable storage. Network volumes are available in two tiers:

* **Standard storage**: Cost-effective for general-purpose work.
* [**High-performance storage**](https://docs.runpod.io/storage/high-performance-storage): Premium tier with up to 3x throughput and 4x IOPS for demanding workloads.

[Learn more about network volumes](https://docs.runpod.io/storage/network-volumes).

{% hint style="info" %}
You can attach a network volume when you create a Pod, or mount or unmount one later with `mounts` in [Update a Pod](https://docs.runpod.io/api-reference-v2/pods/update-a-pod). When attached, the network volume replaces the volume disk at `/workspace`.
{% endhint %}

## Global volume <a href="#global-volume" id="global-volume"></a>

Global volumes provide elastic, region-independent storage that any Pod can mount, regardless of data center. Capacity grows with the data you store, so there is no capacity to provision upfront, and the volume persists when a Pod is stopped or deleted. Your account gets its first 100 GB of global volume storage free. Global volumes are designed for data that many Pods read, such as model weights. You can also write to them, including large files such as checkpoints, but writes can be slower than on a network volume. Use a network volume instead when your workload needs fast writes, has multiple Pods writing to the same file at the same time, or depends on full POSIX file system behavior. [Learn more about global volumes](https://docs.runpod.io/storage/globalvolume/overview).

{% hint style="info" %}
A Pod supports one global volume and up to four network volumes at a time. When a global volume and a network volume are both attached at their default mount paths, the global volume mounts at `/workspace-global` and the network volume mounts at `/workspace`.
{% endhint %}

## Modify storage capacity <a href="#modify-storage-capacity" id="modify-storage-capacity"></a>

You can adjust your Pod’s storage capacity at any time:

1. Navigate to the <a href="https://console.runpod.io/pods" target="_blank">Pods page</a>.
2. Click the three dots next to your Pod and select **Edit Pod**.
3. Adjust the container or volume disk size. Note that volume disk size can only be increased, not decreased.
4. Click **Save** to apply your changes.

{% hint style="warning" %}
Editing a running Pod resets it completely, erasing all data that isn’t stored in your `/workspace` directory.
{% endhint %}

## Transfer data <a href="#transfer-data" id="transfer-data"></a>

You can export data from your Pod to external cloud providers including AWS S3, Google Cloud Storage, Azure, and Dropbox. Click the **Cloud Sync** button on the Pod page to get started. For detailed instructions, see [Export data](sync-pod-data-with-cloud-storage-providers.md).

{% hint style="info" %}
Runpod is not designed for long-term cloud storage. We recommend backing up critical data to your local machine or a dedicated cloud storage provider.
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

## Create a network volume <a href="#r_c2imndq6lkn4t9" id="r_c2imndq6lkn4t9"></a>

Learn how to set up portable, persistent storage for your Pods.

## Transfer files <a href="#r_k2imndq6lkn4t9" id="r_k2imndq6lkn4t9"></a>

Learn how to move data to and from your Pod.Last modified on December 7, 2026<a href="https://github.com/runpod/docs/edit/main/pods/storage/types.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/storage/types" target="_blank">Raise issue</a>
