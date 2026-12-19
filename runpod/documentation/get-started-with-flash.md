---
description: >-
  Run your first GPU workload with Flash in less than 5 minutes. Review setup,
  configuration, deployment, and usage guidance for Runpod Flash.
---

# Get started with Flash

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK quickstart](https://docs.runpod.io/sdk/quickstart). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

This quickstart gets you running GPU workloads on Runpod in minutes. You’ll execute a function on a remote GPU and see the results immediately.

## Requirements <a href="#requirements" id="requirements"></a>

* [Runpod account](https://docs.runpod.io/accounts-billing/manage-accounts) with a verified email address.
* [An API key](https://docs.runpod.io/get-started/credentials#api-keys) with **All** access permissions to your Runpod account.
* <a href="https://www.python.org/downloads/" target="_blank">Python 3.10 to 3.14</a> installed. Workers run Python 3.12 by default, whatever your local version.
* <a href="https://docs.astral.sh/uv/" target="_blank">uv</a> installed.

## Step 1: Install Flash <a href="#step-1-install-flash" id="step-1-install-flash"></a>

{% hint style="info" %}
Flash runs natively on macOS and Linux. Windows users can run Flash through [WSL2](use-flash-on-windows.md).
{% endhint %}

Create a virtual environment and install Flash using <a href="https://docs.astral.sh/uv/" target="_blank">uv</a>:

```
uv venv
source .venv/bin/activate
uv pip install runpod-flash
```

{% hint style="success" %}
When you create a project with `flash init`, Flash generates `AGENTS.md` (and `CLAUDE.md` as a symlink) with CLI-first rules for AI coding assistants. These files tell AI tools like Claude Code, Cursor, and Codex to use Flash commands instead of raw Runpod API calls. See [`flash init`](cli/init.md) for details.
{% endhint %}

### Optional: Install coding agent integration <a href="#optional-install-coding-agent-integration" id="optional-install-coding-agent-integration"></a>

If you’re using an AI coding agent like Claude Code, Cline, or Cursor, you can install the Flash skill package to give your agent detailed context about the Flash SDK:

```
npx skills add runpod/runpod-plugins-official
```

This enables your coding agent to provide more accurate Flash code suggestions and troubleshooting help.

## Step 2: Authenticate with Runpod <a href="#step-2-authenticate-with-runpod" id="step-2-authenticate-with-runpod"></a>

Log in to your Runpod account:

```
flash login

# If using uv:
uv run flash login
```

This opens your browser to authorize Flash. After you approve, your credentials are saved, allowing you to run Flash commands and scripts.

{% hint style="success" %}
Alternatively, you can set the `RUNPOD_API_KEY` environment variable or add it to a `.env` file. See [`flash login`](cli/login.md) for details.
{% endhint %}

## Step 3: Copy this code <a href="#step-3-copy-this-code" id="step-3-copy-this-code"></a>

Create a file called `gpu_demo.py` and paste this code into it:

```
import asyncio
from runpod_flash import Endpoint, GpuGroup

@Endpoint(
    name="flash-quickstart",
    gpu=GpuGroup.ANY, # Use any available GPU
    workers=3,
    idle_timeout=300, # Keep worker running for 5 minutes
    dependencies=["torch"]
)
def gpu_matrix_multiply(size):
    # IMPORTANT: Import packages INSIDE the function
    import torch

    # Get GPU name
    device_name = torch.cuda.get_device_name(0)

    # Create random matrices on the GPU
    A = torch.rand(size, size, device="cuda")
    B = torch.rand(size, size, device="cuda")

    # Multiply matrices on the GPU
    C = A @ B

    return {
        "matrix_size": size,
        "result_mean": C.mean().item(),
        "gpu": device_name
    }

# Call the function
async def main():
    print("Running matrix multiplication on Runpod GPU...")
    result = await gpu_matrix_multiply(1000)

    print(f"\n✓ Matrix size: {result['matrix_size']}x{result['matrix_size']}")
    print(f"✓ Result mean: {result['result_mean']:.4f}")
    print(f"✓ GPU used: {result['gpu']}")

if __name__ == "__main__":
    asyncio.run(main())
```

{% hint style="warning" %}
Make sure you activate your virtual environment in the same directory where you created the `gpu_demo.py` file. If you open a new terminal, run `source .venv/bin/activate` before executing the script.
{% endhint %}

## Step 4: Deploy the endpoint <a href="#step-4-deploy-the-endpoint" id="step-4-deploy-the-endpoint"></a>

From the directory that contains `gpu_demo.py`, deploy the endpoint:

```
flash deploy

# If using uv:
uv run flash deploy
```

Flash builds your project on your machine, uploads it, and creates the `flash-quickstart` endpoint. The app is named after the current directory, and the endpoint is deployed to the `production` environment:

```
✓ built quickstart  1 files, 0 deps, 0.2 MB
No app 'quickstart' found. Creating app and 'production' environment...

✓ uploaded  0.2 MB  1.3s
✓ deployed to production  2.3s

  flash-quickstart  https://api.runpod.ai/v2/abc123xyz/runsync

curl -X POST https://api.runpod.ai/v2/abc123xyz/runsync \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $RUNPOD_API_KEY" \
  -d '{"input": {}}'
```

The URL contains your endpoint ID (`abc123xyz` here). You’ll use it in [Step 9](get-started-with-flash.md#step-9-call-the-endpoint-from-any-language) to call the endpoint over HTTP. Don’t run the printed `curl` example as is in 1.21.0. Step 9 explains why.

{% hint style="info" %}
Every `flash` command and script prints a deprecation notice (a `FutureWarning` in scripts) because `runpod-flash` is moving into the [Runpod SDK](https://docs.runpod.io/sdk/overview). The notice doesn’t affect your deployment.
{% endhint %}

{% hint style="info" %}
`flash deploy` installs your endpoint’s dependencies into a local build directory before uploading. Flash leaves `torch`, `torchvision`, `torchaudio`, and `triton` out of the upload because the worker image already provides them, but a dependency that requires `torch` (such as `accelerate`) still downloads it during the local build. On Linux, that can be several GB. If the build runs out of disk space, remove that dependency, or exclude it with `--exclude <package>`. `--no-deps` also skips transitive dependencies, but it skips them for every package, so use it only if you list every dependency your code needs yourself. See [`flash deploy`](cli/deploy.md) for details.
{% endhint %}

## Step 5: Run it <a href="#step-5-run-it" id="step-5-run-it"></a>

Execute the script from the same directory:

```
python gpu_demo.py
```

Flash sends the call to your deployed endpoint and prints the result:

```
Running matrix multiplication on Runpod GPU...

✓ Matrix size: 1000x1000
✓ Result mean: 249.8286
✓ GPU used: NVIDIA RTX A5000
```

The first run takes about a minute while a worker starts. Later runs return in a few seconds while the worker is still warm.

{% hint style="warning" %}
The first request on a new worker can take longer than the 90 seconds `runpod-flash` 1.21.0 waits for a result, especially if the worker has to wait for a free GPU. If the script fails with `timed out after 90s. the endpoint may not be deployed or the worker is still starting` or `KeyError: 'matrix_size'`, the endpoint is deployed and the worker is still starting. Run the script again. See [First run fails after 90 seconds](get-started-with-flash.md#first-run-fails-after-90-seconds).
{% endhint %}

{% hint style="warning" %}
If you see `endpoint 'flash-quickstart' not found in app '...' environment 'production'`, the endpoint isn’t deployed for this directory. Run `flash deploy` from the directory that contains `gpu_demo.py`, then run the script again from that same directory.
{% endhint %}

{% hint style="success" %}
If you’re having authorization issues, you can set your API key directly in your terminal:

```
export RUNPOD_API_KEY="your_key"
```

Replace `your_key` with your actual API key from the <a href="https://console.runpod.io/user/settings" target="_blank">Runpod console</a>.
{% endhint %}

## Step 6: Update and run again <a href="#step-6-update-and-run-again" id="step-6-update-and-run-again"></a>

With your endpoint running, change an input and run the script again:

1.  Open `gpu_demo.py` and change the matrix size from `1000` to `2000`:

    ```
    result = await gpu_matrix_multiply(2000)
    ```
2.  Run the script again:

    ```
    python gpu_demo.py
    ```

This time, the result should appear in a few seconds because the worker is already warm. The argument is sent with the request, so you don’t need to redeploy. If you change the code inside `gpu_matrix_multiply` or its `@Endpoint` configuration, run `flash deploy` again so the endpoint picks up the new version. Workers that are already warm can keep serving the previous version for a few minutes while new workers replace them. If a result doesn’t reflect your change, or fails with `unexpected keyword argument` after you added a parameter, wait a minute and run the script again.

## Step 7: Understand what you just did <a href="#step-7-understand-what-you-just-did" id="step-7-understand-what-you-just-did"></a>

Let’s break down the code you just ran:

### Imports and setup <a href="#imports-and-setup" id="imports-and-setup"></a>

```
import asyncio
from runpod_flash import Endpoint, GpuGroup
```

* **`asyncio`**: Enables asynchronous execution (endpoint functions run async).
* **`Endpoint`**: The class that marks functions for remote execution.
* **`GpuGroup`**: Enum for selecting GPU types or groups of GPUs.

Flash automatically loads your credentials from `flash login` or the `RUNPOD_API_KEY` environment variable.

### The `@Endpoint` decorator <a href="#the-endpoint-decorator" id="the-endpoint-decorator"></a>

```
@Endpoint(
    name="flash-quickstart",
    gpu=GpuGroup.ANY,
    workers=3,
    idle_timeout=300,
    dependencies=["torch"]
)
def gpu_matrix_multiply(size):
    import torch

    # Get GPU name
    device_name = torch.cuda.get_device_name(0)

    # Create random matrices on the GPU
    A = torch.rand(size, size, device="cuda")
    B = torch.rand(size, size, device="cuda")

    # Multiply matrices on the GPU
    C = A @ B

    return {
        "matrix_size": size,
        "result_mean": C.mean().item(),
        "gpu": device_name
    }
```

The `@Endpoint` decorator configures everything in one place:

* **`name`**: Identifies your endpoint in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a>.
* **`gpu`**: Which GPU to use (`GpuGroup.ANY` accepts any available GPU for faster provisioning).
* **`workers`**: Maximum parallel workers (allows 3 concurrent executions).
* **`idle_timeout`**: Seconds a worker stays active after completing a request before scaling down. Setting this to 300 (5 minutes) gives you more time to iterate on your code while the worker remains warm.
* **`dependencies`**: Python packages your function needs. `torch` is already in the worker image, so Flash leaves it out of the upload.
* **Function body**: Runs on the remote worker, not your local machine. `device="cuda"` creates the matrices in GPU memory, so the multiplication runs on the GPU.
* **Return value**: The result is returned to your local machine as a Python dictionary.

See [GPU types](gpu-types-1.md) for available GPUs or [endpoint functions](create-endpoints.md) for all configuration options.

{% hint style="warning" %}
You must import packages **inside the function body**, not at the top of your file. These imports need to happen on the remote worker.
{% endhint %}

### Calling the function <a href="#calling-the-function" id="calling-the-function"></a>

```
async def main():
    print("Running matrix multiplication on Runpod GPU...")
    result = await gpu_matrix_multiply(1000)

    print(f"\n✓ Matrix size: {result['matrix_size']}x{result['matrix_size']}")
    print(f"✓ Result mean: {result['result_mean']:.4f}")
    print(f"✓ GPU used: {result['gpu']}")

if __name__ == "__main__":
    asyncio.run(main())
```

Here’s what happens when you call an `@Endpoint` decorated function:

1. Flash looks up the endpoint by its `name` in your app (the current directory name) and environment (`production` by default). `flash deploy` must have created it first.
2. Flash sends the function’s arguments to the endpoint.
3. A GPU worker runs the deployed function with those arguments.
4. The result is returned to your local machine as a Python dictionary, where it’s printed in your terminal.

Everything outside the `@Endpoint` function (all the `print` statements, etc.) runs **locally on your machine**. Only the decorated function runs remotely.

## Step 8: Run multiple operations in parallel <a href="#step-8-run-multiple-operations-in-parallel" id="step-8-run-multiple-operations-in-parallel"></a>

Flash makes it easy to run multiple GPU operations concurrently. Replace your `main()` function with the code below, and keep the `if __name__ == "__main__":` block at the end of the file. Without it, the script exits without printing anything.

```
async def main():
    print("Running 3 matrix operations in parallel...")

    # Run all three operations at once
    results = await asyncio.gather(
        gpu_matrix_multiply(500),
        gpu_matrix_multiply(1000),
        gpu_matrix_multiply(2000)
    )

    # Print results
    for i, result in enumerate(results, 1):
        print(f"\n{i}. Size: {result['matrix_size']}x{result['matrix_size']}")
        print(f"   Mean: {result['result_mean']:.4f}")
        print(f"   GPU: {result['gpu']}")

if __name__ == "__main__":
    asyncio.run(main())
```

You only changed code outside the `@Endpoint` function, so you don’t need to redeploy. Run the script again:

```
python gpu_demo.py
```

All three requests are sent at the same time. They run in parallel when several workers are up (`workers=3`), or one after another on a single warm worker:

```
Running 3 matrix operations in parallel...

1. Size: 500x500
   Mean: 125.3097
   GPU: NVIDIA RTX A5000

2. Size: 1000x1000
   Mean: 249.9442
   GPU: NVIDIA RTX A5000

3. Size: 2000x2000
   Mean: 500.1321
   GPU: NVIDIA RTX A5000
```

## Step 9: Call the endpoint from any language <a href="#step-9-call-the-endpoint-from-any-language" id="step-9-call-the-endpoint-from-any-language"></a>

Your endpoint is a standard [Serverless endpoint](https://docs.runpod.io/serverless/endpoints/send-requests), so any language that can send HTTP requests can call it. The JSON `input` object holds the function’s arguments by name. `flash login` stores your API key for Flash, but `curl` needs it in an environment variable. Export it first, replacing `your_key` with your API key from the <a href="https://console.runpod.io/user/settings" target="_blank">Runpod console</a>:

```
export RUNPOD_API_KEY="your_key"
```

Submit a job with `/run`, using the endpoint ID from Step 4:

```
curl -X POST https://api.runpod.ai/v2/ENDPOINT_ID/run \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $RUNPOD_API_KEY" \
  -d '{"input": {"size": 500}}'
```

```
{"id": "50e2248c-55c3-4f61-b633-35e447a4d82d-u2", "status": "IN_QUEUE"}
```

Then poll `/status` with the job ID until `status` is `COMPLETED`:

```
curl https://api.runpod.ai/v2/ENDPOINT_ID/status/JOB_ID \
  -H "Authorization: Bearer $RUNPOD_API_KEY"
```

```
{
  "id": "50e2248c-55c3-4f61-b633-35e447a4d82d-u2",
  "status": "COMPLETED",
  "output": {"gpu": "NVIDIA RTX A5000", "matrix_size": 500, "result_mean": 124.87},
  "delayTime": 15,
  "executionTime": 189
}
```

Use `/run` and `/status` for long jobs and cold starts. `/runsync` returns the result in one request but waits at most 90 seconds by default, then returns `IN_QUEUE` or `IN_PROGRESS` and you poll `/status` anyway.

{% hint style="warning" %}
Always send at least one key in `input`. Runpod drops a job whose `input` is empty (`{"input": {}}`), and after about 40 seconds it fails with `job timed out after 1 retries`. The curl example that `flash deploy` prints in `runpod-flash` 1.21.0 and earlier uses an empty `input`, so replace it with your function’s arguments.
{% endhint %}

## Clean up <a href="#clean-up" id="clean-up"></a>

When you’re done testing, clean up the endpoints:

```
# List all endpoints
flash undeploy list

# Remove the quickstart endpoint
flash undeploy flash-quickstart

# Or remove all endpoints
flash undeploy --all

# If using uv:
uv run flash undeploy list
uv run flash undeploy flash-quickstart
uv run flash undeploy --all
```

## Next steps <a href="#next-steps" id="next-steps"></a>

You’ve successfully run GPU code on Runpod! Now you’re ready to learn more about Flash:

## Generate images with Flash <a href="#r_qmimndq6lkn4t9" id="r_qmimndq6lkn4t9"></a>

Use Stable Diffusion XL to generate images from text prompts.

## Endpoint functions <a href="#r_1amimndq6lkn4t9" id="r_1amimndq6lkn4t9"></a>

Learn how to configure and optimize endpoint functions.

## Build Flash apps <a href="#r_1qmimndq6lkn4t9" id="r_1qmimndq6lkn4t9"></a>

Deploy production APIs.

## Explore Flash examples <a href="#r_2amimndq6lkn4t9" id="r_2amimndq6lkn4t9"></a>

Browse example Flash scripts and apps on GitHub.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Endpoint not found <a href="#endpoint-not-found" id="endpoint-not-found"></a>

```
RuntimeError: endpoint 'flash-quickstart' not found in app 'quickstart' environment 'production'. deploy it first with 'flash deploy'.
```

**Solution**: Calling an `@Endpoint` function sends the request to an endpoint you’ve already deployed. Run `flash deploy` from the directory that contains your script, then run the script from that same directory. Flash uses the directory name as the app name, so running from a different directory looks up a different app.

### First run fails after 90 seconds <a href="#first-run-fails-after-90-seconds" id="first-run-fails-after-90-seconds"></a>

**Issue**: The first run fails with one of these errors:

```
RuntimeError: request to endpoint 'flash-quickstart' timed out after 90s. the endpoint may not be deployed or the worker is still starting. deploy with 'flash deploy' or increase timeout with FLASH_SENTINEL_TIMEOUT env var.
```

```
KeyError: 'matrix_size'
```

**Cause**: `runpod-flash` 1.21.0 waits up to 90 seconds for a result. The first request on a new worker can take longer: the worker may wait for a free GPU, then it starts and runs your function. The endpoint is deployed, and the request keeps running after the error. **Solution**: Run the script again. The worker keeps starting after the error, so the next run is faster. Raising `FLASH_SENTINEL_TIMEOUT` above 90 doesn’t help in 1.21.0: the request returns at 90 seconds with the job still running, and the script fails with the `KeyError` instead. To see whether a worker is up, check the endpoint’s health with its ID from `flash deploy`. `curl` reads your API key from the `RUNPOD_API_KEY` environment variable, which `flash login` doesn’t set, so export it first:

```
export RUNPOD_API_KEY="your_key"
curl https://api.runpod.ai/v2/ENDPOINT_ID/health \
  -H "Authorization: Bearer $RUNPOD_API_KEY"
```

A non-zero `workers.throttled` means the worker is waiting for a GPU. A non-zero `workers.idle`, `workers.ready`, or `workers.running` means a worker is up.

### Job timed out after 1 retries <a href="#job-timed-out-after-1-retries" id="job-timed-out-after-1-retries"></a>

```
RuntimeError: remote execution failed: job timed out after 1 retries
```

**Solution**: The worker stopped responding while it held the job. Two common causes:

* **Empty input over HTTP**: a request with `{"input": {}}` never reaches your function. Send at least one argument, as shown in [Step 9](get-started-with-flash.md#step-9-call-the-endpoint-from-any-language).
* **Redeploying during a request**: `flash deploy` replaces running workers, so a request that’s in progress fails. Wait for running requests to finish before you redeploy, or run the request again.

### Authentication error <a href="#authentication-error" id="authentication-error"></a>

`flash` commands print:

```
No RunPod API key found. Set one with:
```

Scripts that call an endpoint fail with:

```
httpx.HTTPStatusError: Client error '401 Unauthorized' for url 'https://api.runpod.ai/v2/flash/runsync'
```

**Solution**: Run `flash login` to authenticate with your Runpod account:

```
flash login

# If using uv:
uv run flash login
```

Alternatively, set the `RUNPOD_API_KEY` environment variable:

```
export RUNPOD_API_KEY="your_key"
```

### Template name conflict <a href="#template-name-conflict" id="template-name-conflict"></a>

```
Error: endpoint template names must be unique
```

**Solution**: Each endpoint needs a unique `name`. If you’ve deployed an endpoint before with the same name, either:

* Use a different name for your new endpoint
* Undeploy the existing endpoint with `flash undeploy <name> --force`

### Job stuck in queue <a href="#job-stuck-in-queue" id="job-stuck-in-queue"></a>

Requests wait for minutes, and the endpoint’s [health check](get-started-with-flash.md#first-run-fails-after-90-seconds) shows `"throttled": 1` with no idle or running workers. **Solution**: No GPU of the types you selected is free. `GpuGroup.ANY` (used in this quickstart) accepts any available GPU. If you narrowed `gpu` to specific types, list several so Flash can fall back:

```
from runpod_flash import Endpoint, GpuType

@Endpoint(
    name="flash-quickstart",
    gpu=[
        GpuType.NVIDIA_GEFORCE_RTX_4090,
        GpuType.NVIDIA_RTX_A5000,
        GpuType.NVIDIA_RTX_A6000
    ],
    dependencies=["torch"]
)
def gpu_matrix_multiply(size):
    ...
```

You can also check <a href="https://console.runpod.io/serverless" target="_blank">GPU availability</a> in the console.

### Import errors <a href="#import-errors" id="import-errors"></a>

```
ModuleNotFoundError: No module named 'numpy'
```

**Solution**: Move imports inside the `@Endpoint` function:

```
@Endpoint(name="compute", gpu=GpuGroup.ANY, dependencies=["numpy"])
def my_function():
    import numpy as np  # Import here, not at top of file
    # ...
```

See the [execution model](execution-model.md#common-execution-issues) for more troubleshooting.Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/quickstart.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/quickstart" target="_blank">Raise issue</a>
