---
description: >-
  Premium storage tier for demanding AI workloads with up to 3x throughput and
  4x IOPS. Review configuration and usage guidance for Runpod storage.
---

# High-performance storage

High-performance storage is a network volume tier designed for data-intensive AI workloads. Its parallel storage architecture delivers high throughput and low latency under heavy concurrent load, even when thousands of processes access it simultaneously.

## Performance comparison <a href="#performance-comparison" id="performance-comparison"></a>

In internal benchmarks, high-performance storage delivers up to 3x the throughput and 4x the IOPS of standard storage on parallel operations.

|               | Standard storage                                       | High-performance storage                           |
| ------------- | ------------------------------------------------------ | -------------------------------------------------- |
| Best for      | General-purpose work, development, cost-sensitive jobs | Training, fine-tuning, latency-sensitive inference |
| Throughput    | High                                                   | Up to 3x higher                                    |
| IOPS          | High                                                   | Up to 4x higher                                    |
| Concurrency   | Moderate                                               | Optimized for massive parallelism                  |
| Relative cost | Lower                                                  | Premium                                            |

Both tiers are fully supported. Choose based on whether storage performance sits on the critical path of your workload.

## When to choose High-performance storage <a href="#when-to-choose-high-performance-storage" id="when-to-choose-high-performance-storage"></a>

If your GPUs ever sit idle waiting on data (slow dataloaders, long checkpoint writes, sluggish model loads) you’re a candidate for high-performance storage. If storage isn’t your bottleneck, standard storage is the cost-effective choice.

| Use case                      | Why it helps                                                                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------- |
| Training                      | Feeds GPUs at the rate they can consume data, preventing I/O bottlenecks and reducing training time. |
| Fine-tuning and checkpointing | Speeds up write-heavy operations like checkpoints, so jobs spend more time computing.                |
| Inference                     | Cuts model load time from a central volume, lowering endpoint cold-start latency.                    |

## Create a high-performance volume <a href="#create-a-high-performance-volume" id="create-a-high-performance-volume"></a>

High-performance storage is available as a network volume type in select data centers.

1. Navigate to the <a href="https://console.runpod.io/user/storage" target="_blank">Storage page</a> in the Runpod console.
2. Click **Create network volume**.
3. Select a data center that supports high-performance storage. You can either select the **High-performance** tab to filter data centers that support it, or look for the purple ⚡ icon on individual data centers.
4. Enter a name and set the volume size in GB.
5. The **High-performance storage** toggle appears automatically and is enabled by default. Leave it on to use high-performance storage, or turn it off to use standard storage instead.
6. Click **Create network volume**.

## Attach to your workloads <a href="#attach-to-your-workloads" id="attach-to-your-workloads"></a>

High-performance volumes work across the platform like standard network volumes.

* **Pods**: Attach during Pod creation, or from the volume manager for existing setups.
* **Serverless**: Attach to an endpoint to speed up model loading and reduce cold-start latency. See [Network volumes for Serverless](network-volumes.md#network-volumes-for-serverless).
* **Instant Clusters**: New clusters can be provisioned with high-performance storage by default.

## Pricing <a href="#pricing" id="pricing"></a>

High-performance storage is priced per-GB at a premium to standard storage. The console displays per-GB and total monthly cost as you configure a volume.

{% hint style="info" %}
Exact pricing varies by data center. Check the volume creation flow in the console for current rates.
{% endhint %}

## FAQ <a href="#faq" id="faq"></a>

**Is standard storage going away?** No. Standard storage remains fully supported and is the recommended choice for general-purpose work. High-performance storage is an additional tier for performance-sensitive workloads. **Which data centers support High-performance storage?** Multiple US and European data centers support High-performance storage, with more rolling out over time. Supported data centers are marked with a purple ⚡ icon in the network volume creation flow. **Can I migrate an existing standard volume to high-performance?** Direct migration is not currently supported. To move data to a high-performance volume, create a new high-performance volume and transfer your data using the [S3-compatible API](s3-compatible-api.md) or [runpodctl](network-volumes.md#using-runpodctl).

## Next steps <a href="#next-steps" id="next-steps"></a>

## Network volumes <a href="#r_76imndq6lkn4t9" id="r_76imndq6lkn4t9"></a>

Learn more about network volume management and features.

## S3-compatible API <a href="#r_b6imndq6lkn4t9" id="r_b6imndq6lkn4t9"></a>

Manage files without launching compute resources.Last modified on July 20, 2026<a href="https://github.com/runpod/docs/edit/main/storage/high-performance-storage.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/storage/high-performance-storage" target="_blank">Raise issue</a>
