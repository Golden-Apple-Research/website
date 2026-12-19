---
description: >-
  Install the runpod Python package, log in with the rp CLI, and run your first
  function on a Runpod GPU in a few minutes, then deploy it as an endpoint.
---

# Get started with the Runpod SDK

This quickstart takes you from installing the Runpod SDK to running a function on a cloud GPU. You’ll write a small app, run it in a live development session, and deploy it as a Serverless endpoint.

## Requirements <a href="#requirements" id="requirements"></a>

* A [Runpod account](https://docs.runpod.io/accounts-billing/manage-accounts) with a verified email address.
* <a href="https://www.python.org/downloads/" target="_blank">Python 3.11 to 3.14</a>.

## Step 1: Install the SDK <a href="#step-1-install-the-sdk" id="step-1-install-the-sdk"></a>

Create a project directory and a virtual environment, then install the `runpod` package:

```
mkdir hello-runpod && cd hello-runpod
python -m venv .venv
source .venv/bin/activate
pip install runpod

# If using uv:
uv init && uv add runpod
```

Installing the package also installs the `rp` CLI.

{% hint style="info" %}
This quickstart requires `runpod` 2.0 or later. If you already have an older version installed, upgrade with `pip install --upgrade runpod` (or `uv add 'runpod>=2'`).
{% endhint %}

## Step 2: Log in <a href="#step-2-log-in" id="step-2-log-in"></a>

Authenticate with your Runpod account:

```
rp login

# If using uv:
uv run rp login
```

This opens your browser so you can approve access. After you approve, copy the API key the console shows and paste it at the prompt in your terminal. Your credentials are saved to `~/.runpod/config.toml`, and both the SDK and the CLI use them from then on.

{% hint style="success" %}
To skip the browser, run `rp login --api-key API_KEY` with a key from the <a href="https://console.runpod.io/user/settings" target="_blank">API keys page</a>, or set the `RUNPOD_API_KEY` environment variable.
{% endhint %}

## Step 3: Write your app <a href="#step-3-write-your-app" id="step-3-write-your-app"></a>

Create a file called `main.py` with the following code:

```
import runpod

app = runpod.App("quickstart")

@app.queue(gpu=runpod.GpuGroup.ANY, workers=(0, 3), dependencies=["torch"])
def matrix_multiply(size: int):
    # Import packages inside the function so they load on the worker
    import torch

    a = torch.rand(size, size, device="cuda")
    b = torch.rand(size, size, device="cuda")
    c = a @ b

    return {
        "size": size,
        "mean": c.mean().item(),
        "gpu": torch.cuda.get_device_name(0),
    }

@runpod.local_entrypoint
def main():
    result = matrix_multiply.remote(2000)
    print(f"Matrix size: {result['size']}x{result['size']}")
    print(f"Result mean: {result['mean']:.4f}")
    print(f"GPU used: {result['gpu']}")
```

This code does three things:

* `runpod.App("quickstart")` creates an app to hold your resources.
* `@app.queue(...)` turns `matrix_multiply` into an autoscaling queue endpoint that runs on any available GPU, scales between 0 and 3 workers, and installs `torch` on each worker. To request specific hardware, use a short name such as `gpu="4090"` or `gpu="H100"`.
* `@runpod.local_entrypoint` marks `main` as the code that runs on your machine. Calling `matrix_multiply.remote(2000)` sends the work to Runpod and waits for the result.

{% hint style="warning" %}
Import installed packages such as `torch` inside the remote function body, not at the top of the file. Top-level imports run on your machine, where the package may not be installed.
{% endhint %}

## Step 4: Run a live development session <a href="#step-4-run-a-live-development-session" id="step-4-run-a-live-development-session"></a>

Start a development session:

```
rp flash dev main.py
```

The CLI creates a temporary endpoint, runs `main`, and streams worker logs back to your terminal. The first run takes longer while Runpod provisions a worker and installs dependencies:

```
Matrix size: 2000x2000
Result mean: 500.0412
GPU used: NVIDIA RTX A5000
```

Edit `main.py`, for example by changing `2000` to `4000`, and run it again. Later runs reuse the warm worker, so they return much faster. When you’re done, press Ctrl-C. The session waits for the running entrypoint to finish and then deletes the temporary endpoints.

## Step 5: Deploy your app <a href="#step-5-deploy-your-app" id="step-5-deploy-your-app"></a>

When your app works the way you want, deploy it:

```
rp flash deploy
```

This creates production endpoints that stay up after you close your terminal. List your deployed apps with:

```
rp flash app list
```

## Clean up <a href="#clean-up" id="clean-up"></a>

To delete the endpoints you deployed, run:

```
rp flash undeploy --app quickstart
```

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Learn what’s in the SDK](runpod-python-sdk.md), including tasks, HTTP services, and storage.
* [Build a multi-resource app](build-an-app.md) step by step.
* [Configure resources](resource-parameters.md) such as GPUs, workers, and storage.
* [Review the CLI commands](rp-cli-reference.md).
* [Call an existing endpoint](https://docs.runpod.io/serverless/endpoints/send-requests) with `runpod.Endpoint`.

Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/sdk/quickstart.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/sdk/quickstart" target="_blank">Raise issue</a>
