---
description: >-
  Modify the Flash project template to build your application. Review setup,
  configuration, deployment, and usage guidance for Runpod Flash.
---

# Customize your Flash app

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

After running `flash init`, you have a working project template with example and . This guide shows you how to customize the template to build your application.

## Endpoint types <a href="#endpoint-types" id="endpoint-types"></a>

Flash supports two endpoint types, each suited for different use cases:

| Type              | Best for               | Functions per endpoint |
| ----------------- | ---------------------- | ---------------------- |
| **Queue-based**   | Long-running GPU tasks | One                    |
| **Load-balanced** | Fast HTTP APIs         | Multiple (via routes)  |

{% tabs %}
{% tab title="Queue-based" %}
Each `@Endpoint` function creates a separate Serverless endpoint:

```
@Endpoint(name="preprocess", gpu=GpuType.NVIDIA_A100_80GB_PCIe)
def preprocess(data): ...

@Endpoint(name="inference", gpu=GpuType.NVIDIA_A100_80GB_PCIe)
def run_model(input): ...
```

Call via `/run` or `/runsync`: `https://api.runpod.ai/v2/{endpoint_id}/runsync`
{% endtab %}

{% tab title="Load-balanced" %}
Multiple routes share one endpoint:

```
api = Endpoint(name="api-server", cpu="cpu5c-4-8", workers=(1, 5))

@api.post("/generate")
def generate_text(prompt: str): ...

@api.get("/health")
def health_check(): ...
```

Call via HTTP routes: `https://{endpoint_id}.api.runpod.ai/generate`
{% endtab %}
{% endtabs %}

## Add load balancing routes <a href="#add-load-balancing-routes" id="add-load-balancing-routes"></a>

To add routes to an existing load balancing endpoint, use the route decorator pattern:

{% code title="lb_worker.py" %}
```
from runpod_flash import Endpoint

api = Endpoint(name="lb_worker", cpu="cpu5c-4-8", workers=(1, 5))

# Existing routes
@api.post("/process")
async def process(input_data: dict) -> dict:
    # ... existing code ...
    pass

# Add a new route
@api.get("/status")
async def get_status() -> dict:
    return {"status": "healthy", "version": "1.0"}
```
{% endcode %}

All routes share the same `lb_worker` Serverless endpoint. Each route is accessible at its defined path. **Key points:**

* Multiple routes can share one endpoint configuration
* Each route has its own HTTP method and path
* All routes on the same endpoint deploy to one Serverless endpoint

## Add queue-based endpoints <a href="#add-queue-based-endpoints" id="add-queue-based-endpoints"></a>

To add a new queue-based endpoint, create a new endpoint with a unique name:

{% code title="gpu_worker.py" %}
```
from runpod_flash import Endpoint, GpuType

# Existing endpoint
@Endpoint(
    name="gpu-inference",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    workers=3,
    dependencies=["torch"]
)
async def run_inference(input: dict) -> dict:
    import torch
    # Inference logic
    return {"result": "processed"}

# New endpoint for a different workload
@Endpoint(
    name="gpu-training",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    workers=1,
    dependencies=["torch", "transformers"]
)
async def train_model(config: dict) -> dict:
    import torch
    from transformers import Trainer
    # Training logic
    return {"model_path": "/models/trained"}
```
{% endcode %}

This creates two separate Serverless endpoints, each with its own URL and scaling configuration.

{% hint style="warning" %}
**Do not reuse the same endpoint name for multiple queue-based functions when deploying Flash apps.** Each queue-based `@Endpoint` must have its own unique `name` parameter.
{% endhint %}

## Modify endpoint configurations <a href="#modify-endpoint-configurations" id="modify-endpoint-configurations"></a>

Customize endpoint configurations for each worker function in your app. Each `@Endpoint` function can have its own GPU type, scaling parameters, and timeouts optimized for its specific workload.

```
# Example: Different configs for different workloads
@Endpoint(
    name="preprocess",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,  # Cost-effective for preprocessing
    workers=(0, 5)
)
async def preprocess(data): ...

@Endpoint(
    name="inference",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,  # High VRAM for large models
    workers=(1, 10)  # Keep one worker ready
)
async def inference(data): ...
```

For details, see:

* [Configuration parameters](endpoint-parameters.md) for all available options.
* [GPU types](gpu-types-1.md) for selecting hardware.
* [Best practices](configuration-best-practices-1.md) for optimization guidance.

## Test your customizations <a href="#test-your-customizations" id="test-your-customizations"></a>

After customizing your app, test locally with `flash dev`:

```
flash dev

# If using uv:
uv run flash dev
```

This starts a development server at <a href="http://localhost:8888/" target="_blank">http://localhost:8888</a> with:

* Interactive API documentation at `/docs`
* Auto-reload on code changes
* Real remote execution on Runpod workers

Make sure to test:

* All HTTP routes work as expected
* Endpoint functions execute correctly
* Dependencies install properly
* Error handling works

## Next steps <a href="#next-steps" id="next-steps"></a>

## Test locally <a href="#r_7qimndq6lkn4t9" id="r_7qimndq6lkn4t9"></a>

Use `flash dev` for local development and testing.

## Deploy to Runpod <a href="#r_bqimndq6lkn4t9" id="r_bqimndq6lkn4t9"></a>

Deploy your application to production with `flash deploy`.

## Configure hardware resources <a href="#r_fqimndq6lkn4t9" id="r_fqimndq6lkn4t9"></a>

Complete reference for configuration options.

## Create endpoint functions <a href="#r_jqimndq6lkn4t9" id="r_jqimndq6lkn4t9"></a>

Learn more about writing and optimizing endpoint functions.Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/apps/customize-app.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/apps/customize-app" target="_blank">Raise issue</a>
