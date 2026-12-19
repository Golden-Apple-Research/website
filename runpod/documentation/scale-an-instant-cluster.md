---
description: >-
  Add pods to a running Cluster to increase GPU capacity. Review setup,
  configuration, scaling, and operations guidance for Runpod Clusters.
---

# Scale an Instant Cluster

You can scale an existing Instant Cluster by adding more pods to it. New pods join the cluster’s private network automatically and use the same GPU type, template, and network storage as the existing nodes.

{% hint style="info" %}
Scaling is not available for clusters running on reserved or contracted hardware. To expand your cluster, contact your account manager or reach out to the sales team.
{% endhint %}

## Scale a cluster <a href="#scale-a-cluster" id="scale-a-cluster"></a>

1. In the left navigation, go to **Resources** → **Clusters**.
2. Select the cluster you want to expand.
3. Click **Scale cluster**.
4. Under **Additional Pods**, set how many pods to add using the **−** and **+** controls.
5. Review the **Summary** — it shows your new total GPU count, VRAM, and updated hourly cost.
6. Click **Scale this cluster** to confirm.

The new pod or pods start provisioning immediately. They appear in the cluster’s pod list once they’re running.

{% hint style="info" %}
To downsize your cluster, we recommend terminating the pods on the nodes you want to remove.
{% endhint %}

## What changes when you scale <a href="#what-changes-when-you-scale" id="what-changes-when-you-scale"></a>

Each pod you add contributes the same GPU configuration as your existing cluster nodes. For example, a cluster with 2 pods running 8× H100 SXMs each (16× H100 SXMs / 1280 GB total) becomes a 3-pod cluster with 24× H100 SXMs (1920 GB) after adding one pod. Cost updates to reflect the new total as soon as the additional pods are running.

## Capacity limits <a href="#capacity-limits" id="capacity-limits"></a>

The number of pods you can add depends on available GPU inventory at the time of scaling. If you need more capacity than the stepper allows, click **Talk to our Sales team** in the scaling dialog to discuss a reserved arrangement.Last modified on August 6, 2026<a href="https://github.com/runpod/docs/edit/main/instant-clusters/scale-clusters.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/instant-clusters/scale-clusters" target="_blank">Raise issue</a>
