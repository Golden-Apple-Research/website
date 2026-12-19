---
description: >-
  Explore pricing options for Pods, including on-demand pricing and storage
  costs. Review setup, configuration, and operations guidance for Runpod Pods.
---

# Pricing

{% hint style="success" %}
Runpod offers custom pricing plans for large scale and enterprise workloads. <a href="https://ecykq.share.hsforms.com/2MZdZATC3Rb62Dgci7knjbA" target="_blank">Contact our sales team</a> to learn more.
{% endhint %}

Pods are billed by the second for compute and storage, with no fees for data ingress or egress. Find the latest GPU pricing on the <a href="https://www.console.runpod.io/pods" target="_blank">Runpod console</a> during Pod deployment.

## Pricing options <a href="#pricing-options" id="pricing-options"></a>

### On-demand <a href="#on-demand" id="on-demand"></a>

Pay-as-you-go pricing. Resources are dedicated to your Pod and cannot be displaced by other users.

{% hint style="warning" %}
You must have at least one hour’s worth of credits for your selected configuration to deploy an on-demand instance.
{% endhint %}

### Savings plans <a href="#savings-plans" id="savings-plans"></a>

Savings plans are deprecated and can no longer be purchased. If you bought a savings plan before deprecation, it stays active until its expiration date. The plan applies to your Pods of the same GPU type and covers GPU compute costs only. [Storage costs](storage-options.md) are billed at standard rates. Plans are non-refundable.

## Storage pricing <a href="#storage-pricing" id="storage-pricing"></a>

| Storage type       | Running Pod    | Stopped Pod    | Notes                                  |
| ------------------ | -------------- | -------------- | -------------------------------------- |
| **Container disk** | $0.10/GB/month | Not charged    | Temporary; erased when Pod stops       |
| **Volume disk**    | $0.10/GB/month | $0.20/GB/month | Persistent; retained until Pod deleted |
| **Network volume** | $0.09/GB/month | $0.09/GB/month | Permanent; portable between Pods       |

Storage is billed per-second for container and volume disks, and hourly for network volumes. You are not charged if the host is unavailable.

{% hint style="info" %}
Runpod is not designed for long-term cloud storage. Back up critical data to your local machine or a dedicated storage provider.
{% endhint %}

## Account limits <a href="#account-limits" id="account-limits"></a>

* **Minimum balance**: Pods are automatically stopped when your account balance reaches $0. Pods with a network volume are stopped and their data is preserved, while Pods without a network volume are terminated and their data cannot be recovered. To avoid interruptions, enable [low balance notifications](https://docs.runpod.io/accounts-billing/billing#low-balance-notifications) or set up <a href="https://www.console.runpod.io/user/billing" target="_blank">auto-pay</a>.
* **Spend limit**: Default limit of $80/hour across all resources. A paid [usage tier](https://docs.runpod.io/accounts-billing/usage-tiers) raises it, or <a href="https://www.runpod.io/contact" target="_blank">contact support</a> to increase.
* **Concurrency limits**: Your [usage tier](https://docs.runpod.io/accounts-billing/usage-tiers) limits how many GPUs and vCPUs you can run at once across Pods and Serverless.

## Track your costs <a href="#track-your-costs" id="track-your-costs"></a>

* **Existing savings plans**: If you have an active savings plan, monitor its commitment period and expiration date in the <a href="https://www.console.runpod.io/savings-plans" target="_blank">Savings plans</a> section.
* **Billing**: Track usage and charges in the <a href="https://www.console.runpod.io/user/billing" target="_blank">Billing section</a>.

Last modified on December 16, 2026<a href="https://github.com/runpod/docs/edit/main/pods/pricing.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/pricing" target="_blank">Raise issue</a>
