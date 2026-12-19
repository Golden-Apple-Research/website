---
description: >-
  Use flash dev to test your Flash application locally before deploying. Review
  setup, configuration, deployment, and usage guidance for Runpod Flash.
---

# Test Flash apps locally

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

The `flash dev` command starts a local development server that lets you test your Flash application before deploying to production. The development server runs locally and updates automatically as you edit files. When you call a `@Endpoint` function, Flash sends the latest function code to Serverless workers on Runpod, so your changes are reflected immediately.

## Start the development server <a href="#start-the-development-server" id="start-the-development-server"></a>

From inside your [project directory](initialize-a-flash-app-project.md), run:

```
flash dev

# If using uv:
uv run flash dev
```

The server starts at `http://localhost:8888` by default. Your endpoints are available immediately for testing, and `@Endpoint` functions provision Serverless endpoints on first call.

### Using a custom host and port <a href="#using-a-custom-host-and-port" id="using-a-custom-host-and-port"></a>

```
# Change port
flash dev --port 3000

# Make accessible on network
flash dev --host 0.0.0.0

# If using uv:
uv run flash dev --port 3000
uv run flash dev --host 0.0.0.0
```

## Test your endpoints <a href="#test-your-endpoints" id="test-your-endpoints"></a>

### Using curl <a href="#using-curl" id="using-curl"></a>

```
# Call a queue-based endpoint (gpu_worker.py)
curl -X POST http://localhost:8888/gpu_worker/runsync \
  -H "Content-Type: application/json" \
  -d '{"input": {"input_data": {"message": "Hello from the GPU"}}}'

# Call a load-balanced endpoint (lb_worker.py)
curl -X POST http://localhost:8888/lb_worker/process \
  -H "Content-Type: application/json" \
  -d '{"input_data": {"message": "Hello from Flash"}}'
```

{% hint style="info" %}
Queue-based endpoints require the `{"input": {...}}` wrapper to match the deployed endpoint behavior. The inner payload structure maps to your function’s parameter names—the skeleton template uses `input_data: dict`, so the payload is `{"input_data": {...}}`. Load-balanced endpoints accept the payload directly without the `input` wrapper.
{% endhint %}

### Using the API explorer <a href="#using-the-api-explorer" id="using-the-api-explorer"></a>

Open <a href="http://localhost:8888/docs" target="_blank">http://localhost:8888/docs</a> in your browser to access the interactive Swagger UI. You can test all endpoints directly from the browser. Flash extracts the first line of each function’s docstring and displays it as the endpoint description in the API explorer. Add docstrings to your `@Endpoint` functions to make your API self-documenting:

```
@Endpoint(name="gpu-worker", gpu=GpuGroup.ANY)
def process_data(input_data: dict) -> dict:
    """Process input data and return computed results."""
    # Function implementation
    return {"result": "processed"}
```

The docstring “Process input data and return computed results” appears in the Swagger UI, making it easier to understand what each endpoint does.

### Using Python <a href="#using-python" id="using-python"></a>

```
import requests

# Call queue-based endpoint
response = requests.post(
    "http://localhost:8888/gpu_worker/runsync",
    json={"input": {"input_data": {"message": "Hello from the GPU"}}}
)
print(response.json())

# Call load-balanced endpoint
response = requests.post(
    "http://localhost:8888/lb_worker/process",
    json={"input_data": {"message": "Hello from Flash"}}
)
print(response.json())
```

## Reduce cold-start delays <a href="#reduce-cold-start-delays" id="reduce-cold-start-delays"></a>

The first call to a `@Endpoint` function provisions a Serverless endpoint, which takes 30-60 seconds. Use `--auto-provision` to provision all endpoints at startup:

```
flash dev --auto-provision

# If using uv:
uv run flash dev --auto-provision
```

This scans your project for `@Endpoint` functions and deploys them before the server starts accepting requests. Endpoints are cached in `.flash/resources.pkl` and reused across server restarts.

## How it works <a href="#how-it-works" id="how-it-works"></a>

With `flash dev`, Flash starts a local development server alongside remote Serverless endpoints: **What runs where:**

| Component                 | Location                      |
| ------------------------- | ----------------------------- |
| Development server        | Your machine (localhost:8888) |
| `@Endpoint` function code | Runpod Serverless             |
| Endpoint storage          | Runpod Serverless             |

Your code updates automatically as you edit files. Endpoints created by `flash dev` are prefixed with `live-` to distinguish them from production endpoints.

## Clean up after testing <a href="#clean-up-after-testing" id="clean-up-after-testing"></a>

Endpoints created by `flash dev` persist until you delete them. To clean up:

```
# List all endpoints
flash undeploy list

# Remove a specific endpoint
flash undeploy ENDPOINT_NAME

# Remove all endpoints
flash undeploy --all

# If using uv:
uv run flash undeploy list
uv run flash undeploy ENDPOINT_NAME
uv run flash undeploy --all
```

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

**Port already in use** Flash automatically selects the next available port if your specified port is in use. You’ll see a message like `Port 8888 is in use, using 8889 instead.` If you need a specific port, stop the process using it or specify a different starting port with `--port`. **Slow first request** Use `--auto-provision` to eliminate cold-start delays:

```
flash dev --auto-provision

# If using uv:
uv run flash dev --auto-provision
```

**Authentication errors** Run `flash login` to authenticate:

```
flash login

# If using uv:
uv run flash login
```

Alternatively, set `RUNPOD_API_KEY` as an environment variable or in your `.env` file:

```
export RUNPOD_API_KEY="your_api_key_here"
```

{% hint style="info" %}
Values in your `.env` file are only available locally for CLI commands. They are not passed to deployed endpoints.
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Deploy to production](deploy-flash-apps-to-runpod.md) when your app is ready.
* [Clean up endpoints](cli/undeploy.md) after testing.
* [View the flash dev reference](cli/dev.md) for all options.

Last modified on November 2, 2026<a href="https://github.com/runpod/docs/edit/main/flash/apps/local-testing.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/apps/local-testing" target="_blank">Raise issue</a>
