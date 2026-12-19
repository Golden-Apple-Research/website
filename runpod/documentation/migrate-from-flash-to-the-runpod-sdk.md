---
description: >-
  Move an existing Flash project to the unified Runpod SDK: install runpod,
  update CLI commands and code, check behavior changes, and test before
  redeploying.
---

# Migrate from Flash to the Runpod SDK

Flash is now part of the `runpod` Python package, so there’s one SDK, one package to install, and one CLI. This guide shows where each part of Flash lives in the Runpod SDK and walks you through moving an existing Flash project over.

{% hint style="info" %}
**`runpod-flash` is deprecated.** Your existing Flash code and deployed endpoints keep working, but after the deprecation date listed on the [Flash overview](https://docs.runpod.io/flash/overview), the package gets no fixes or updates. New features land only in the `runpod` package. For details, see the [deprecation timeline](migrate-from-flash-to-the-runpod-sdk.md#flash-deprecation-timeline).
{% endhint %}

## What changed at a glance <a href="#what-changed-at-a-glance" id="what-changed-at-a-glance"></a>

* **One package.** Install `runpod` instead of `runpod-flash`. The app SDK, the endpoint client, the Serverless worker SDK, and the API wrapper all ship together.
* **One CLI.** Flash commands now run as `rp flash COMMAND`. Account commands such as `rp login` live at the root of the same CLI. The CLI is also available as `runpod`, so `runpod flash deploy` works too.
* **One login.** `rp login` saves credentials to `~/.runpod/config.toml`, which the whole SDK reads. `RUNPOD_API_KEY` is the only environment variable for authentication.
* **An app-based API.** Instead of decorating functions with `@Endpoint`, you create a `runpod.App` and attach resources to it with `@app.queue`, `@app.api`, or the new `@app.task`.
* **A separate runtime.** The code that runs on workers now ships in its own package, `runpod-sdk-runtime`, so it can be released independently of the SDK. See [Runtime](runpod-sdk-runtime.md).
* **A new major version.** The unified SDK is `runpod` 2.0. Version 2.0 includes breaking changes, such as the removal of the old `runpod config`, `runpod project`, and `runpod exec` CLI commands.

## What stays the same <a href="#what-stays-the-same" id="what-stays-the-same"></a>

* `runpod.Endpoint("ENDPOINT_ID")` and its `run`, `run_sync`, `status`, and `output` methods work exactly as before.
* `runpod.serverless.start` and the rest of the Serverless worker SDK are unchanged.
* API wrapper functions such as `runpod.create_pod` and `runpod.get_pods` still work.
* Your credentials file and `RUNPOD_API_KEY` carry over, so you don’t need to create a new API key.

## Do you need to migrate? <a href="#do-you-need-to-migrate" id="do-you-need-to-migrate"></a>

Flash keeps working after its [deprecation date](https://docs.runpod.io/flash/overview), but it stops getting fixes and updates. Plan to move to the Runpod SDK by then. Migrate if you want features that are only in the Runpod SDK:

* `@app.task` for running one ephemeral Pod per call, such as training or fine-tuning jobs.
* `runpod.Secret` for reading environment values from Runpod secrets.
* `runpod.Model` for platform-cached model weights.
* `.spawn()` and `.stream()` for background jobs and streamed results.
* `rp logs` for following a Pod’s logs from your terminal.

Stay on Flash for now if your project relies on a pattern that doesn’t work the same way in the Runpod SDK yet. See [Known differences](migrate-from-flash-to-the-runpod-sdk.md#known-differences) before you start.

## Requirements <a href="#requirements" id="requirements"></a>

* An existing Flash project.
* <a href="https://www.python.org/downloads/" target="_blank">Python 3.11 to 3.14</a>.
* The `runpod` package, version 2.0 or later.
* A [Runpod account](https://docs.runpod.io/accounts-billing/manage-accounts) with a verified email address.

## Step 1: Install the SDK and log in <a href="#step-1-install-the-sdk-and-log-in" id="step-1-install-the-sdk-and-log-in"></a>

In your project’s virtual environment, remove `runpod-flash` and install `runpod`:

```
pip uninstall runpod-flash
pip install --upgrade runpod

# If using uv:
uv remove runpod-flash
uv add 'runpod>=2'
```

Then log in:

```
rp login
```

If you already logged in with `flash login`, your saved credentials still work and this step updates the same `~/.runpod/config.toml` file.

| Flash                          | Runpod SDK           |
| ------------------------------ | -------------------- |
| `pip install runpod-flash`     | `pip install runpod` |
| `uv tool install runpod-flash` | `uv add runpod`      |
| `flash login`                  | `rp login`           |
| Python 3.10 to 3.13            | Python 3.11 to 3.14  |

## Step 2: Update your CLI commands <a href="#step-2-update-your-cli-commands" id="step-2-update-your-cli-commands"></a>

Replace `flash` commands in your scripts, Makefiles, and CI with their `rp flash` equivalents:

| Flash                                 | Runpod SDK                                                |
| ------------------------------------- | --------------------------------------------------------- |
| `flash login`                         | `rp login`                                                |
| `flash init PROJECT_NAME`             | `rp flash init PROJECT_NAME`                              |
| `flash dev`                           | `rp flash dev main.py`                                    |
| `flash build`                         | `rp flash deploy --build-only`                            |
| `flash deploy`                        | `rp flash deploy`                                         |
| `flash deploy --env ENVIRONMENT_NAME` | `rp flash deploy --env ENVIRONMENT_NAME`                  |
| `flash app list`                      | `rp flash app list`                                       |
| `flash env list`                      | `rp flash env list --app APP_NAME`                        |
| `flash env create ENVIRONMENT_NAME`   | `rp flash env add ENVIRONMENT_NAME`                       |
| `flash undeploy ENDPOINT_NAME`        | `rp flash undeploy --app APP_NAME --env ENVIRONMENT_NAME` |
| `flash update`                        | `rp update`                                               |
| No equivalent                         | `rp logs POD_ID --follow`                                 |
| No equivalent                         | `rp secret add` and `rp registry add`                     |

See the [CLI reference](rp-cli-reference.md) for all commands and flags.

## Step 3: Update your code <a href="#step-3-update-your-code" id="step-3-update-your-code"></a>

The Runpod SDK groups your resources into an app. Work through the sections below in order.

### Imports and the app <a href="#imports-and-the-app" id="imports-and-the-app"></a>

Replace the `runpod_flash` import with `runpod` and create an app. The app name groups your resources when you deploy.

| Flash                                        | Runpod SDK                     |
| -------------------------------------------- | ------------------------------ |
| `from runpod_flash import Endpoint, GpuType` | `import runpod`                |
| The project folder is the app                | `app = runpod.App("APP_NAME")` |

### Queue-based endpoints <a href="#queue-based-endpoints" id="queue-based-endpoints"></a>

Replace the `@Endpoint` decorator with `@app.queue`:

```
import asyncio
from runpod_flash import Endpoint, GpuType

@Endpoint(
    name="hello-gpu",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,
    dependencies=["torch"],
)
async def hello():
    import torch
    return {"gpu": torch.cuda.get_device_name(0)}

print(asyncio.run(hello()))
```

```
import runpod

app = runpod.App("hello-gpu")

@app.queue(gpu="4090", dependencies=["torch"])
def hello():
    import torch
    return {"gpu": torch.cuda.get_device_name(0)}

@runpod.local_entrypoint
def main():
    print(hello.remote())
```

Run the new version with `rp flash dev main.py`. Resource names come from the function or class name, so the example above creates a resource called `hello`. To use a different name, pass `name=`, for example `@app.queue(name="hello-gpu", gpu="4090")`.

### Load-balanced endpoints <a href="#load-balanced-endpoints" id="load-balanced-endpoints"></a>

This is the biggest change. In Flash, you created an `Endpoint` instance and attached route functions to it. In the Runpod SDK, you write a class and mark it with `@app.api`. Methods marked with `@runpod.get` or `@runpod.post` become routes, and a method marked with `@runpod.init` runs once when each worker starts.

```
from runpod_flash import Endpoint

api = Endpoint(name="my-api", cpu="cpu3c-1-2", workers=(1, 3))

@api.get("/health")
async def health():
    return {"status": "ok"}

@api.post("/compute")
async def compute(data: dict) -> dict:
    return {"result": data}
```

```
import runpod

app = runpod.App("my-api")

@app.api(cpu="cpu3c-1-2", workers=(1, 3))
class MyApi:
    @runpod.init
    def setup(self):
        # Runs once per worker before it takes traffic
        self.ready = True

    @runpod.get("/health")
    async def health(self):
        return {"status": "ok"}

    @runpod.post("/compute")
    async def compute(self, body: dict):
        return {"result": body}
```

Workers keep state on the class instance between requests. In a dev session, call routes through the class, for example `MyApi.post("/compute", {"x": 1})`.

### Calling functions <a href="#calling-functions" id="calling-functions"></a>

| Flash                                                    | Runpod SDK                                                                 |
| -------------------------------------------------------- | -------------------------------------------------------------------------- |
| `await my_function(x)`                                   | `my_function.remote(x)`                                                    |
| Async call inside async code                             | `await my_function.remote.aio(x)`                                          |
| `asyncio.gather(...)` to start work in the background    | `job = my_function.spawn(x)` returns a `Job` immediately                   |
| No equivalent                                            | `my_function.stream(x)` yields results as they’re produced                 |
| No equivalent                                            | `my_function.local(x)` runs the function in your local process             |
| `if __name__ == "__main__": asyncio.run(main())`         | Mark `main` with `@runpod.local_entrypoint` and run `rp flash dev main.py` |
| Calling another endpoint through the deployment manifest | Call it directly with `.remote()` from inside a remote function            |

### Hardware <a href="#hardware" id="hardware"></a>

The `GpuType` and `GpuGroup` names are the same, and you can also use shorter strings:

| Flash                                            | Runpod SDK                                                   |
| ------------------------------------------------ | ------------------------------------------------------------ |
| `gpu=GpuType.NVIDIA_GEFORCE_RTX_4090`            | `gpu="4090"` or `gpu=runpod.GpuType.NVIDIA_GEFORCE_RTX_4090` |
| `gpu=GpuGroup.ANY`                               | `gpu=runpod.GpuGroup.ANY`                                    |
| `gpu=[GpuType.A, GpuType.B]`                     | `gpu=["H100", "A100"]` (any of the listed GPUs)              |
| `cpu="cpu5c-4-8"` or `CpuInstanceType.CPU5C_4_8` | `cpu="cpu5c-4-8"`                                            |
| `gpu_count=2`                                    | `gpu_count=2`                                                |

### Storage <a href="#storage" id="storage"></a>

| Flash                                                    | Runpod SDK                                                                |
| -------------------------------------------------------- | ------------------------------------------------------------------------- |
| `NetworkVolume(name="models", size=100, datacenter=...)` | `runpod.NetworkVolume("models", size=100, datacenter=...)`                |
| `volume=vol`                                             | `mounts={"/runpod-volume": vol}`                                          |
| `volume=[vol_us, vol_eu]` across datacenters             | Not supported. Use one volume per resource.                               |
| No equivalent                                            | `runpod.GlobalVolume("name")` for storage that isn’t tied to a datacenter |
| Files at `/runpod-volume/`                               | Read `vol.path` inside the remote function                                |

Queue-based and load-balanced resources support one volume, mounted at `/runpod-volume`. Tasks support one network volume and one global volume at different paths. Global volumes require GPU compute.

### Other settings <a href="#other-settings" id="other-settings"></a>

| Flash                                                                                                                                                           | Runpod SDK                                                              |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `template=PodTemplate(containerDiskInGb=100)`                                                                                                                   | `container_disk_gb=100`                                                 |
| `PodTemplate(min_cuda_version="12.8")`                                                                                                                          | `min_cuda_version="12.8"` on the decorator                              |
| `python_version="3.12"` on a resource                                                                                                                           | `rp flash deploy --python-version 3.12` (defaults to your local Python) |
| `idle_timeout`, `execution_timeout_ms`, `flashboot`, `scaler_type`, `scaler_value`, `accelerate_downloads`, `datacenter`, `dependencies`, `system_dependencies` | Same names on the decorator                                             |
| No equivalent                                                                                                                                                   | `max_concurrency=4` to process several requests per worker              |

See [Resource parameters](resource-parameters.md) for the full list.

### Environment variables and secrets <a href="#environment-variables-and-secrets" id="environment-variables-and-secrets"></a>

You can still pass plain values in `env`. To keep tokens out of your code, store them as Runpod secrets and reference them with `runpod.Secret`:

| Flash                        | Runpod SDK                                    |
| ---------------------------- | --------------------------------------------- |
| `env={"HF_TOKEN": "hf_..."}` | `env={"HF_TOKEN": runpod.Secret("hf-token")}` |

### Existing endpoints and custom images <a href="#existing-endpoints-and-custom-images" id="existing-endpoints-and-custom-images"></a>

| Flash                                                                                | Runpod SDK                                                    |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------- |
| `Endpoint(id="ENDPOINT_ID")` with `await ep.run(...)` and `EndpointJob`              | `runpod.Endpoint("ENDPOINT_ID").run(...)` or `.run_sync(...)` |
| `Endpoint(name=..., image="IMAGE")` (the image must be a complete Serverless worker) | `image="IMAGE"` on any decorator (any image with Python 3)    |

## Step 4: Check behavior that changed <a href="#step-4-check-behavior-that-changed" id="step-4-check-behavior-that-changed"></a>

These differences don’t raise errors, so check them before you deploy:

* **Default worker range.** Resources now default to `workers=(0, 3)` instead of `(0, 1)`, so a busy endpoint can scale to three workers. Set `workers` explicitly if you need a different limit.
* **No local server in dev sessions.** `flash dev` ran a local server on `localhost:8888` with an API explorer at `/docs`. `rp flash dev main.py` runs your `@runpod.local_entrypoint` function instead and streams worker logs to your terminal. Update any local testing that sent curl requests to `localhost:8888`.
* **Custom images work differently.** You no longer need an image that implements a Serverless handler. The SDK runs your function on any image that has Python 3.
* **One volume per endpoint.** Lists of volumes across datacenters aren’t supported.
* **Volumes keep billing.** Undeploying an app doesn’t delete the network volumes it created. Delete them separately when you no longer need them.
* **New ignore file.** `.flashignore` is replaced by `.runpodignore`, and deployments also follow your project’s `.gitignore` files. `.env` files, keys, and credential files are always left out. See [Ignore rules](deploy-an-app.md#ignore-rules).
* **Python version must match in dev sessions.** Dev sessions and tasks send your function from your local Python, so your local interpreter must be 3.11 to 3.14. See [Dev sessions](dev-sessions.md#python-version).

## Step 5: Test, then deploy <a href="#step-5-test-then-deploy" id="step-5-test-then-deploy"></a>

1.  Run your migrated app once in a dev session and check the output:

    ```
    rp flash dev main.py --once
    ```
2.  Fix any errors, then deploy:

    ```
    rp flash deploy
    ```
3. Confirm your endpoints on the <a href="https://console.runpod.io/serverless" target="_blank">Serverless page</a> in the console.
4.  When the new deployment works, remove the endpoints you deployed with Flash:

    ```
    flash undeploy --all
    ```

## Known differences <a href="#known-differences" id="known-differences"></a>

A few Flash patterns don’t work the same way in the Runpod SDK yet. If your project uses one of them, test it carefully or stay on Flash until it’s supported:

* Projects split across multiple local files.
* Classes used as remote resources, other than `@app.api` classes.
* Path and query parameters on HTTP routes.
* Resources that reference an existing template or endpoint with `template=` or `id=`.

## Flash deprecation timeline <a href="#flash-deprecation-timeline" id="flash-deprecation-timeline"></a>

The standalone `runpod-flash` package is deprecated. Until its deprecation date, listed on the [Flash overview](https://docs.runpod.io/flash/overview), it keeps working but gets no new features. After that date, it gets no fixes or updates. The package stays on PyPI, and Flash code and endpoints you’ve already deployed keep working. The <a href="https://github.com/runpod/flash" target="_blank">runpod/flash</a> repository will also be archived, which makes it read-only. The archive date is announced in the repository. The Flash pages in these docs stay online for reference, with a notice pointing to the Runpod SDK docs.

### Deprecation notice <a href="#deprecation-notice" id="deprecation-notice"></a>

`runpod-flash` 1.21.0 and later print a deprecation notice once per process:

* The `flash` CLI prints it to stderr on every command, including `flash --help`. Output on stdout, such as from `flash --version`, is unchanged.
* The Python package raises a `FutureWarning` the first time your code uses the Flash API, such as `from runpod_flash import Endpoint`.
* Deployed Flash workers don’t show the notice, so it doesn’t appear in your endpoint logs.

To hide the notice, for example in CI, set `RUNPOD_FLASH_SILENCE_DEPRECATION=1`:

```
export RUNPOD_FLASH_SILENCE_DEPRECATION=1
```

You can also filter the warning with Python’s standard warning filters, such as `PYTHONWARNINGS=ignore::FutureWarning`.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Read the SDK overview](runpod-python-sdk.md) to learn about apps, resource types, and storage.
* [Configure resources](resource-parameters.md) with the full parameter reference.
* [Build an app](build-an-app.md) step by step.
* [Review the CLI reference](rp-cli-reference.md).
* [Learn about the runtime](runpod-sdk-runtime.md) that runs your code on workers.
* <a href="https://github.com/runpod/runpod-python/tree/main/examples/apps" target="_blank">Browse the examples</a> in the runpod-python repository.

Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/sdk/migrate-from-flash.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/sdk/migrate-from-flash" target="_blank">Raise issue</a>
