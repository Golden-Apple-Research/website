---
description: >-
  Build and deploy a Flash application to Runpod Serverless, select an
  environment, preview the build, and control packaged dependencies.
---

# deploy

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Build and deploy your Flash application to Runpod Serverless endpoints in one step. This is the primary command for getting your application running in the cloud.

```
flash deploy [OPTIONS]
```

## Examples <a href="#examples" id="examples"></a>

Build and deploy a Flash app from the current directory (auto-selects environment if only one exists):

```
flash deploy
```

Deploy to a specific environment:

```
flash deploy --env production
```

Deploy with additional excluded packages:

```
flash deploy --exclude scipy,pandas
```

Build and test locally before deploying:

```
flash deploy --preview
```

## Flags <a href="#flags" id="flags"></a>

Target environment name (e.g., `dev`, `staging`, `production`). Auto-selected if only one exists. Creates the environment if it doesn’t exist.Flash app name. Auto-detected from the current directory if not specified.Skip transitive dependencies during pip install. Useful when the base image already includes dependencies.Comma-separated packages to exclude (e.g., `torch,torchvision`). Use this to stay under the 1.5GB deployment limit.Custom archive name for the build artifact.Build and launch a local Docker-based preview environment instead of deploying to Runpod.Target Python version for worker images (3.10, 3.11, 3.12, or 3.13). Defaults to the `python_version` declared on your resource configs, or 3.12 if none declares one. The build fails if the flag conflicts with a declared `python_version`.

## What happens during deployment <a href="#what-happens-during-deployment" id="what-happens-during-deployment"></a>

1. **Build phase**: Creates the deployment artifact (same as `flash build`).
2. **Environment resolution**: Detects or creates the target environment.
3. **Upload**: Sends the artifact to Runpod storage.
4. **Provisioning**: Creates or updates Serverless endpoints.
5. **Configuration**: Sets up environment variables and service discovery.

## Rolling releases for code changes <a href="#rolling-releases-for-code-changes" id="rolling-releases-for-code-changes"></a>

When you run `flash deploy` on an already-deployed application, Flash compares your current build against the previous deployment to determine what needs updating. Flash triggers a rolling release when your source code changes, even if your resource configuration stays the same. During the build phase, Flash computes a fingerprint of your source files. If this fingerprint differs from the previous deployment, Flash treats it as a configuration change and initiates a rolling update to your endpoints. This means you can iterate on your code without modifying resource configurations like GPU types or worker counts. Run `flash deploy` after making code changes, and Flash rolls out the updated code to your endpoints.

## Architecture <a href="#architecture" id="architecture"></a>

After deployment, your Flash app runs as independent Serverless endpoints on Runpod: Each resource configuration in your code creates an independent endpoint. You can call any endpoint directly based on your needs.

## App and environment management <a href="#app-and-environment-management" id="app-and-environment-management"></a>

### Automatic creation <a href="#automatic-creation" id="automatic-creation"></a>

Flash automatically creates apps and environments as needed during deployment:

* If the app doesn’t exist, Flash creates it along with the target environment.
* If only the environment doesn’t exist, Flash creates it within the existing app.

```
# Creates the app and 'staging' environment if they don't exist
flash deploy --env staging
```

### Auto-selection <a href="#auto-selection" id="auto-selection"></a>

When you have only one environment, it’s selected automatically:

```
# Auto-selects the only available environment
flash deploy
```

When multiple environments exist, you must specify one:

```
# Required when multiple environments exist
flash deploy --env staging
```

### Default environment <a href="#default-environment" id="default-environment"></a>

If no app or environment exists and none is specified, Flash creates the app with a `production` environment by default.

## Post-deployment <a href="#post-deployment" id="post-deployment"></a>

After successful deployment, Flash displays all deployed endpoints:

```
✓ Deployment Complete

Load-balanced endpoints:
  https://abc123xyz.api.runpod.ai  (lb_worker)
    POST   /process
    GET    /health

  Try it:
    curl -X POST https://abc123xyz.api.runpod.ai/process \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer $RUNPOD_API_KEY" \
        -d '{"input_data": {"message": "Hello from Flash"}}'

Queue-based endpoints:
  https://api.runpod.ai/v2/def456xyz  (gpu_worker)
  https://api.runpod.ai/v2/ghi789xyz  (cpu_worker)

  Try it:
    curl -X POST https://api.runpod.ai/v2/def456xyz/runsync \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer $RUNPOD_API_KEY" \
        -d '{"input": {"input_data": {"message": "Hello from the GPU"}}}'
```

Each endpoint is independent with its own URL and can be called directly.

### Authentication <a href="#authentication" id="authentication"></a>

All deployed endpoints require authentication with your Runpod API key:

```
export RUNPOD_API_KEY="your_key_here"

curl -X POST https://YOUR_ENDPOINT_URL/path \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"param": "value"}'
```

## Preview mode <a href="#preview-mode" id="preview-mode"></a>

Test locally before deploying:

```
flash deploy --preview
```

This builds your project and runs it in Docker containers locally:

* Each endpoint runs in its own container.
* All containers communicate via Docker network.
* Endpoints exposed on local ports for testing.
* Press `Ctrl+C` to stop.

## Managing deployment size <a href="#managing-deployment-size" id="managing-deployment-size"></a>

Runpod Serverless has a **1.5GB limit**. Flash automatically leaves `torch`, `torchvision`, `torchaudio`, and `triton` out of the upload because the GPU worker images provide them. CPU workers don’t include them, so CPU code can’t import these packages. If the deployment is still too large, use `--exclude` to skip additional packages:

```
flash deploy --exclude scipy,pandas
```

See [`flash build` - Managing deployment size](build.md#managing-deployment-size) for more details.

## flash dev vs flash deploy <a href="#flash-dev-vs-flash-deploy" id="flash-dev-vs-flash-deploy"></a>

See [`flash dev`](dev.md#flash-dev-vs-flash-deploy) for a detailed comparison of local development vs production deployment.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Multiple environments error <a href="#multiple-environments-error" id="multiple-environments-error"></a>

```
Error: Multiple environments found: dev, staging, production
```

Specify the target environment:

```
flash deploy --env staging
```

### Deployment size limit <a href="#deployment-size-limit" id="deployment-size-limit"></a>

Base image packages are auto-excluded. If the deployment is still too large, use `--exclude` to skip additional packages:

```
flash deploy --exclude scipy,pandas
```

### Authentication fails <a href="#authentication-fails" id="authentication-fails"></a>

Ensure your API key is set:

```
echo $RUNPOD_API_KEY
export RUNPOD_API_KEY="your_key_here"
```

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash build`](build.md) - Build without deploying
* [`flash dev`](dev.md) - Local development server
* [`flash env`](env.md) - Manage environments
* [`flash app`](app.md) - Manage applications
* [`flash undeploy`](undeploy.md) - Remove endpoints

Last modified on November 2, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/deploy.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/deploy" target="_blank">Raise issue</a>
