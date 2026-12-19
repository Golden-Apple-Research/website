---
description: >-
  Deploy Pods onto the compute your organization has connected to Runpod, using
  the same console workflow you use for Runpod cloud.
---

# Deploy Pods on your private compute

After your compute reaches **Online**, anyone in your organization can deploy Pods on it. You use the same deploy flow you already use for Runpod cloud. The only difference is where you pick the GPU.

## Requirements <a href="#requirements" id="requirements"></a>

* Private compute with the **Online** status. See [Set up private compute](set-up-private-compute.md).
* Membership in the organization that owns the compute, with permission to deploy Pods. See [Roles](https://docs.runpod.io/organizations/org-roles).

## Deploy a Pod <a href="#deploy-a-pod" id="deploy-a-pod"></a>

1

Open the Pods page

In the Runpod console, make sure your organization is selected, then go to **Pods** and click **Deploy**.2

Choose your private compute

In the **Compute** section, select the **Private compute** tab. It lists the GPU types available on your organization’s online compute. Select the GPU you want.3

Configure and deploy

Configure the rest of the Pod the way you normally would, including the template, storage, and environment variables. Then click **Deploy**. For details on each Pod setting, see [Manage Pods](https://docs.runpod.io/pods/manage-pods).

{% hint style="success" %}
You can also start from the **Hybrid Cloud** page: click **Deploy Pod** next to any compute with the **Online** status.
{% endhint %}

## How placement works <a href="#how-placement-works" id="how-placement-works"></a>

Pods only run on your compute when you select the **Private compute** tab in the GPU picker. Standard deploys always use Runpod compute. When you deploy on private compute, Runpod places the Pod on your organization’s online compute that matches the GPU you selected. Pods deployed on your compute stay within your organization. Other Runpod customers can’t deploy to them. Pods on your private compute don’t count against your organization’s GPU quota.

## Track usage <a href="#track-usage" id="track-usage"></a>

The **Hybrid Cloud** page shows how many GPUs on your compute are in use, so you can see available capacity before you deploy. Each Pod uses whole GPUs. For example, compute with one GPU runs one GPU Pod at a time, and compute with eight GPUs can run up to eight single-GPU Pods.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Troubleshoot private compute](troubleshoot-private-compute.md).
* [Learn more about Pods](https://docs.runpod.io/pods/overview).

Last modified on December 2, 2026<a href="https://github.com/runpod/docs/edit/main/hybrid-cloud/deploy.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/hybrid-cloud/deploy" target="_blank">Raise issue</a>
