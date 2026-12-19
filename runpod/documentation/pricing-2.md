---
description: >-
  Learn how Serverless billing works to optimize your costs. Review setup,
  configuration, deployment, and operations guidance for Runpod Serverless.
---

# Pricing

{% hint style="success" %}
Runpod offers custom pricing plans for large scale and enterprise workloads. <a href="https://ecykq.share.hsforms.com/2MZdZATC3Rb62Dgci7knjbA" target="_blank">Contact our sales team</a> to learn more.
{% endhint %}

Serverless offers pay-per-second pricing with no upfront costs. You’re billed from when a worker starts until it fully stops, rounded up to the nearest second.

{% hint style="info" %}
Endpoints that use [Overdrive](overdrive.md) are billed at the standard rates described on this page.
{% endhint %}

## Worker types <a href="#worker-types" id="worker-types"></a>

|              | Flex workers                             | Active workers                               |
| ------------ | ---------------------------------------- | -------------------------------------------- |
| **Behavior** | Scale to zero when there are no requests | Always running (24/7)                        |
| **Pricing**  | Standard per-second rate                 | Discounts available through sales inquiry    |
| **Best for** | Variable workloads, cost optimization    | Consistent traffic, low-latency requirements |

## What you’re billed for <a href="#what-youre-billed-for" id="what-youre-billed-for"></a>

Your total cost includes compute time and storage:

| Cost component     | Description                      | Rate                                                                                    |
| ------------------ | -------------------------------- | --------------------------------------------------------------------------------------- |
| **Compute**        | GPU time while workers run       | See the <a href="https://www.runpod.io/pricing" target="_blank">Runpod pricing page</a> |
| **Container disk** | Worker storage (5-min intervals) | \~$0.10/GB/month                                                                        |
| **Network volume** | Shared persistent storage        | $0.07/GB/month (< 1TB), $0.05/GB/month (> 1TB)                                          |

{% hint style="success" %}
For high-volume workloads with significant storage needs, use [network volumes](https://docs.runpod.io/storage/network-volumes) to share data across workers and reduce per-worker storage costs.
{% endhint %}

## Compute cost breakdown <a href="#compute-cost-breakdown" id="compute-cost-breakdown"></a>

Workers incur charges during three phases:

1. **Cold start**: The time from when a worker starts running until it picks up a job. Workers are billed during this time, including while the handler loads a model into GPU memory. Pulling the container image and downloading a model through [model caching](cached-models.md) normally happen before the worker starts running and are not billed. If your handler downloads a model during cold start, for example by pulling weights from Hugging Face at startup, that download time is billed. Minimize with [FlashBoot](endpoint-settings.md#flashboot) or [model caching](cached-models.md).
2. **Execution time**: Processing requests. Set [execution timeouts](endpoint-settings.md#execution-timeout) to prevent runaway jobs.
3. **Waiting (idle timeout)**: After its last job, a worker keeps running and waits for new requests for up to the idle timeout (default: 5 seconds) before it scales down. Configure in [endpoint settings](endpoint-settings.md#idle-timeout).

A worker that has scaled down, shown as **Idle** in the console, is not billed. See [worker lifecycle](overview-6.md#worker-lifecycle).

## Account limits <a href="#account-limits" id="account-limits"></a>

**Spend limit**: Default limit of $80/hour across all resources. A paid [usage tier](https://docs.runpod.io/accounts-billing/usage-tiers) raises it, or <a href="https://www.runpod.io/contact" target="_blank">contact support</a> to increase. **Concurrency limits**: Your [usage tier](https://docs.runpod.io/accounts-billing/usage-tiers) limits how many GPUs and vCPUs you can run at once across Pods and Serverless.

## Billing support <a href="#billing-support" id="billing-support"></a>

If you believe you’ve been billed incorrectly, <a href="https://www.runpod.io/contact" target="_blank">contact support</a>, including the following information in your ticket:

* Endpoint ID
* Request ID (if applicable)
* Approximate time of the issue

Last modified on December 11, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/pricing.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/pricing" target="_blank">Raise issue</a>
