---
description: >-
  Understand the Flash app development lifecycle. Review setup, configuration,
  deployment, and usage guidance for Runpod Flash.
---

# Overview

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

A Flash app is a collection of endpoints deployed to Runpod.

## Build your first app <a href="#r_2aimndq6lkn4t9" id="r_2aimndq6lkn4t9"></a>

Create a Flash app, test it locally, and deploy it to production.

## Initialize a project <a href="#r_4aimndq6lkn4t9" id="r_4aimndq6lkn4t9"></a>

Create boilerplate code for a new Flash project with `flash init`.

## App development workflow <a href="#app-development-workflow" id="app-development-workflow"></a>

Building a Flash application follows a clear progression from initialization to production deployment: 1

Initialize

Use `flash init` to create a new project with example workers:

```
flash init PROJECT_NAME
cd PROJECT_NAME
pip install -r requirements.txt
```

This gives you a working project structure with GPU and CPU worker examples. [Learn more about project initialization](initialize-a-flash-app-project.md).2

Develop

Write your application code by defining `Endpoint` functions that execute on Runpod workers:

```
from runpod_flash import Endpoint, GpuType

@Endpoint(
    name="inference-worker",
    gpu=GpuType.NVIDIA_GEFORCE_RTX_4090,
    workers=3,
    dependencies=["torch"]
)
def run_inference(prompt: str) -> dict:
    import torch
    # Your inference logic here
    return {"result": "..."}
```

[Learn more about customizing your app](customize-your-flash-app.md).3

Test locally

Start a local development server to test your application:

```
flash dev
```

Your app runs locally and updates automatically. When you call an `@Endpoint` function, Flash sends the latest code to Runpod workers. [Learn more about local testing](test-flash-apps-locally.md).4

Deploy

When ready for production, deploy your application to Runpod Serverless:

```
flash deploy
```

When you deploy an app, Runpod:

1. Packages your code, dependencies, and deployment manifest into a tarball (max 1.5 GB).
2. Uploads the tarball to Runpod.
3. Provisions independent Serverless endpoints based on your [endpoint configurations](create-endpoints.md).

Your entire application—including all worker functions—runs on Runpod infrastructure. [Learn more about deployment](deploy-flash-apps-to-runpod.md).5

Manage

Use apps and environments to organize and manage your deployments across different stages (dev, staging, production). [Learn more about apps and environments](apps-and-environments-1.md).

## Apps and environments <a href="#apps-and-environments" id="apps-and-environments"></a>

Flash uses a two-level organizational structure: **apps** (project containers) and **environments** (deployment stages like dev, staging, production). See [Apps and environments](apps-and-environments-1.md) for complete details.

## Next steps <a href="#next-steps" id="next-steps"></a>

## Build your first app <a href="#r_36imndq6lkn4t9" id="r_36imndq6lkn4t9"></a>

Create a Flash app, test it locally, and deploy it to production.

## Initialize a project <a href="#r_56imndq6lkn4t9" id="r_56imndq6lkn4t9"></a>

Create boilerplate code for a new Flash project with `flash init`.

## Test locally <a href="#r_76imndq6lkn4t9" id="r_76imndq6lkn4t9"></a>

Use `flash dev` for local development and testing.

## Deploy to Runpod <a href="#r_96imndq6lkn4t9" id="r_96imndq6lkn4t9"></a>

Deploy your application to production with `flash deploy`.Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/apps/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/apps/overview" target="_blank">Raise issue</a>
