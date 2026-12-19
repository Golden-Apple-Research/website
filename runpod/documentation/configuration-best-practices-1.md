---
description: >-
  Recommended configurations for production, development, and cost optimization.
  Review configuration and usage details for Runpod Flash.
---

# Configuration best practices

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

This guide provides best practices for configuring Flash endpoints based on your use case. Recommendations are organized by workload type and optimization goal.

## Production workloads <a href="#production-workloads" id="production-workloads"></a>

Here are some best practices for production deployments requiring reliability and consistent performance:

### General recommendations <a href="#general-recommendations" id="general-recommendations"></a>

* **Pin specific GPU types** instead of using `GpuGroup.ANY` for predictable performance and costs.
* **Use network volumes** for large models to avoid downloading on each worker startup. Wrap the model load in [`VolumeCache`](storage-1.md#load-large-models-from-local-disk) so workers load the weights from local disk instead of reading them over the network mount.
* **Set appropriate `execution_timeout_ms`** to prevent runaway jobs and control costs.
* **Use environment variables** for configuration and secrets, not hardcoded values.

### Queue-based endpoints <a href="#queue-based-endpoints" id="queue-based-endpoints"></a>

Queue-based endpoints handle asynchronous batch processing where jobs can wait in queue:

```
from runpod_flash import Endpoint, GpuType, NetworkVolume

@Endpoint(
    name="production-batch",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,  # Specific GPU for predictable performance
    workers=(1, 10),        # At least 1 worker, scale up to 10
    idle_timeout=1200,      # 20 minutes - keep workers longer for variable traffic
    execution_timeout_ms=600000,  # 10 minute timeout
    volume=NetworkVolume(name="my-volume"),
    env={"MODEL_PATH": "/runpod-volume/models"}
)
def process_batch(data): ...
```

**Key settings**:

* `workers=(1, n)`: Set min to 1 to avoid cold starts for first job in queue.
* `workers=(n, max)`: Set max based on expected peak concurrent jobs.
* `idle_timeout`: 900-1800 seconds (15-30 minutes) for production workloads.

### Load-balanced endpoints <a href="#load-balanced-endpoints" id="load-balanced-endpoints"></a>

Load-balanced endpoints handle synchronous HTTP requests where immediate response is critical:

```
from runpod_flash import Endpoint, GpuType, NetworkVolume

api = Endpoint(
    name="production-api",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,  # Specific GPU for consistent performance
    workers=(3, 20),        # Always keep 3 workers ready, scale to 20
    idle_timeout=1800,      # 30 minutes - keep workers active longer
    execution_timeout_ms=60000,  # 60 second timeout per request
    volume=NetworkVolume(name="my-volume")
)

@api.post("/process")
async def process_request(data: dict) -> dict:
    return {"result": "processed"}

@api.get("/health")
async def health_check() -> dict:
    return {"status": "healthy"}
```

**Key settings**:

* `workers=(n, max)`: Set min ≥ 1 for production APIs to avoid cold starts. Unlike queue-based endpoints where jobs can wait, API clients expect immediate responses.
* `workers=(min, n)`: Set max based on expected peak concurrent requests.
* `idle_timeout`: 1200-1800 seconds (20-30 minutes) to keep workers ready.
* Include health check routes (e.g., `GET /health`) for monitoring.

## Development <a href="#development" id="development"></a>

Here are some best practices for development and testing environments prioritizing fast iteration:

### General recommendations <a href="#general-recommendations-2" id="general-recommendations-2"></a>

* **Use `GpuGroup.ANY`** for fastest GPU provisioning during development.
* **Set `workers=(0, n)`** to minimize costs when not actively testing.
* **Keep max workers low** (1-3) to control development expenses.
* **Use short `idle_timeout`** (300 seconds / 5 minutes) to scale down quickly between test runs.
* **Test locally** with `flash dev` before deploying to production.

### Example configuration <a href="#example-configuration" id="example-configuration"></a>

```
from runpod_flash import Endpoint, GpuGroup

@Endpoint(
    name="dev-testing",
    gpu=GpuGroup.ANY,       # Fast provisioning
    workers=(0, 2),         # Scale to zero, limit to 2 concurrent
    idle_timeout=300        # 5 minutes - quick scale-down
)
def test_function(data): ...
```

## Cost optimization <a href="#cost-optimization" id="cost-optimization"></a>

Here are some best practices for minimizing costs on infrequent or batch workloads:

### General recommendations <a href="#general-recommendations-3" id="general-recommendations-3"></a>

* **Set `workers=(0, n)`** to scale to zero when there are no requests (no running workers = no compute cost).
* **Use smaller GPU types** when workload allows (e.g., `GpuType.NVIDIA_GEFORCE_RTX_4090` instead of `GpuType.NVIDIA_A100_80GB_PCIe`).
* **Use CPU endpoints** when GPU acceleration isn’t needed.
* **Reduce `idle_timeout`** for sporadic workloads (300-600 seconds / 5-10 minutes).
* **Batch operations** into fewer job submissions when possible.

### Cost-optimized queue-based endpoint <a href="#cost-optimized-queue-based-endpoint" id="cost-optimized-queue-based-endpoint"></a>

```
from runpod_flash import Endpoint, GpuType, NetworkVolume

@Endpoint(
    name="batch-job",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,  # Cost-effective GPU
    workers=(0, 5),         # Scale to zero, controlled max
    idle_timeout=300,       # 5 minutes - fast scale-down
    volume=NetworkVolume(name="my-volume")  # Avoid re-downloading models
)
def batch_process(data): ...
```

### Cost-optimized CPU endpoint <a href="#cost-optimized-cpu-endpoint" id="cost-optimized-cpu-endpoint"></a>

For workloads that don’t require GPU acceleration:

```
from runpod_flash import Endpoint

@Endpoint(
    name="cpu-batch",
    cpu="cpu5c-4-8",        # 4 vCPU, 8GB RAM
    workers=(0, 3),         # Scale to zero, limit to 3
    idle_timeout=300        # 5 minutes - fast scale-down
)
def cpu_process(data): ...
```

## Configuration trade-offs <a href="#configuration-trade-offs" id="configuration-trade-offs"></a>

Understanding the trade-offs helps you balance cost, latency, and performance:

| Configuration    | Cost    | Cold Start Latency        | Best For                                      |
| ---------------- | ------- | ------------------------- | --------------------------------------------- |
| `workers=(0, n)` | Lowest  | 20-90 seconds first run   | Batch jobs, development, infrequent workloads |
| `workers=(1, n)` | Medium  | <1 second for queued jobs | Production batch, variable traffic            |
| `workers=(3, n)` | Highest | Always ready              | Production APIs, high-traffic endpoints       |

| GPU Choice                                              | Cost        | Availability | Best For                               |
| ------------------------------------------------------- | ----------- | ------------ | -------------------------------------- |
| `GpuGroup.ANY`                                          | Variable    | Highest      | Development, fastest provisioning      |
| Specific type (e.g., `GpuType.NVIDIA_GEFORCE_RTX_4090`) | Predictable | Medium       | Production with specific hardware      |
| Specific type (e.g., `GpuType.NVIDIA_A100_80GB_PCIe`)   | Predictable | Lower        | Production requiring specific hardware |

## Configuration checklist <a href="#configuration-checklist" id="configuration-checklist"></a>

Before deploying to production, verify:

* **GPU selection**: Using specific GPU types (not `GpuGroup.ANY`) for predictable performance
* **Worker scaling**: `workers=(1, n)` or higher min for load balancers and latency-sensitive workloads
* **Timeouts**: `execution_timeout_ms` set appropriately for your workload
* **Storage**: Network volume attached if using large models or datasets
* **Environment variables**: All configuration and secrets passed via `env` parameter
* **Monitoring**: Health check routes implemented (load balancers)
* **Testing**: Tested locally with `flash dev` before production deployment

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/configuration/best-practices.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/configuration/best-practices" target="_blank">Raise issue</a>
