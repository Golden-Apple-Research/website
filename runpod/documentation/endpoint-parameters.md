---
description: >-
  Complete reference for all Endpoint class parameters. Review setup,
  configuration, deployment, and usage guidance for Runpod Flash.
---

# Endpoint parameters

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

This page provides a complete reference for all parameters available on the `Endpoint` class.

## Parameter overview <a href="#parameter-overview" id="parameter-overview"></a>

| Parameter              | Type                           | Description                                                      | Default                       |
| ---------------------- | ------------------------------ | ---------------------------------------------------------------- | ----------------------------- |
| `name`                 | `str`                          | Endpoint name (required unless `id=` is used)                    | -                             |
| `id`                   | `str`                          | Connect to existing endpoint by ID                               | `None`                        |
| `gpu`                  | `GpuGroup`, `GpuType`, or list | GPU type(s) for the endpoint                                     | `GpuGroup.ANY`                |
| `cpu`                  | `str` or `CpuInstanceType`     | CPU instance type (mutually exclusive with `gpu`)                | `None`                        |
| `workers`              | `int` or `(min, max)`          | Worker scaling configuration                                     | `(0, 1)`                      |
| `idle_timeout`         | `int`                          | Seconds a running worker waits for a new job before scaling down | `60`                          |
| `dependencies`         | `list[str]`                    | Python packages to install                                       | `None`                        |
| `system_dependencies`  | `list[str]`                    | System packages to install (apt)                                 | `None`                        |
| `accelerate_downloads` | `bool`                         | Enable download acceleration                                     | `True`                        |
| `volume`               | `NetworkVolume` or list        | Network volume(s) for persistent storage                         | `None`                        |
| `datacenter`           | `DataCenter`, list, or `None`  | Datacenter(s) for deployment                                     | `None` (all DCs)              |
| `env`                  | `dict[str, str]`               | Environment variables                                            | `None`                        |
| `gpu_count`            | `int`                          | GPUs per worker                                                  | `1`                           |
| `execution_timeout_ms` | `int`                          | Max execution time in milliseconds                               | `0` (no limit)                |
| `flashboot`            | `bool`                         | Enable Flashboot fast startup                                    | `True`                        |
| `image`                | `str`                          | Custom Docker image to deploy                                    | `None`                        |
| `scaler_type`          | `ServerlessScalerType`         | Scaling strategy                                                 | auto                          |
| `scaler_value`         | `int`                          | Scaling threshold                                                | `4`                           |
| `template`             | `PodTemplate`                  | Pod template overrides                                           | `None`                        |
| `min_cuda_version`     | `str` or `CudaVersion`         | Minimum CUDA version for GPU host selection                      | `"12.8"` (GPU) / `None` (CPU) |

## Parameter details <a href="#parameter-details" id="parameter-details"></a>

### name <a href="#name" id="name"></a>

**Type**: `str` **Required**: Yes (unless `id=` is specified) The endpoint name visible in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a>. Use descriptive names to easily identify endpoints.

```
@Endpoint(name="ml-inference-prod", gpu=GpuGroup.ANY)
async def infer(data): ...
```

{% hint style="success" %}
Use naming conventions like `image-generation-prod` or `batch-processor-dev` to organize your endpoints.
{% endhint %}

### id <a href="#id" id="id"></a>

**Type**: `str` **Default**: `None` Connect to an existing deployed endpoint by its ID. When `id` is specified, `name` is not required.

```
# Connect to existing endpoint
ep = Endpoint(id="abc123xyz")

# Make requests
job = await ep.run({"prompt": "hello"})
result = await ep.post("/inference", {"data": "..."})
```

### gpu <a href="#gpu" id="gpu"></a>

**Type**: `GpuGroup`, `GpuType`, or `list[GpuGroup | GpuType]` **Default**: `GpuGroup.ANY` (if neither `gpu` nor `cpu` is specified) Specifies GPU hardware for the endpoint. Accepts a single GPU pool/type or a list of pools and types:

* A single `GpuType` requests that exact GPU model. This is the only form guaranteed to pin workers to a specific card.
* A single `GpuGroup` requests any card in that pool.
* A list requests any of the listed options. The SDK converts each `GpuType` in a list to its GPU pool, so list placement is advisory at the pool/VRAM-tier level: workers may run on a different card with equivalent VRAM rather than one of the exact models you listed, and list order is not preserved.

```
from runpod_flash import Endpoint, GpuType, GpuGroup

# Specific GPU type
@Endpoint(name="inference", gpu=GpuType.NVIDIA_A100_80GB_PCIe)
async def infer(data): ...

# Another specific GPU type
@Endpoint(name="rtx-worker", gpu=GpuType.NVIDIA_GEFORCE_RTX_4090)
async def process(data): ...

# Multiple types: requests any card in the set
@Endpoint(name="flexible", gpu=[GpuType.NVIDIA_A100_80GB_PCIe, GpuType.NVIDIA_RTX_A6000, GpuType.NVIDIA_GEFORCE_RTX_4090])
async def flexible_infer(data): ...
```

{% hint style="info" %}
There is currently no API field that reports which GPU model a worker was actually placed on — the endpoint configuration reflects what you requested, not where workers ran. To verify placement, query the GPU from inside the worker (for example, with `nvidia-smi`).
{% endhint %}

See [GPU types](gpu-types-1.md) for all available options, including [GPU selection behavior](gpu-types-1.md#gpu-selection-behavior).

### cpu <a href="#cpu" id="cpu"></a>

**Type**: `str` or `CpuInstanceType` **Default**: `None` Specifies a CPU instance type. Mutually exclusive with `gpu`.

```
from runpod_flash import Endpoint, CpuInstanceType

# String shorthand
@Endpoint(name="data-processor", cpu="cpu5c-4-8")
async def process(data): ...

# Using enum
@Endpoint(name="data-processor", cpu=CpuInstanceType.CPU5C_4_8)
async def process(data): ...
```

See [CPU types](cpu-types-1.md) for all available options.

### workers <a href="#workers" id="workers"></a>

**Type**: `int` or `tuple[int, int]` **Default**: `(0, 1)` Controls worker scaling. Accepts either a single integer (max workers with min=0) or a tuple of (min, max).

```
# Just max: scales from 0 to 5
@Endpoint(name="elastic", gpu=GpuGroup.ANY, workers=5)

# Min and max: always keep 2 warm, scale up to 10
@Endpoint(name="always-on", gpu=GpuGroup.ANY, workers=(2, 10))

# Default: (0, 1)
@Endpoint(name="default", gpu=GpuGroup.ANY)
```

**Recommendations**:

* `workers=N` or `workers=(0, N)`: Cost-optimized, allows scale to zero
* `workers=(1, N)`: Avoid cold starts by keeping at least one worker warm
* `workers=(N, N)`: Fixed worker count for consistent performance

{% hint style="info" %}
Runpod also keeps a few standby workers parked for each endpoint so jobs can start quickly with [FlashBoot](https://docs.runpod.io/serverless/endpoints/endpoint-configurations#flashboot). The API shows their target count as `workersStandby`, and the [`/health` operation](https://docs.runpod.io/serverless/endpoints/operation-reference#health) can list them as ready. Runpod picks this number for you, and you aren’t billed for a parked worker until it starts running. `workers=(0, N)` still scales to zero.
{% endhint %}

### idle\_timeout <a href="#idle_timeout" id="idle_timeout"></a>

**Type**: `int` **Default**: `60` **Valid range**: 1-3600 seconds Number of seconds workers will stay active (running) after completing a request, waiting for additional requests before scaling down (to minimum workers).

```
# Quick scale-down for cost savings
@Endpoint(name="batch", gpu=GpuGroup.ANY, idle_timeout=30)

# Keep workers longer for variable traffic
@Endpoint(name="api", gpu=GpuGroup.ANY, idle_timeout=120)
```

**Recommendations**:

* `30-60 seconds`: Cost-optimized, infrequent traffic
* `60-120 seconds`: Balanced, variable traffic patterns
* `120-300 seconds`: Latency-optimized, consistent traffic

### dependencies <a href="#dependencies" id="dependencies"></a>

**Type**: `list[str]` **Default**: `None` Python packages to install on the remote worker before executing your function. Supports standard pip syntax.

```
@Endpoint(
    name="ml-worker",
    gpu=GpuGroup.ANY,
    dependencies=["torch>=2.0.0", "transformers==4.36.0", "pillow"]
)
async def process(data): ...
```

{% hint style="warning" %}
Packages must be imported **inside** the function body, not at the top of your file.
{% endhint %}

### system\_dependencies <a href="#system_dependencies" id="system_dependencies"></a>

**Type**: `list[str]` **Default**: `None` System-level packages to install via apt before your function runs.

```
@Endpoint(
    name="video-processor",
    gpu=GpuGroup.ANY,
    dependencies=["opencv-python"],
    system_dependencies=["libgl1-mesa-glx", "libglib2.0-0"]
)
async def process_video(data): ...
```

### accelerate\_downloads <a href="#accelerate_downloads" id="accelerate_downloads"></a>

**Type**: `bool` **Default**: `True` Enables faster downloads for dependencies, models, and large files. Disable if you encounter compatibility issues.

```
@Endpoint(
    name="standard-downloads",
    gpu=GpuGroup.ANY,
    accelerate_downloads=False
)
async def process(data): ...
```

### volume <a href="#volume" id="volume"></a>

**Type**: `NetworkVolume` or `list[NetworkVolume]` **Default**: `None` Attaches network volume(s) for persistent storage. Volumes are mounted at `/runpod-volume/`. Flash uses the volume `name` to find an existing volume or create a new one. Each volume is tied to a specific datacenter.

```
from runpod_flash import Endpoint, GpuGroup, DataCenter, NetworkVolume

# Single volume in a specific datacenter
vol = NetworkVolume(name="model-cache", size=100, datacenter=DataCenter.US_GA_2)

@Endpoint(
    name="model-server",
    gpu=GpuGroup.ANY,
    datacenter=DataCenter.US_GA_2,
    volume=vol
)
async def serve(data):
    # Access files at /runpod-volume/
    model = load_model("/runpod-volume/models/bert")
    ...
```

For multi-datacenter deployments, pass a list of volumes (one per datacenter):

```
from runpod_flash import Endpoint, GpuGroup, DataCenter, NetworkVolume

volumes = [
    NetworkVolume(name="models-us", size=100, datacenter=DataCenter.US_GA_2),
    NetworkVolume(name="models-eu", size=100, datacenter=DataCenter.EU_RO_1),
]

@Endpoint(
    name="global-server",
    gpu=GpuGroup.ANY,
    datacenter=[DataCenter.US_GA_2, DataCenter.EU_RO_1],
    volume=volumes
)
async def serve(data):
    ...
```

{% hint style="warning" %}
Only one network volume is allowed per datacenter. If you specify multiple volumes in the same datacenter, deployment will fail.
{% endhint %}

**Use cases**:

* Share large models across workers
* Persist data between runs
* Share datasets across endpoints

See [Storage](storage-1.md) for setup instructions.

### datacenter <a href="#datacenter" id="datacenter"></a>

**Type**: `DataCenter`, `list[DataCenter]`, `str`, `list[str]`, or `None` **Default**: `None` (all available datacenters) Specifies the datacenter(s) for worker deployment. When set to `None`, the endpoint is available in all datacenters.

```
from runpod_flash import Endpoint, GpuGroup, DataCenter

# Deploy to all available datacenters (default)
@Endpoint(name="global", gpu=GpuGroup.ANY)
async def process(data): ...

# Deploy to a single datacenter
@Endpoint(
    name="us-workers",
    gpu=GpuGroup.ANY,
    datacenter=DataCenter.US_GA_2
)
async def process(data): ...

# Deploy to multiple datacenters
@Endpoint(
    name="multi-region",
    gpu=GpuGroup.ANY,
    datacenter=[DataCenter.US_GA_2, DataCenter.EU_RO_1]
)
async def process(data): ...

# String DC IDs also work
@Endpoint(
    name="us-workers",
    gpu=GpuGroup.ANY,
    datacenter="US-GA-2"
)
async def process(data): ...
```

**Available datacenters**:

| Value                 | Location                |
| --------------------- | ----------------------- |
| `DataCenter.US_CA_2`  | US - California         |
| `DataCenter.US_GA_2`  | US - Georgia            |
| `DataCenter.US_IL_1`  | US - Illinois           |
| `DataCenter.US_KS_2`  | US - Kansas             |
| `DataCenter.US_MD_1`  | US - Maryland           |
| `DataCenter.US_MO_1`  | US - Missouri           |
| `DataCenter.US_MO_2`  | US - Missouri           |
| `DataCenter.US_NC_1`  | US - North Carolina     |
| `DataCenter.US_NC_2`  | US - North Carolina     |
| `DataCenter.US_NE_1`  | US - Nebraska           |
| `DataCenter.US_WA_1`  | US - Washington         |
| `DataCenter.EU_CZ_1`  | Europe - Czech Republic |
| `DataCenter.EU_RO_1`  | Europe - Romania        |
| `DataCenter.EUR_IS_1` | Europe - Iceland        |
| `DataCenter.EUR_NO_1` | Europe - Norway         |

{% hint style="info" %}
CPU endpoints are restricted to `CPU_DATACENTERS`, which currently only includes `EU_RO_1`.
{% endhint %}

### env <a href="#env" id="env"></a>

**Type**: `dict[str, str]` **Default**: `None` Environment variables passed to all workers. Useful for API keys, configuration, and feature flags.

```
@Endpoint(
    name="ml-worker",
    gpu=GpuGroup.ANY,
    env={
        "HF_TOKEN": "your_huggingface_token",
        "MODEL_ID": "gpt2",
        "LOG_LEVEL": "INFO"
    }
)
async def load_model():
    import os
    token = os.getenv("HF_TOKEN")
    model_id = os.getenv("MODEL_ID")
    ...
```

{% hint style="warning" %}
Values in your project’s `.env` file are only available locally for CLI commands and development. They are **not** passed to deployed endpoints. You must declare environment variables explicitly using the `env` parameter.
{% endhint %}

To pass a local environment variable to your deployed endpoint, read it from `os.environ`:

```
import os

@Endpoint(
    name="ml-worker",
    gpu=GpuGroup.ANY,
    env={"HF_TOKEN": os.environ["HF_TOKEN"]}  # Read from local env, pass to workers
)
async def load_model():
    ...
```

{% hint style="info" %}
Environment variables are excluded from configuration hashing. Changing environment values won’t trigger endpoint recreation, making it easy to rotate API keys.
{% endhint %}

### gpu\_count <a href="#gpu_count" id="gpu_count"></a>

**Type**: `int` **Default**: `1` Number of GPUs per worker. Use for multi-GPU workloads.

```
@Endpoint(
    name="multi-gpu-training",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    gpu_count=4,  # Each worker gets 4 GPUs
    workers=2     # Maximum 2 workers = 8 GPUs total
)
async def train(data): ...
```

### execution\_timeout\_ms <a href="#execution_timeout_ms" id="execution_timeout_ms"></a>

**Type**: `int` **Default**: `0` (no limit) Maximum execution time for a single job in milliseconds. Jobs exceeding this timeout are terminated.

```
# 5 minute timeout
@Endpoint(
    name="training",
    gpu=GpuGroup.ANY,
    execution_timeout_ms=300000  # 5 * 60 * 1000
)
async def train(data): ...

# 30 second timeout for quick inference
@Endpoint(
    name="quick-inference",
    gpu=GpuGroup.ANY,
    execution_timeout_ms=30000
)
async def infer(data): ...
```

{% hint style="info" %}
The Flash SDK’s `runsync()` method uses your `execution_timeout_ms` value as the client-side HTTP timeout. If set to a positive value, the SDK waits that duration for the job to complete. If unset or set to `0`, the SDK defaults to a 60-second timeout. For long-running inference jobs, set `execution_timeout_ms` to prevent premature timeouts.
{% endhint %}

### flashboot <a href="#flashboot" id="flashboot"></a>

**Type**: `bool` **Default**: `True` Enables Flashboot for faster cold starts by pre-loading container images.

```
@Endpoint(
    name="fast-startup",
    gpu=GpuGroup.ANY,
    flashboot=True  # Default
)
async def process(data): ...
```

Set to `False` for debugging or compatibility reasons.

### image <a href="#image" id="image"></a>

**Type**: `str` **Default**: `None` Custom Docker image to deploy. When specified, the endpoint runs your Docker image instead of Flash’s managed workers.

```
from runpod_flash import Endpoint, GpuType

vllm = Endpoint(
    name="vllm-server",
    image="runpod/worker-vllm:stable-cuda12.1.0",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    env={"MODEL_NAME": "meta-llama/Llama-3.2-3B-Instruct"}
)

# Make HTTP calls to the deployed image
result = await vllm.post("/v1/completions", {"prompt": "Hello"})
```

See [Custom Docker images](use-custom-containers-with-flash.md) for complete documentation.

### scaler\_type <a href="#scaler_type" id="scaler_type"></a>

**Type**: `ServerlessScalerType` **Default**: Auto-selected based on endpoint type Scaling algorithm strategy. Defaults are automatically set:

* Queue-based: `QUEUE_DELAY` (scales based on queue depth)
* Load-balanced: `REQUEST_COUNT` (scales based on active requests)

```
from runpod_flash import Endpoint, ServerlessScalerType

@Endpoint(
    name="custom-scaler",
    gpu=GpuGroup.ANY,
    scaler_type=ServerlessScalerType.QUEUE_DELAY
)
async def process(data): ...
```

### scaler\_value <a href="#scaler_value" id="scaler_value"></a>

**Type**: `int` **Default**: `4` Parameter value for the scaling algorithm. With `QUEUE_DELAY`, represents target jobs per worker before scaling up.

```
# Scale up when > 2 jobs per worker (more aggressive)
@Endpoint(
    name="responsive",
    gpu=GpuGroup.ANY,
    scaler_value=2
)
async def process(data): ...
```

### template <a href="#template" id="template"></a>

**Type**: `PodTemplate` **Default**: `None` Advanced pod configuration overrides.

```
from runpod_flash import Endpoint, GpuGroup, PodTemplate

@Endpoint(
    name="custom-pod",
    gpu=GpuGroup.ANY,
    template=PodTemplate(
        containerDiskInGb=100,
        env=[{"key": "PYTHONPATH", "value": "/workspace"}]
    )
)
async def process(data): ...
```

## PodTemplate <a href="#podtemplate" id="podtemplate"></a>

`PodTemplate` provides advanced pod configuration options:

| Parameter                 | Type         | Description                                                           | Default |
| ------------------------- | ------------ | --------------------------------------------------------------------- | ------- |
| `containerDiskInGb`       | `int`        | Container disk size in GB                                             | 64      |
| `containerRegistryAuthId` | `str`        | ID of saved registry credentials for pulling private container images | `None`  |
| `env`                     | `list[dict]` | Environment variables as list of `{"key": "...", "value": "..."}`     | `None`  |

```
from runpod_flash import PodTemplate

template = PodTemplate(
    containerDiskInGb=100,
    containerRegistryAuthId="REGISTRY_CREDENTIAL_ID",
    env=[
        {"key": "PYTHONPATH", "value": "/workspace"},
        {"key": "CUDA_VISIBLE_DEVICES", "value": "0"}
    ]
)
```

To find the registry credential ID for `containerRegistryAuthId`, list your saved credentials with `runpodctl registry list` or check **Container Registry Authentication** in the <a href="https://console.runpod.io/user/settings" target="_blank">Runpod console settings</a>. See [Private images](use-custom-containers-with-flash.md#private-images) for a complete example.

{% hint style="success" %}
For simple environment variables, use the `env` parameter on `Endpoint` instead of `PodTemplate.env`.
{% endhint %}

### min\_cuda\_version <a href="#min_cuda_version" id="min_cuda_version"></a>

**Type**: `str` or `CudaVersion` **Default**: `"12.8"` for GPU endpoints, `None` for CPU endpoints Specifies the minimum CUDA driver version required on the host machine. GPU endpoints default to `"12.8"` to ensure workers run on hosts with recent CUDA drivers.

```
from runpod_flash import Endpoint, GpuType, CudaVersion

# Use the default (12.8)
@Endpoint(name="ml-inference", gpu=GpuType.NVIDIA_A100_80GB_PCIe)
async def infer(data): ...

# Override with string value
@Endpoint(
    name="legacy-compatible",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    min_cuda_version="12.4"
)
async def infer_legacy(data): ...

# Override with CudaVersion enum
@Endpoint(
    name="cuda-12",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    min_cuda_version=CudaVersion.V12_0
)
async def infer_cuda12(data): ...
```

This parameter has no effect on CPU endpoints.

{% hint style="info" %}
Valid CUDA versions: `CudaVersion.V11_1`, `V11_4`, `V11_7`, `V11_8`, `V12_0`, `V12_1`, `V12_2`, `V12_3`, `V12_4`, `V12_6`, `V12_8` (or equivalent strings like `"12.4"`). Invalid values raise a `ValueError`.
{% endhint %}

### Worker Python version <a href="#worker-python-version" id="worker-python-version"></a>

`Endpoint` doesn’t take a `python_version` parameter. Workers run Python 3.12 by default, whatever your local version. To target another version, pass `--python-version` to `flash build` or `flash deploy`:

```
flash deploy --python-version 3.11
```

Supported values are `3.10`, `3.11`, `3.12`, and `3.13`. The flag applies to every endpoint in the app because Flash ships a single tarball for the entire app.

{% hint style="warning" %}
Python 3.10, 3.11, and 3.13 workers incur approximately 7 GB of additional cold-start overhead on GPU endpoints because the GPU image’s PyTorch is built for Python 3.12, so PyTorch and its CUDA packages are installed again for the selected interpreter.
{% endhint %}

{% hint style="info" %}
Python 3.10 reaches end-of-life on 2026-10-31. Consider migrating to Python 3.11 or later.
{% endhint %}

You can run Flash from any local Python version from 3.10 to 3.14.

## EndpointJob <a href="#endpointjob" id="endpointjob"></a>

When using `Endpoint(id=...)` or `Endpoint(image=...)`, the `.run()` method returns an `EndpointJob` object for async operations:

```
ep = Endpoint(id="abc123")

# Submit a job
job = await ep.run({"prompt": "hello"})

# Check status
status = await job.status()  # "IN_PROGRESS", "COMPLETED", etc.

# Wait for completion
await job.wait(timeout=60)  # Optional timeout in seconds

# Access results
print(job.id)      # Job ID
print(job.output)  # Result payload
print(job.error)   # Error message if failed
print(job.done)    # True if completed/failed

# Cancel a job
await job.cancel()
```

## Configuration change behavior <a href="#configuration-change-behavior" id="configuration-change-behavior"></a>

When you change configuration and redeploy, Flash automatically updates your endpoint.

### Changes that recreate workers <a href="#changes-that-recreate-workers" id="changes-that-recreate-workers"></a>

These changes restart all workers:

* GPU configuration (`gpu`, `gpu_count`)
* CPU instance type (`cpu`)
* Docker image (`image`)
* Storage (`volume`)
* Datacenter (`datacenter`)
* Flashboot setting (`flashboot`)
* CUDA version requirement (`min_cuda_version`)
* Worker Python version (`--python-version`)

Workers are temporarily unavailable during recreation (typically 30-90 seconds).

### Changes that update settings only <a href="#changes-that-update-settings-only" id="changes-that-update-settings-only"></a>

These changes apply immediately with no downtime:

* Worker scaling (`workers`)
* Timeouts (`idle_timeout`, `execution_timeout_ms`)
* Scaler settings (`scaler_type`, `scaler_value`)
* Environment variables (`env`)
* Endpoint name (`name`)

```
# First deployment
@Endpoint(
    name="inference-api",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    workers=5,
    env={"MODEL": "v1"}
)
async def infer(data): ...

# Update scaling - no worker recreation
@Endpoint(
    name="inference-api",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,  # Same GPU
    workers=10,                          # Changed - updates settings only
    env={"MODEL": "v2"}                  # Changed - updates settings only
)
async def infer(data): ...

# Change GPU type - workers recreated
@Endpoint(
    name="inference-api",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,  # Changed - triggers recreation
    workers=10,
    env={"MODEL": "v2"}
)
async def infer(data): ...
```

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/configuration/parameters.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/configuration/parameters" target="_blank">Raise issue</a>
