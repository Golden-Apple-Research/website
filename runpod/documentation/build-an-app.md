---
description: >-
  Build a Runpod SDK app step by step: run a function on a GPU, add a
  load-balanced HTTP service, share data between tasks, and deploy it.
---

# Build an app

This tutorial builds a small Runpod SDK app one resource at a time. You’ll create a project, run a function on a GPU, add an HTTP service, stream results, share files between two tasks through a network volume, and deploy the app.

## What you’ll learn <a href="#what-youll-learn" id="what-youll-learn"></a>

* How to scaffold a project with `rp flash init`.
* How to run queue functions on CPUs and GPUs with `@app.queue`.
* How to serve a stateful HTTP class with `@app.api`.
* How to stream results from a generator function.
* How to share data between tasks with a network volume.
* How to deploy the app with `rp flash deploy`.

## Requirements <a href="#requirements" id="requirements"></a>

* A <a href="https://www.runpod.io/console/signup" target="_blank">Runpod account</a> with credits.
* Python 3.11 to 3.14 on your machine.
* The `runpod` package, version 2.0 or later. Install or upgrade it with `pip install --upgrade runpod`.
* Credentials saved with `rp login`. See [Authenticate](runpod-python-sdk.md#authenticate).

## Step 1: Create a project <a href="#step-1-create-a-project" id="step-1-create-a-project"></a>

Scaffold a new project:

```
rp flash init my-app
cd my-app
```

This creates three files:

* `main.py`: An app with one queue function and a local entrypoint.
* `requirements.txt`: Packages your workers need. They’re also installed locally for dev sessions.
* `.runpodignore`: Files to leave out of deployments. See [Ignore rules](deploy-an-app.md#ignore-rules).

Open `main.py`. It contains a complete app:

{% code title="main.py" %}
```
import runpod
from runpod import App

app = App("my-app")


@app.queue(cpu="cpu3c-1-2")
def hello(name: str):
    # this print streams back to your terminal during rp flash dev
    print(f"running in the cloud, greeting {name}")
    return f"hello {name}!"


@runpod.local_entrypoint
def main():
    # runs on your machine; hello() runs on a cloud worker
    print(hello.remote("world"))
```
{% endcode %}

`@app.queue` turns `hello` into a queue-based Serverless endpoint running on a small CPU worker. `main` is marked with `@runpod.local_entrypoint`, so it runs on your machine and calls `hello` remotely.

## Step 2: Run it in a dev session <a href="#step-2-run-it-in-a-dev-session" id="step-2-run-it-in-a-dev-session"></a>

Start a dev session:

```
rp flash dev main.py
```

The SDK creates a temporary endpoint for `hello`, runs `main`, and streams the worker’s `print` output to your terminal. Leave the session running. Change the greeting in `hello`, save the file, and press Enter to re-run. Workers pick up the new code automatically. Press Ctrl-C when you’re done. The session deletes its temporary endpoints. To learn more, see [Dev sessions](dev-sessions.md).

## Step 3: Run a function on a GPU <a href="#step-3-run-a-function-on-a-gpu" id="step-3-run-a-function-on-a-gpu"></a>

Add a GPU function to `main.py`:

{% code title="main.py" %}
```
@app.queue(gpu="4090", dependencies=["numpy"])
def matmul_benchmark(size: int = 4096):
    import time

    import torch

    device = torch.cuda.get_device_name(0)
    a = torch.randn(size, size, device="cuda")
    b = torch.randn(size, size, device="cuda")

    torch.cuda.synchronize()
    start = time.time()
    for _ in range(10):
        _ = a @ b
    torch.cuda.synchronize()
    elapsed = time.time() - start

    tflops = 10 * 2 * size**3 / elapsed / 1e12
    return {"device": device, "tflops": round(tflops, 1)}
```
{% endcode %}

Then call it from `main`:

{% code title="main.py" %}
```
@runpod.local_entrypoint
def main():
    print(hello.remote("world"))
    print(matmul_benchmark.remote())
```
{% endcode %}

A few things to notice:

* `gpu="4090"` requests an RTX 4090. See [GPU types](gpu-types.md) for other options.
* Packages are imported inside the function, so your machine doesn’t need them. `torch` is already installed on the built-in GPU images, so it doesn’t need to be listed in `dependencies`.

## Step 4: Add an HTTP service <a href="#step-4-add-an-http-service" id="step-4-add-an-http-service"></a>

Use `@app.api` to serve a class over HTTP. Mark routes with `@runpod.get` and `@runpod.post`, and setup code with `@runpod.init`:

{% code title="main.py" %}
```
@app.api(cpu="cpu3c-1-2")
class Counter:
    @runpod.init
    def setup(self):
        # runs once when a worker starts, before any request
        self.count = 0

    @runpod.post("/bump")
    async def bump(self, body: dict):
        self.count += body.get("by", 1)
        return {"count": self.count}

    @runpod.get("/value")
    async def value(self):
        return {"count": self.count}
```
{% endcode %}

Call the routes through the class:

{% code title="main.py" %}
```
@runpod.local_entrypoint
def main():
    print(Counter.post("/bump", {"by": 3}))  # {'count': 3}
    print(Counter.get("/value"))             # {'count': 3}
```
{% endcode %}

`Counter` runs on a load-balanced endpoint. Each worker keeps its own state in memory between requests.

## Step 5: Stream results <a href="#step-5-stream-results" id="step-5-stream-results"></a>

A generator function streams its output. Call `.stream()` to receive each chunk as the worker yields it:

{% code title="main.py" %}
```
@app.queue(cpu="cpu3c-1-2")
def tokens(prompt: str):
    import time

    for word in f"you said: {prompt}".split():
        time.sleep(0.2)
        yield word


@runpod.local_entrypoint
def main():
    for chunk in tokens.stream("hello streaming world"):
        print(chunk, end=" ", flush=True)
    print()
```
{% endcode %}

Calling `.remote()` on a generator returns every chunk at once. You can also call `.spawn()` and stream the job later with `job.stream()`.

## Step 6: Share data between tasks <a href="#step-6-share-data-between-tasks" id="step-6-share-data-between-tasks"></a>

Tasks run on a dedicated Pod that terminates when the function returns. To pass files between tasks, mount the same network volume on both:

{% code title="main.py" %}
```
checkpoints = runpod.NetworkVolume("checkpoints", size=10)


@app.task(gpu="4090", mounts={"/checkpoints": checkpoints})
def train(steps: int = 200):
    import torch
    import torch.nn as nn

    x = torch.randn(2048, 1, device="cuda")
    y = 3 * x + 1 + torch.randn_like(x) * 0.05

    model = nn.Linear(1, 1).to("cuda")
    opt = torch.optim.SGD(model.parameters(), lr=0.05)
    for _ in range(steps):
        loss = ((model(x) - y) ** 2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()

    run_dir = checkpoints.path / "linear"
    run_dir.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), run_dir / "model.pt")
    return {"checkpoint": "linear", "final_loss": round(loss.item(), 5)}


@app.task(gpu="4090", mounts={"/checkpoints": checkpoints})
def evaluate(checkpoint: str):
    import torch
    import torch.nn as nn

    model = nn.Linear(1, 1)
    model.load_state_dict(torch.load(checkpoints.path / checkpoint / "model.pt"))
    return {"weight": round(model.weight.item(), 2), "bias": round(model.bias.item(), 2)}


@runpod.local_entrypoint
def main():
    out = train.remote()
    print("train finished:", out)
    print("evaluation:", evaluate.remote(out["checkpoint"]))
```
{% endcode %}

The volume is created the first time you use it, and both tasks are placed in its data center. `checkpoints.path` returns the mount path on each Pod. See [Storage](storage.md).

{% hint style="warning" %}
The network volume keeps incurring storage charges after the session ends. Delete it from the <a href="https://console.runpod.io/user/storage" target="_blank">Storage page</a> in the console when you no longer need it.
{% endhint %}

## Step 7: Deploy the app <a href="#step-7-deploy-the-app" id="step-7-deploy-the-app"></a>

When the app works in a dev session, deploy it:

```
rp flash deploy
```

This builds your code and dependencies into an artifact and creates long-running endpoints in the app’s `default` environment. To deploy to another environment, add `--env`, for example `rp flash deploy --env production`. See [Deploy an app](deploy-an-app.md). To remove the deployed endpoints:

```
rp flash undeploy --app my-app
```

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Learn how dev sessions work](dev-sessions.md).
* [Organize deployments with apps and environments](apps-and-environments.md).
* <a href="https://github.com/runpod/runpod-python/tree/main/examples/apps" target="_blank">Browse the examples</a> in the runpod-python repository.

Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/sdk/apps/build-app.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/sdk/apps/build-app" target="_blank">Raise issue</a>
