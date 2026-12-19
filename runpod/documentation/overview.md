---
description: >-
  Build autoscaling AI/ML apps using local code with Runpod Flash. Review setup,
  configuration, deployment, and usage guidance for Runpod Flash.
---

# Overview

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which gets no fixes or updates after its deprecation date, **October 29, 2026**. For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

Flash is a Python SDK for developing cloud-native AI apps where you define everything—hardware, remote functions, and dependencies—using local code.

```
import asyncio
from runpod_flash import Endpoint, GpuType

# Mark the function below for remote execution
@Endpoint(name="hello-gpu", gpu=GpuType.NVIDIA_GEFORCE_RTX_4090, dependencies=["torch"]) 
async def hello(): # This function runs on Runpod
    import torch
    gpu_name = torch.cuda.get_device_name(0)
    print(f"Hello from your GPU! ({gpu_name})")
    return {"gpu": gpu_name}

asyncio.run(hello())
print("Done!") # This runs locally
```

Write `@Endpoint` decorated Python functions on your local machine. Run them, and Flash automatically handles GPU/CPU provisioning and worker scaling on [Runpod Serverless](https://docs.runpod.io/serverless/overview).

## Get started <a href="#get-started" id="get-started"></a>

## Quickstart <a href="#r_4qimndq6lkn4t9" id="r_4qimndq6lkn4t9"></a>

Write a Flash script for instant access to Runpod GPUs.

## Create endpoints <a href="#r_8qimndq6lkn4t9" id="r_8qimndq6lkn4t9"></a>

Learn how to create endpoints of various types.

## Examples <a href="#r_cqimndq6lkn4t9" id="r_cqimndq6lkn4t9"></a>

Browse example Flash scripts and apps on GitHub.

## Setup <a href="#setup" id="setup"></a>

{% hint style="info" %}
Flash requires a Runpod account with a verified email address.
{% endhint %}

### Install Flash <a href="#install-flash" id="install-flash"></a>

{% hint style="info" %}
Flash requires <a href="https://www.python.org/downloads/" target="_blank">Python 3.10 to 3.14</a> and runs natively on macOS and Linux. Windows users can run Flash through [WSL2](use-flash-on-windows.md).
{% endhint %}

Install Flash using `pip` or `uv`:

```
# Install with pip
pip install runpod-flash

# Or uv
uv tool install runpod-flash
```

### Authentication <a href="#authentication" id="authentication"></a>

Before you can use Flash, you need to authenticate with your Runpod account:

```
flash login

# If using uv:
uv run flash login
```

This saves your API key securely and allows you to use the Flash CLI and run `@Endpoint` functions.

### Coding agent integration (optional) <a href="#coding-agent-integration-optional" id="coding-agent-integration-optional"></a>

Install the Flash skill package for AI coding agents like Claude Code, Cline, and Cursor:

```
npx skills add runpod/runpod-plugins-official
```

You can review the `SKILL.md` file in the <a href="https://github.com/runpod/runpod-plugins-official/blob/main/plugins/runpod/skills/flash/SKILL.md" target="_blank">runpod/runpod-plugins-official repository</a>.

## Flash apps <a href="#flash-apps" id="flash-apps"></a>

When you’re ready to move beyond scripts and build a production-ready API, you can create a [Flash app](overview-1.md) (a collection of interconnected endpoints with diverse hardware configurations) and deploy it to Runpod. [Follow this tutorial to build your first Flash app](build-a-flash-app.md).

## Flash CLI <a href="#flash-cli" id="flash-cli"></a>

The Flash CLI provides a set of commands for managing your Flash apps and endpoints.

```
flash --help
```

[Learn more about the Flash CLI](cli/cli-overview.md).

## Limitations <a href="#limitations" id="limitations"></a>

* Flash runs natively on macOS and Linux. Windows users can run Flash through [WSL2](use-flash-on-windows.md).
* CPU endpoints are restricted to the `EU-RO-1` datacenter. GPU endpoints can deploy to [multiple datacenters](endpoint-parameters.md#datacenter).
* Flash can rapidly scale workers across multiple endpoints, and you may hit your maximum worker threshold quickly. Contact <a href="https://www.runpod.io/contact" target="_blank">Runpod support</a> to increase your account’s capacity if needed.

## Tutorials <a href="#tutorials" id="tutorials"></a>

## Flash image generation <a href="#r_7uimndq6lkn4t9" id="r_7uimndq6lkn4t9"></a>

Build a GPU-accelerated image generation service.

## Flash text generation <a href="#r_buimndq6lkn4t9" id="r_buimndq6lkn4t9"></a>

Deploy a text generation model on Runpod.

## Flash REST API <a href="#r_fuimndq6lkn4t9" id="r_fuimndq6lkn4t9"></a>

Create HTTP endpoints with load balancing.Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/overview" target="_blank">Raise issue</a>
