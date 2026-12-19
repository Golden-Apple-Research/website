---
description: >-
  Implement strategies to reduce latency and cost for your Serverless endpoints.
  Review configuration and operations guidance for Runpod Serverless.
---

# Optimize your endpoints

Optimization involves measuring performance with [benchmarking](benchmark-workers-and-requests.md), identifying bottlenecks, and tuning your [endpoint configurations](endpoint-settings.md).

## Quick optimization checklist <a href="#quick-optimization-checklist" id="quick-optimization-checklist"></a>

| Strategy                                                                    | Impact                     | When to use                         |
| --------------------------------------------------------------------------- | -------------------------- | ----------------------------------- |
| [Use cached models](cached-models.md)                                       | ⬇️ Cold start (major)      | Models on Hugging Face              |
| [Bake models into image](create-a-dockerfile.md#including-models-and-files) | ⬇️ Cold start              | Private models                      |
| [Cache files to a network volume](cache-files-to-a-network-volume.md)       | ⬇️ Cold start              | Downloaded weights, attached volume |
| [Set active workers > 0](endpoint-settings.md#active-workers)               | ⬇️ Cold start (eliminates) | Latency-sensitive apps              |
| [Select multiple GPU types](endpoint-settings.md#gpu-configuration)         | ⬆️ Availability            | Production workloads                |
| [Increase max workers](endpoint-settings.md#max-workers)                    | ⬆️ Throughput              | High concurrency                    |
| [Lower queue delay threshold](endpoint-settings.md#auto-scaling-type)       | ⬇️ Response time           | Traffic spikes                      |

## Understanding delay time <a href="#understanding-delay-time" id="understanding-delay-time"></a>

Two metrics affect request response time:

| Metric             | Description                                | Optimization                     |
| ------------------ | ------------------------------------------ | -------------------------------- |
| **Delay time**     | Waiting for a worker (includes cold start) | Model caching, active workers    |
| **Execution time** | GPU processing the request                 | Code optimization, GPU selection |

**Delay time** breaks down into:

* **Queue time**: Waiting for a running worker to become free
* **Cold start time**: Starting a new worker and loading your model into GPU memory, when no running worker is free

Runpod normally downloads your Docker image before a worker starts, so image size affects how quickly new workers become available rather than cold start time.

{% hint style="success" %}
Use [benchmarking](benchmark-workers-and-requests.md) to measure these metrics for your workload.
{% endhint %}

{% hint style="info" %}
If cold start exceeds the [Initialization timeout](endpoint-settings.md#initialization-timeout), the worker is stopped. Increase it in the endpoint configuration to allow more time.
{% endhint %}

## Reduce cold starts <a href="#reduce-cold-starts" id="reduce-cold-starts"></a>

### Use cached models (recommended) <a href="#use-cached-models-recommended" id="use-cached-models-recommended"></a>

For models on Hugging Face, [cached models](cached-models.md) provide the fastest cold starts and lowest cost.

### Bake models into images <a href="#bake-models-into-images" id="bake-models-into-images"></a>

For private models, [embed them in your Docker image](create-a-dockerfile.md#including-models-and-files). Models load from high-speed local NVMe storage instead of downloading at runtime.

### Maintain active workers <a href="#maintain-active-workers" id="maintain-active-workers"></a>

Set [active workers](endpoint-settings.md#active-workers) > 0 to eliminate cold starts entirely. **Formula**: `Active workers = (Requests/min × Request duration in seconds) / 60` Example: 6 requests/min × 30 seconds = 3 active workers needed.

## Improve availability <a href="#improve-availability" id="improve-availability"></a>

### Select multiple GPU types <a href="#select-multiple-gpu-types" id="select-multiple-gpu-types"></a>

Specify multiple [GPU types](https://docs.runpod.io/references/gpu-types) in priority order. A single high-end GPU often outperforms multiple lower-tier cards for . For endpoints with five or more workers, Runpod [distributes workers across your GPU priorities](endpoint-settings.md#gpu-priority-and-worker-distribution) to reduce throttling when your primary GPU type is constrained.

### Add headroom to max workers <a href="#add-headroom-to-max-workers" id="add-headroom-to-max-workers"></a>

Set [max workers](endpoint-settings.md#max-workers) \~20% above expected concurrency to handle load spikes without throttling.

### Tune auto-scaling <a href="#tune-auto-scaling" id="tune-auto-scaling"></a>

Lower the [queue delay threshold](endpoint-settings.md#auto-scaling-type) to 2-3 seconds (default: 4) for faster worker provisioning.

## Architecture considerations <a href="#architecture-considerations" id="architecture-considerations"></a>

| Choice                 | Tradeoff                                         |
| ---------------------- | ------------------------------------------------ |
| **Baked models**       | Fastest loading, but larger images               |
| **Network volumes**    | Flexible, but restricts to specific data centers |
| **Multiple GPU types** | Higher availability, variable performance        |

Last modified on November 25, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/development/optimization.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/development/optimization" target="_blank">Raise issue</a>
