---
description: >-
  Create a Flash app, test it locally, and deploy it to production. Review
  setup, configuration, deployment, and usage guidance for Runpod Flash.
---

# Build a Flash app

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

Flash apps let you build APIs to serve AI/ML workloads on Runpod Serverless. This guide walks you through the process of building a Flash app from scratch, from project initialization and local testing to production deployment.

{% hint style="success" %}
If you haven’t already, we recommend starting with the [Quickstart](get-started-with-flash.md) guide to get a feel for how Flash `@Endpoint` functions work.
{% endhint %}

## Requirements: <a href="#requirements" id="requirements"></a>

* You’ve [created a Runpod account](https://docs.runpod.io/accounts-billing/manage-accounts).
* You’ve [created a Runpod API key](https://docs.runpod.io/get-started/credentials).
* You’ve installed <a href="https://www.python.org/downloads/" target="_blank">Python 3.10, 3.11, 3.12, or 3.13</a>.

## Step 1: Initialize a new project <a href="#step-1-initialize-a-new-project" id="step-1-initialize-a-new-project"></a>

Create a new directory and install Flash using <a href="https://docs.astral.sh/uv/" target="_blank">uv</a>:

```
# Create the project directory and navigate into it:
mkdir flash_app
cd flash_app

# Install Flash:
uv venv
source .venv/bin/activate
uv pip install runpod-flash
```

Use the `flash init` command to generate a structured project template with a preconfigured application entry point:

```
uv run flash init .
```

Authenticate with Runpod:

```
uv run flash login
```

This opens your browser to authorize Flash. After you approve, your credentials are saved for all Flash CLI commands.

## Step 2: Explore the project template <a href="#step-2-explore-the-project-template" id="step-2-explore-the-project-template"></a>

This is the structure of the project template created by `flash init`: flash\_applb\_worker.pygpu\_worker.pycpu\_worker.py.env.example.gitignorepyproject.tomlrequirements.txtREADME.md This template includes:

* Example worker files with `@Endpoint` decorated functions for load-balanced and queue-based endpoints.
* Templates for `requirements.txt`, `.env.example`, `.gitignore`, etc.
* Pre-configured endpoint configurations for GPU and CPU workers.

When you start the server, it creates API endpoints at `/gpu/hello` and `/cpu/hello`, which call the endpoint functions described in their respective worker files.

## Step 3: Install Python dependencies <a href="#step-3-install-python-dependencies" id="step-3-install-python-dependencies"></a>

Install required dependencies:

```
uv pip install -r requirements.txt
```

## Step 4: Start the local API server <a href="#step-4-start-the-local-api-server" id="step-4-start-the-local-api-server"></a>

Use `flash dev` to start the API server:

```
uv run flash dev
```

Open a new terminal tab or window and test your endpoints using cURL:

```
# Test the queue-based GPU endpoint
curl -X POST http://localhost:8888/gpu_worker/runsync \
    -H "Content-Type: application/json" \
    -d '{"input": {"input_data": {"message": "Hello from the GPU"}}}'

# Test the load-balanced endpoint
curl -X POST http://localhost:8888/lb_worker/process \
    -H "Content-Type: application/json" \
    -d '{"input_data": {"message": "Hello from Flash"}}'
```

If you switch back to the terminal tab where you used `flash dev`, you’ll see the details of the job’s progress.

### Faster testing with auto-provisioning <a href="#faster-testing-with-auto-provisioning" id="faster-testing-with-auto-provisioning"></a>

For development with multiple endpoints, use `--auto-provision` to deploy all resources before testing:

```
uv run flash dev --auto-provision
```

This eliminates cold-start delays by provisioning all serverless endpoints upfront. Endpoints are cached and reused across server restarts, making subsequent runs faster. Resources are identified by name, so the same endpoint won’t be re-deployed if the configuration hasn’t changed.

## Step 5: Open the API explorer <a href="#step-5-open-the-api-explorer" id="step-5-open-the-api-explorer"></a>

Besides starting the API server, `flash dev` also starts an interactive API explorer. Point your web browser at <a href="http://localhost:8888/docs" target="_blank">http://localhost:8888/docs</a> to explore the API. To run endpoint functions in the explorer:

1. Expand one of the functions under **GPU Workers** or **CPU Workers**.
2. Click **Try it out** and then **Execute**.

You’ll get a response from your workers right in the explorer.

## Step 6: Customize your endpoints <a href="#step-6-customize-your-endpoints" id="step-6-customize-your-endpoints"></a>

To customize your endpoints:

1. Edit the `@Endpoint` functions in your worker files (`lb_worker.py`, `gpu_worker.py`, `cpu_worker.py`).
2. Add new worker files for new endpoints.
3. Test individual workers by running them as scripts (e.g., `python gpu_worker.py`).
4. Restart the development server to pick up changes.

### Example: Adding a custom GPU endpoint <a href="#example-adding-a-custom-gpu-endpoint" id="example-adding-a-custom-gpu-endpoint"></a>

To add a new GPU endpoint for image generation, create a new worker file or modify an existing one. For deployed apps, each queue-based function needs its own unique endpoint configuration:

```
from runpod_flash import Endpoint, GpuType

@Endpoint(
    name="image_generator",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,
    workers=2,
    dependencies=["diffusers", "torch", "transformers", "pillow"]
)
async def generate_image(prompt: str, width: int = 512, height: int = 512) -> dict:
    import torch
    from diffusers import StableDiffusionPipeline
    import base64
    import io

    pipeline = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float16
    ).to("cuda")

    image = pipeline(prompt=prompt, width=width, height=height).images[0]

    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()

    return {"image": img_str, "prompt": prompt}
```

This creates a new Serverless endpoint specifically for image generation. When deployed, it will be available at its own endpoint URL with its own `/run` or `/runsync` routes.

## Step 7: Deploy to Runpod <a href="#step-7-deploy-to-runpod" id="step-7-deploy-to-runpod"></a>

When you’re ready to deploy your app to Runpod, use `flash deploy`:

```
uv run flash deploy
```

This command:

1. Builds your application into a deployment artifact.
2. Uploads it to Runpod’s storage.
3. Provisions independent Serverless endpoints for each endpoint configuration.
4. Configures service discovery for inter-endpoint communication.

After deployment, you’ll receive URLs for all deployed endpoints, grouped by configuration type:

```
✓ Deployment Complete

Load-balanced endpoints:
  https://abc123xyz.api.runpod.ai  (lb_worker)
    POST   /process
    GET    /health

Queue-based endpoints:
  https://api.runpod.ai/v2/def456xyz  (gpu_worker)
  https://api.runpod.ai/v2/ghi789xyz  (cpu_worker)
```

All requests to deployed endpoints require authentication with your Runpod API key. For example:

```
# Call a load-balanced endpoint
curl -X POST https://abc123xyz.api.runpod.ai/process \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"input_data": {"message": "Hello from Flash"}}'

# Call a queue-based endpoint
curl -X POST https://api.runpod.ai/v2/def456xyz/runsync \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"input": {"input_data": {"message": "Hello from the GPU"}}}'
```

For detailed deployment options including environment management, see [Deploy Flash apps](deploy-flash-apps-to-runpod.md).

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Deploy Flash applications](deploy-flash-apps-to-runpod.md) for production use.
* [Configure hardware resources](endpoint-parameters.md) for your endpoints.
* [Monitor and troubleshoot](troubleshooting.md) your endpoints.

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/apps/build-app.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/apps/build-app" target="_blank">Raise issue</a>
