---
description: >-
  Reference for every resource parameter on @app.queue, @app.api, and @app.task
  in the Runpod SDK, including defaults and which decorators support each one.
---

# Resource parameters

Every resource in a Runpod SDK app is configured through keyword arguments on its decorator: `@app.queue`, `@app.api`, or `@app.task`. This page lists each parameter, its default, and which decorators accept it.

{% hint style="info" %}
The parameters on this page require `runpod` 2.0 or later.
{% endhint %}

## Parameter overview <a href="#parameter-overview" id="parameter-overview"></a>

| Parameter              | Type                                    | Default                  | Queue | API | Task |
| ---------------------- | --------------------------------------- | ------------------------ | ----- | --- | ---- |
| `name`                 | `str`                                   | Function or class name   | Yes   | Yes | Yes  |
| `gpu`                  | `str`, `GpuGroup`, `GpuType`, or a list | Any GPU                  | Yes   | Yes | Yes  |
| `cpu`                  | `str` or a list                         | `None`                   | Yes   | Yes | Yes  |
| `gpu_count`            | `int`                                   | `1`                      | Yes   | Yes | Yes  |
| `workers`              | `int` or `(min, max)`                   | `(0, 3)`                 | Yes   | Yes | No   |
| `idle_timeout`         | `int` (seconds)                         | `60`                     | Yes   | Yes | No   |
| `dependencies`         | `list[str]`                             | `None`                   | Yes   | Yes | Yes  |
| `system_dependencies`  | `list[str]`                             | `None`                   | Yes   | Yes | Yes  |
| `mounts`               | `dict[str, Volume]`                     | `None`                   | Yes   | Yes | Yes  |
| `env`                  | `dict`                                  | `None`                   | Yes   | Yes | Yes  |
| `datacenter`           | `str` or a list                         | `None` (any)             | Yes   | Yes | Yes  |
| `image`                | `str`                                   | Runpod runtime image     | Yes   | Yes | Yes  |
| `registry_auth`        | `str`                                   | `None`                   | Yes   | Yes | Yes  |
| `model`                | `runpod.Model`                          | `None`                   | Yes   | Yes | No   |
| `max_concurrency`      | `int`                                   | `1`                      | Yes   | No  | No   |
| `execution_timeout_ms` | `int`                                   | `0` (no limit)           | Yes   | Yes | No   |
| `flashboot`            | `bool`                                  | `True`                   | Yes   | Yes | No   |
| `scaler_type`          | `str`                                   | Depends on resource type | Yes   | Yes | No   |
| `scaler_value`         | `int`                                   | `4`                      | Yes   | Yes | No   |
| `min_cuda_version`     | `str`                                   | `None`                   | Yes   | Yes | Yes  |
| `accelerate_downloads` | `bool`                                  | `True`                   | Yes   | Yes | Yes  |
| `container_disk_gb`    | `int`                                   | 30 (GPU), 10 (CPU)       | Yes   | Yes | Yes  |

The SDK validates parameters when the decorator runs, so a typo in a GPU name or an invalid worker range fails when you import the module, not when you deploy.

## Hardware <a href="#hardware" id="hardware"></a>

### gpu <a href="#gpu" id="gpu"></a>

The GPU or GPUs to run on. Accepts a short name such as `"4090"`, `"H100"`, or `"B200"`, a GPU pool such as `runpod.GpuGroup.ADA_24`, an exact device such as `runpod.GpuType.NVIDIA_H100_80GB_HBM3`, or a list of these.

```
@app.queue(gpu="H100")
def infer(prompt: str): ...

@app.queue(gpu=["H100", "A100"])
def infer_with_fallback(prompt: str): ...
```

If you set neither `gpu` nor `cpu`, the resource can run on any GPU. See [GPU types](gpu-types.md) for every option and how each form is matched to hardware.

### cpu <a href="#cpu" id="cpu"></a>

A CPU instance type, such as `"cpu3c-1-2"`, or a list of them. `cpu` and `gpu` are mutually exclusive. See [CPU types](cpu-types.md).

```
@app.queue(cpu="cpu3c-2-4")
def preprocess(data: dict): ...
```

### gpu\_count <a href="#gpu_count" id="gpu_count"></a>

The number of GPUs per worker, or per Pod for tasks. Must be 1 or higher.

```
@app.task(gpu="H100", gpu_count=4)
def train(): ...
```

### min\_cuda\_version <a href="#min_cuda_version" id="min_cuda_version"></a>

The minimum CUDA version the host must support. Valid values are `"11.8"` and `"12.0"` through `"13.0"`. Setting it on a CPU resource raises an error.

```
@app.queue(gpu="4090", min_cuda_version="12.8")
def infer(): ...
```

### container\_disk\_gb <a href="#container_disk_gb" id="container_disk_gb"></a>

The size of the worker’s container disk in GB. Defaults to 30 GB for GPU resources and 10 GB for CPU resources. Increase it when your function writes large temporary files.

## Scaling <a href="#scaling" id="scaling"></a>

Scaling parameters apply to queue and API resources. Tasks don’t scale: each call provisions one Pod.

### workers <a href="#workers" id="workers"></a>

The minimum and maximum number of workers. Pass a tuple `(min, max)`, or an integer to set only the maximum with a minimum of 0.

```
@app.queue(gpu="4090", workers=5)        # Scales between 0 and 5
def a(): ...

@app.queue(gpu="4090", workers=(1, 10))  # Keeps 1 warm, scales to 10
def b(): ...
```

The default is `(0, 3)`, so resources scale to zero when idle.

### idle\_timeout <a href="#idle_timeout" id="idle_timeout"></a>

How many seconds a worker stays running after it finishes a request before it scales down. Set it to a whole number from 1 to 3600. The default is 60.

### scaler\_type and scaler\_value <a href="#scaler_type-and-scaler_value" id="scaler_type-and-scaler_value"></a>

The autoscaling strategy and its threshold. `scaler_type` is `"QUEUE_DELAY"` or `"REQUEST_COUNT"`. Queue resources default to `QUEUE_DELAY`, and API resources default to `REQUEST_COUNT`. `scaler_value` defaults to 4. To learn how each strategy works, see [Endpoint settings](https://docs.runpod.io/serverless/endpoints/endpoint-configurations).

### max\_concurrency <a href="#max_concurrency" id="max_concurrency"></a>

How many jobs a single queue worker processes at the same time. The default is 1. Raise it for I/O-bound functions that spend most of their time waiting.

### execution\_timeout\_ms <a href="#execution_timeout_ms" id="execution_timeout_ms"></a>

The maximum time a single job can run, in milliseconds. The default is 0, which means no limit.

### flashboot <a href="#flashboot" id="flashboot"></a>

Whether to use FlashBoot to reduce cold starts. Enabled by default.

## Code and dependencies <a href="#code-and-dependencies" id="code-and-dependencies"></a>

### dependencies and system\_dependencies <a href="#dependencies-and-system_dependencies" id="dependencies-and-system_dependencies"></a>

Python packages and system (apt) packages to install on the worker. Import Python packages inside the function body, not at the top of the file, so your local machine doesn’t need them.

```
@app.queue(
    gpu="4090",
    dependencies=["transformers", "pillow"],
    system_dependencies=["ffmpeg"],
)
def caption(image_url: str):
    from transformers import pipeline
    ...
```

When you deploy, the SDK also installs the packages listed in your project’s `requirements.txt`. On the built-in GPU images, `torch`, `torchvision`, `torchaudio`, and `triton` are already installed, so they’re left out of the build. See [Deploy an app](deploy-an-app.md#what-goes-into-a-build).

### accelerate\_downloads <a href="#accelerate_downloads" id="accelerate_downloads"></a>

Uses faster downloads for dependencies and model files. Enabled by default. Disable it if you run into compatibility issues.

### image and registry\_auth <a href="#image-and-registry_auth" id="image-and-registry_auth"></a>

By default, resources run on Runpod’s runtime images, which already include Python and the SDK runtime. Use `image` to run on your own container image, and `registry_auth` to name saved credentials for a private registry:

```
@app.queue(
    gpu="4090",
    image="ghcr.io/my-org/my-image:latest",
    registry_auth="my-ghcr",
)
def infer(): ...
```

Save registry credentials with `rp registry add`. See [Secrets and registries](rp-cli-reference.md#secrets-and-registries).

## Data and environment <a href="#data-and-environment" id="data-and-environment"></a>

### mounts <a href="#mounts" id="mounts"></a>

Maps paths on the worker to volumes. Queue and API resources support one volume at `/runpod-volume`. Tasks support one network volume and one global volume at different paths.

```
models = runpod.NetworkVolume("models", size=100)

@app.queue(gpu="4090", mounts={"/runpod-volume": models})
def infer(): ...
```

See [Storage](storage.md).

### env <a href="#env" id="env"></a>

Environment variables for the worker. Values can be plain strings or `runpod.Secret` references. Runpod saves plain strings as written in the endpoint or task configuration, but keeps secret values encrypted until the worker starts. Use `runpod.Secret` for tokens, keys, and passwords:

```
@app.queue(
    gpu="4090",
    env={
        "LOG_LEVEL": "INFO",
        "HF_TOKEN": runpod.Secret("hf-token"),
    },
)
def infer(): ...
```

`rp flash deploy` prints a warning when a variable whose name ends in `_TOKEN`, `_KEY`, `_SECRET`, or `_PASSWORD` has a plain string value. The warning names the variable and suggests `rp secret add`, and the deployment continues. Create secrets with `rp secret add`. Secret values never pass through the SDK. Runpod sets runtime identity and credential variables on deployed workers, so `rp flash deploy` fails if `env` uses a reserved name. Queue and API resources can’t use these names:

* Credentials: `RUNPOD_API_KEY` and `RUNPOD_AI_API_KEY`.
* Worker identity: `RUNPOD_ENDPOINT_ID`, `RUNPOD_POD_ID`, `RUNPOD_BUILD_ID`, and `RUNPOD_RUNTIME_KIND`.
* App identity: `FLASH_APP_NAME`, `FLASH_ENVIRONMENT`, `FLASH_RESOURCE_NAME`, and `FLASH_BUILD_ARTIFACT_PATH`.
* Task and dev session internals: `RUNPOD_TASK_TOKEN`, `RUNPOD_TASK_PORT`, `RUNPOD_DEV_APP`, `RUNPOD_DEV_RESOURCE`, and `RUNPOD_DEV_SESSION`.

Tasks can’t use any name that starts with `RUNPOD_` or `FLASH_`, in any letter case. They also can’t use `PYTHONPATH`, `PYTHONHOME`, or `LD_PRELOAD`. If your code needs its own Runpod API key, store it as a secret under a name that isn’t reserved:

```
@app.queue(cpu="cpu3c-1-2", env={"MY_RUNPOD_API_KEY": runpod.Secret("runpod-api-key")})
def manage(): ...
```

To call other resources in the same app, you don’t need a key. See [Calls from deployed workers](deploy-an-app.md#calls-from-deployed-workers).

{% hint style="warning" %}
Values in a local `.env` file aren’t sent to workers, and `.env` files are always left out of deployments. Pass every variable your workers need through `env`.
{% endhint %}

### model <a href="#model" id="model"></a>

A Hugging Face model that Runpod stages on the host before the worker starts, so cold starts don’t download weights. Available on queue and API resources. Tasks download weights themselves.

```
llama = runpod.Model("meta-llama/Llama-3.1-8B-Instruct")

@app.queue(gpu="H100", model=llama, env={"HF_TOKEN": runpod.Secret("hf-token")})
def chat(prompt: str):
    import vllm

    llm = vllm.LLM(model=str(llama.path))
    return llm.generate(prompt)
```

Inside the worker, `llama.path` points to the staged weights. Libraries that use the standard Hugging Face cache, such as `transformers` and `vllm`, also find the weights automatically. Gated models need an `HF_TOKEN` on the same resource, from an account that has accepted the model’s terms on its Hugging Face model page. A token from an account without access to the model still fails.

### datacenter <a href="#datacenter" id="datacenter"></a>

Restricts the resource to one or more data centers, such as `"US-KS-2"` or `["US-KS-2", "EU-RO-1"]`. Lowercase and underscores are accepted. By default, the resource can run in any data center. Supported values: `US-CA-2`, `US-IL-1`, `US-KS-2`, `US-MO-1`, `US-MO-2`, `US-NC-2`, `US-NE-1`, `US-WA-1`, `EU-CZ-1`, `EU-RO-1`, and `EUR-NO-1`.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Choose GPUs](gpu-types.md) for your resources.
* [Attach storage](storage.md) with `mounts`.
* [Review recommended settings](configuration-best-practices.md) for production and development.

Last modified on December 7, 2026<a href="https://github.com/runpod/docs/edit/main/sdk/configuration/parameters.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/sdk/configuration/parameters" target="_blank">Raise issue</a>
