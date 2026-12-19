---
description: >-
  Run a local Flash development server, test Endpoint functions on Runpod
  Serverless, and configure provisioning, ports, and updates.
---

# dev

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Start the Flash development server for local testing with automatic updates. A local development server provides a unified interface for testing while `@Endpoint` functions execute on Runpod Serverless.

```
flash dev [OPTIONS]
```

{% hint style="info" %}
`flash run` is a hidden alias for `flash dev` and works identically. New projects should use `flash dev`.
{% endhint %}

## Example <a href="#example" id="example"></a>

Start the development server with defaults:

```
flash dev
```

Start with auto-provisioning to eliminate cold-start delays:

```
flash dev --auto-provision
```

Start on a custom port:

```
flash dev --port 3000
```

## Flags <a href="#flags" id="flags"></a>

Host address to bind the server to.Port number for the server. If the port is already in use, Flash automatically tries the next available port.Enable or disable auto-reload on code changes. Enabled by default.Auto-provision all Serverless endpoints on startup instead of lazily on first call. Eliminates cold-start delays during development.

## Endpoint descriptions from docstrings <a href="#endpoint-descriptions-from-docstrings" id="endpoint-descriptions-from-docstrings"></a>

Flash extracts the first line of each function’s docstring and uses it in two places:

* **Startup table**: The “Description” column shows the docstring when the server starts.
* **Swagger UI**: The endpoint summary in the API explorer at `/docs`.

Add docstrings to your `@Endpoint` functions to make your API self-documenting:

```
@Endpoint(name="text-processor", gpu=GpuGroup.ANY)
def analyze_text(text: str) -> dict:
    """Analyze text and return sentiment scores."""
    # Implementation here
    return {"sentiment": "positive"}
```

When you run `flash dev`, the startup table displays “Analyze text and return sentiment scores” as the description for this endpoint, and the same text appears in the Swagger UI summary.

## Architecture <a href="#architecture" id="architecture"></a>

With `flash dev`, Flash starts a local development server alongside remote Serverless endpoints: **Key points:**

* A local development server provides a convenient testing interface at `localhost:8888`.
* `@Endpoint` functions deploy to Runpod Serverless with `live-` prefix to distinguish from production.
* Code changes are picked up automatically without restarting the server.
* The development server routes requests to appropriate remote endpoints.

This differs from `flash deploy`, where all endpoints run on Runpod without a local server.

## Auto-provisioning <a href="#auto-provisioning" id="auto-provisioning"></a>

By default, endpoints are provisioned lazily on first `@Endpoint` function call. Use `--auto-provision` to provision all endpoints at server startup:

```
flash dev --auto-provision
```

### How it works <a href="#how-it-works" id="how-it-works"></a>

1. **Discovery**: Scans your app for `@Endpoint` decorated functions.
2. **Deployment**: Deploys resources concurrently (up to 3 at a time).
3. **Confirmation**: Asks for confirmation if deploying more than 5 endpoints.
4. **Caching**: Stores deployed resources in `.flash/resources.pkl` for reuse.
5. **Updates**: Recognizes existing endpoints and updates if configuration changed.

### Benefits <a href="#benefits" id="benefits"></a>

* **Zero cold start**: All endpoints ready before you test them.
* **Faster development**: No waiting for deployment on first HTTP call.
* **Resource reuse**: Cached endpoints are reused across server restarts.

### When to use <a href="#when-to-use" id="when-to-use"></a>

* Local development with multiple endpoints.
* Testing workflows that call multiple remote functions.
* Debugging where you want deployment separated from handler logic.

## Provisioning modes <a href="#provisioning-modes" id="provisioning-modes"></a>

| Mode               | When endpoints are deployed        |
| ------------------ | ---------------------------------- |
| Default (lazy)     | On first `@Endpoint` function call |
| `--auto-provision` | At server startup                  |

## Testing your API <a href="#testing-your-api" id="testing-your-api"></a>

Once the server is running, test your endpoints:

```
# Health check
curl http://localhost:8888/

# Call a queue-based GPU endpoint (gpu_worker.py)
curl -X POST http://localhost:8888/gpu_worker/runsync \
  -H "Content-Type: application/json" \
  -d '{"input": {"input_data": {"message": "Hello from the GPU"}}}'

# Call a load-balanced endpoint (lb_worker.py)
curl -X POST http://localhost:8888/lb_worker/process \
  -H "Content-Type: application/json" \
  -d '{"input_data": {"message": "Hello from Flash"}}'
```

{% hint style="info" %}
Queue-based endpoints require the `{"input": {...}}` wrapper format to match deployed endpoint behavior. Load-balanced endpoints accept direct JSON payloads.
{% endhint %}

Open <a href="http://localhost:8888/docs" target="_blank">http://localhost:8888/docs</a> for the interactive API explorer.

## Requirements <a href="#requirements" id="requirements"></a>

* `RUNPOD_API_KEY` must be set in your `.env` file or environment.
* A valid Flash project structure (created by `flash init` or manually).

## flash dev vs flash deploy <a href="#flash-dev-vs-flash-deploy" id="flash-dev-vs-flash-deploy"></a>

| Aspect                       | `flash dev`                                                                      | `flash deploy`    |
| ---------------------------- | -------------------------------------------------------------------------------- | ----------------- |
| Local development server     | Yes (<a href="http://localhost:8888/" target="_blank">http://localhost:8888</a>) | No                |
| `@Endpoint` functions run on | Runpod Serverless                                                                | Runpod Serverless |
| Endpoint persistence         | Temporary (`live-` prefix)                                                       | Persistent        |
| Code updates                 | Automatic reload                                                                 | Manual redeploy   |
| Use case                     | Development                                                                      | Production        |

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash init`](init.md) - Create a new project
* [`flash deploy`](deploy.md) - Deploy to production
* [`flash undeploy`](undeploy.md) - Remove endpoints

Last modified on November 2, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/dev.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/dev" target="_blank">Raise issue</a>
