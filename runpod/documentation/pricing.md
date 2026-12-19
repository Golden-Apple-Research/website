---
description: >-
  Understand Flash pricing and optimize your costs. Review setup, configuration,
  deployment, and usage guidance for Runpod Flash.
---

# Pricing

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

Flash follows the same pricing model as [Runpod Serverless](https://docs.runpod.io/serverless/pricing). You pay per second of compute time, with no charges when your code isn’t running. Pricing depends on the GPU or CPU type you configure for your endpoints.

## How pricing works <a href="#how-pricing-works" id="how-pricing-works"></a>

You’re billed from when a worker starts until it scales down. That covers the cold start, your request, and the `idle_timeout` window the worker spends waiting for more requests. If a worker is already warm, you skip the cold start and only pay for execution time.

### Compute cost breakdown <a href="#compute-cost-breakdown" id="compute-cost-breakdown"></a>

Flash workers incur charges during these periods:

1. **Start time**: The time required to initialize a worker and load models into GPU memory. This includes starting the container, installing dependencies, and preparing the runtime environment.
2. **Execution time**: The time spent processing your request (running your `@Endpoint` decorated function).
3. **Waiting (idle timeout)**: After its last request, a worker keeps running and waits for new requests for up to `idle_timeout` seconds before scaling down. Configure using the `idle_timeout` parameter in the [Endpoint class](endpoint-parameters.md#idle_timeout).

### Pricing by resource type <a href="#pricing-by-resource-type" id="pricing-by-resource-type"></a>

Flash supports both GPU and CPU workers. Pricing varies based on the hardware type:

* **GPU workers**: Use `@Endpoint(gpu=...)` configuration. Pricing depends on the GPU type (e.g., RTX 4090, A100 80GB).
* **CPU workers**: Use `@Endpoint(cpu=...)` configuration. Pricing depends on the CPU instance type.

See the [Serverless pricing page](https://docs.runpod.io/serverless/pricing) for current rates by GPU and CPU type.

## How to estimate and optimize costs <a href="#how-to-estimate-and-optimize-costs" id="how-to-estimate-and-optimize-costs"></a>

To estimate costs for your Flash workloads, consider:

* How long each function takes to execute.
* How many concurrent workers you need (`workers` setting).
* Which GPU or CPU types you’ll use.
* Your idle timeout configuration (`idle_timeout` setting).

### Cost optimization strategies <a href="#cost-optimization-strategies" id="cost-optimization-strategies"></a>

#### Choose appropriate hardware <a href="#choose-appropriate-hardware" id="choose-appropriate-hardware"></a>

Select the smallest GPU or CPU that meets your performance requirements. For example, if your workload fits in 24GB of VRAM, use an RTX 4090 or L4 instead of larger GPUs like the A100.

```
from runpod_flash import Endpoint, GpuType

# Cost-effective configuration for workloads that fit in 24GB VRAM
@Endpoint(
    name="cost-optimized",
    gpu=[GpuType.NVIDIA_GEFORCE_RTX_4090, GpuType.NVIDIA_L4]
)
def process(data): ...
```

#### Configure idle timeouts <a href="#configure-idle-timeouts" id="configure-idle-timeouts"></a>

Balance responsiveness and cost by adjusting the `idle_timeout` parameter. Shorter timeouts reduce the time you pay for waiting workers but increase cold starts for sporadic traffic.

```
# Lower idle timeout for cost savings (more cold starts)
@Endpoint(
    name="low-idle",
    gpu=GpuGroup.ANY,
    idle_timeout=5  # 5 seconds
)
def process(data): ...

# Higher idle timeout for responsiveness (more billed waiting time)
@Endpoint(
    name="responsive",
    gpu=GpuGroup.ANY,
    idle_timeout=30  # 30 seconds
)
def process(data): ...
```

#### Use CPU workers for non-GPU tasks <a href="#use-cpu-workers-for-non-gpu-tasks" id="use-cpu-workers-for-non-gpu-tasks"></a>

For data preprocessing, postprocessing, or other tasks that don’t require GPU acceleration, use CPU workers instead of GPU workers.

```
from runpod_flash import Endpoint

# CPU configuration for non-GPU tasks
@Endpoint(
    name="data-processor",
    cpu="cpu5c-2-4"  # 2 vCPU, 4GB RAM
)
def process_data(data): ...
```

#### Limit maximum workers <a href="#limit-maximum-workers" id="limit-maximum-workers"></a>

Set `workers` to prevent runaway scaling and unexpected costs:

```
@Endpoint(
    name="controlled-scaling",
    gpu=GpuGroup.ANY,
    workers=3  # Limit to 3 concurrent workers (same as workers=(0, 3))
)
def process(data): ...
```

### Monitoring costs <a href="#monitoring-costs" id="monitoring-costs"></a>

Monitor your usage in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a> to track:

* Total compute time across endpoints.
* Worker utilization and idle time.
* Cost breakdown by endpoint.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Create endpoint functions](create-endpoints.md) with optimized configurations.
* [View Serverless pricing details](https://docs.runpod.io/serverless/pricing) for current rates.
* [Configure resources](endpoint-parameters.md) for your workloads.

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/pricing.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/pricing" target="_blank">Raise issue</a>
