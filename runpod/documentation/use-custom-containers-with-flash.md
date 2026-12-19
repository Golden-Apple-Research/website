---
description: >-
  Deploy pre-built Docker images with Flash using Endpoint. Review setup,
  configuration, deployment, and usage guidance for Runpod Flash.
---

# Use custom containers with Flash

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

The `@Endpoint` decorator handles most use cases, allowing you to execute arbitrary Python code remotely without managing Docker images. However, for specialized environments that require custom Docker images, you can use `Endpoint(image=...)` to deploy your own Docker images.

## When to use custom Docker images <a href="#when-to-use-custom-docker-images" id="when-to-use-custom-docker-images"></a>

Use custom Docker images when you need:

* **Pre-built inference servers**: vLLM, TensorRT-LLM, or other specialized serving frameworks.
* **System-level dependencies**: Custom CUDA versions, cuDNN, or system libraries not installable via `pip`.
* **Baked-in models**: Large models pre-downloaded in the image to avoid runtime downloads.
* **Existing Serverless workers**: You already have a working Runpod Serverless Docker image.

{% hint style="success" %}
For most use cases, use `@Endpoint` with the `dependencies` parameter. It’s simpler, faster, and lets you execute arbitrary Python code remotely.
{% endhint %}

## Available Docker images <a href="#available-docker-images" id="available-docker-images"></a>

### Official Runpod workers <a href="#official-runpod-workers" id="official-runpod-workers"></a>

Runpod provides pre-built worker images for common frameworks:

| Framework     | Image name                   | Documentation                                                                           |
| ------------- | ---------------------------- | --------------------------------------------------------------------------------------- |
| vLLM          | `runpod/worker-vllm`         | [vLLM docs](https://docs.runpod.io/serverless/vllm/overview)                            |
| Automatic1111 | `runpod/worker-a1111:stable` | <a href="https://hub.docker.com/r/runpod/a1111" target="_blank">Docker Hub</a>          |
| ComfyUI       | `runpod/worker-comfy`        | <a href="https://hub.docker.com/r/runpod/worker-comfyui" target="_blank">Docker Hub</a> |

### Custom images <a href="#custom-images" id="custom-images"></a>

To create a custom Docker image:

1. [Build a handler function](https://docs.runpod.io/serverless/workers/handler-functions) to process requests.
2. [Create a Dockerfile](https://docs.runpod.io/serverless/workers/create-dockerfile) to build the image.
3. [Push the image to a registry](https://docs.runpod.io/serverless/workers/deploy).
4. Reference the image with `Endpoint(image=...)`.

## Deploy a custom image <a href="#deploy-a-custom-image" id="deploy-a-custom-image"></a>

1

Create an Endpoint with your image

```
from runpod_flash import Endpoint, GpuType

vllm = Endpoint(
    name="my-vllm-server",
    image="runpod/worker-vllm:stable-cuda12.1.0",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,
    workers=3,
    env={
        "MODEL_NAME": "microsoft/Phi-3.5-mini-instruct",
        "MAX_MODEL_LEN": "4096"
    }
)
```

2

Make requests

Use HTTP methods to call your deployed image:

```
import asyncio

async def main():
    # POST request
    result = await vllm.post("/v1/completions", {
        "prompt": "Explain quantum computing:",
        "max_tokens": 100
    })
    print(result)

    # GET request
    models = await vllm.get("/v1/models")
    print(models)

asyncio.run(main())
```

Or use queue-based calls:

```
import asyncio

async def main():
    # Submit job to queue
    job = await vllm.run({
        "input": {
            "prompt": "Explain quantum computing:",
            "max_tokens": 100
        }
    })

    # Wait for completion
    await job.wait()
    print(job.output)

asyncio.run(main())
```

## Private images <a href="#private-images" id="private-images"></a>

To deploy an image from a private registry, first save your registry credentials in the Runpod console, then reference the credential ID in your endpoint’s `PodTemplate` using the `containerRegistryAuthId` field:

```
from runpod_flash import Endpoint, GpuType, PodTemplate

vllm = Endpoint(
    name="private-vllm",
    image="ghcr.io/your-org/private-worker:latest",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,
    template=PodTemplate(
        containerDiskInGb=64,
        containerRegistryAuthId="REGISTRY_CREDENTIAL_ID"
    )
)
```

{% hint style="warning" %}
Without `containerRegistryAuthId`, Runpod cannot pull a private image, and workers fail to start.
{% endhint %}

To find the credential ID, list your saved registry credentials with the Runpod CLI:

```
runpodctl registry list
```

To create a new credential, use [`runpodctl registry create`](https://docs.runpod.io/runpodctl/reference/runpodctl-registry), or navigate to <a href="https://console.runpod.io/user/settings" target="_blank">Settings</a> in the Runpod console and scroll down to **Container Registry Authentication**. For GitHub Container Registry, use a personal access token scoped to `read:packages`.

## Complete example: vLLM inference <a href="#complete-example-vllm-inference" id="complete-example-vllm-inference"></a>

This example deploys vLLM and makes inference requests:

```
import asyncio
from runpod_flash import Endpoint, GpuType

# Configure vLLM endpoint
vllm = Endpoint(
    name="vllm-phi",
    image="runpod/worker-vllm:stable-cuda12.1.0",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,
    workers=3,
    env={
        "MODEL_NAME": "microsoft/Phi-3.5-mini-instruct",
        "MAX_MODEL_LEN": "4096",
        "GPU_MEMORY_UTILIZATION": "0.9",
        "MAX_CONCURRENCY": "30",
    }
)

async def main():
    # Generate text using queue-based call
    job = await vllm.run({
        "input": {
            "prompt": "Explain quantum computing in simple terms:",
            "max_tokens": 100,
            "temperature": 0.7
        }
    })

    await job.wait()

    # Extract the generated text
    text = job.output[0]['choices'][0]['tokens'][0]
    print(f"Generated text: {text}")

if __name__ == "__main__":
    asyncio.run(main())
```

## Configuration options <a href="#configuration-options" id="configuration-options"></a>

All standard `Endpoint` parameters work with custom images:

```
from runpod_flash import Endpoint, GpuType, DataCenter, NetworkVolume, PodTemplate

vol = NetworkVolume(name="model-storage", size=100, datacenter=DataCenter.US_GA_2)

vllm = Endpoint(
    name="custom-vllm",
    image="your-registry/image:tag",
    gpu=GpuType.NVIDIA_A100_80GB_PCIe,
    workers=(0, 5),
    idle_timeout=600,  # 10 minutes
    env={
        "MODEL_PATH": "/models/llama",
        "MAX_BATCH_SIZE": "32"
    },
    datacenter=DataCenter.US_GA_2,
    volume=vol,
    execution_timeout_ms=300000,  # 5 minutes
    template=PodTemplate(containerDiskInGb=100)
)
```

### CPU endpoints <a href="#cpu-endpoints" id="cpu-endpoints"></a>

For CPU workloads, use the `cpu` parameter:

```
from runpod_flash import Endpoint

cpu_worker = Endpoint(
    name="cpu-worker",
    image="your-registry/cpu-worker:latest",
    cpu="cpu5c-4-8"  # 4 vCPU, 8GB RAM
)
```

## Request/response format <a href="#request-response-format" id="request-response-format"></a>

### Queue-based requests <a href="#queue-based-requests" id="queue-based-requests"></a>

Use `.run()` with a dictionary payload in the format `{"input": {...}}`:

```
job = await endpoint.run({
    "input": {
        "param1": "value1",
        "param2": "value2"
    }
})

await job.wait()
print(job.output)  # Worker response
print(job.error)   # Error message if failed
```

### HTTP requests <a href="#http-requests" id="http-requests"></a>

Use `.get()`, `.post()`, `.put()`, `.delete()` for direct HTTP calls:

```
# POST request
result = await endpoint.post("/v1/completions", {"prompt": "Hello"})

# GET request
models = await endpoint.get("/v1/models")

# With custom headers
result = await endpoint.post(
    "/v1/completions",
    {"prompt": "Hello"},
    headers={"X-Custom-Header": "value"}
)
```

## EndpointJob reference <a href="#endpointjob-reference" id="endpointjob-reference"></a>

The `.run()` method returns an `EndpointJob` for async operations:

```
job = await endpoint.run({"input": {...}})

# Properties
job.id        # Job ID
job.output    # Result payload (after completion)
job.error     # Error message if failed
job.done      # True if completed/failed

# Methods
await job.status()           # Get current status
await job.wait(timeout=60)   # Wait for completion
await job.cancel()           # Cancel the job
```

## Limitations <a href="#limitations" id="limitations"></a>

* **Input format**: Queue-based calls require `{"input": {...}}` format.
* **Code execution**: Cannot execute arbitrary Python code remotely. Your Docker image must include all logic.
* **@Endpoint decorator**: The decorator pattern doesn’t work with `image=`. Use the instance pattern instead.
* **Handler required**: Your Docker image must implement a Runpod Serverless [handler function](https://docs.runpod.io/serverless/workers/handler-functions).

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Endpoint fails to initialize <a href="#endpoint-fails-to-initialize" id="endpoint-fails-to-initialize"></a>

**Problem**: Workers fail to start or crash immediately. **Solutions**:

* Verify your Docker image is compatible with [Runpod Serverless](https://docs.runpod.io/serverless/overview).
* Check environment variables are correct.
* Ensure the image includes a valid handler function.
* Check worker logs in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a>.

### Out of memory errors <a href="#out-of-memory-errors" id="out-of-memory-errors"></a>

**Problem**: Workers crash with CUDA OOM or RAM errors. **Solutions**:

* Use a larger GPU: `gpu=GpuType.NVIDIA_A100_80GB_PCIe`
* Reduce `GPU_MEMORY_UTILIZATION` for vLLM.
* Lower `MAX_MODEL_LEN` or batch size.
* Reduce `workers` to limit parallel execution.

### Authentication errors <a href="#authentication-errors" id="authentication-errors"></a>

**Problem**: Cannot download gated models or private images. **Solutions**:

* Add `HF_TOKEN` to `env` for Hugging Face gated models.
* For private images, save registry credentials in the <a href="https://console.runpod.io/user/settings" target="_blank">Runpod console</a> and pass the credential ID to your endpoint with `PodTemplate(containerRegistryAuthId=...)`. See [Private images](use-custom-containers-with-flash.md#private-images).

## Next steps <a href="#next-steps" id="next-steps"></a>

* [View all Endpoint parameters](endpoint-parameters.md)
* [Learn about vLLM deployment](https://docs.runpod.io/serverless/vllm/overview)
* [Build custom Serverless workers](https://docs.runpod.io/serverless/workers/overview)
* [Create Flash apps](build-a-flash-app.md)

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/custom-docker-images.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/custom-docker-images" target="_blank">Raise issue</a>
