---
description: >-
  Call your deployed Flash endpoints using HTTP requests for queue-based and
  load-balanced configurations.
---

# Send API requests to deployed endpoints

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

After deploying your Flash app with `flash deploy`, you can call your endpoints directly via HTTP. The request format depends on whether you’re using queue-based or load-balanced configurations.

## Authentication <a href="#authentication" id="authentication"></a>

All deployed endpoints require authentication with your Runpod API key:

```
export RUNPOD_API_KEY="your_key_here"

curl -X POST https://YOUR_ENDPOINT_URL/path \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"param": "value"}'
```

{% hint style="success" %}
Your endpoint URLs are displayed after running `flash deploy`. You can also view them with `flash env get <environment-name>`.
{% endhint %}

## Queue-based endpoints <a href="#queue-based-endpoints" id="queue-based-endpoints"></a>

Queue-based endpoints (using `@Endpoint(name=..., gpu=...)` decorator) provide two routes for job submission: `/run` (asynchronous) and `/runsync` (synchronous).

### Asynchronous calls (`/run`) <a href="#asynchronous-calls-run" id="asynchronous-calls-run"></a>

Submit a job and receive a job ID for later status checking:

```
curl -X POST https://api.runpod.ai/v2/abc123xyz/run \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"input": {"prompt": "Hello world"}}'
```

**Response:**

```
{
    "id": "job-abc-123",
    "status": "IN_QUEUE"
}
```

**Check job status and retrieve results:**

```
curl https://api.runpod.ai/v2/abc123xyz/status/job-abc-123 \
    -H "Authorization: Bearer $RUNPOD_API_KEY"
```

**When the job completes:**

```
{
    "id": "job-abc-123",
    "status": "COMPLETED",
    "output": {
        "generated_text": "Hello world from GPU!"
    }
}
```

### Synchronous calls (`/runsync`) <a href="#synchronous-calls-runsync" id="synchronous-calls-runsync"></a>

Wait for job completion and receive results directly (with timeout):

```
curl -X POST https://api.runpod.ai/v2/abc123xyz/runsync \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"input": {"prompt": "Hello world"}}'
```

**Response (after job completes):**

```
{
    "id": "job-abc-123",
    "status": "COMPLETED",
    "output": {
        "generated_text": "Hello world from GPU!"
    }
}
```

The `/runsync` endpoint has a 60-second client-side timeout by default. If you’ve configured `execution_timeout_ms` on your endpoint, the client timeout uses that value instead. For jobs that take longer than 60 seconds, set `execution_timeout_ms` to prevent `/runsync` requests from timing out.

{% hint style="success" %}
Use `/run` for long-running jobs that you’ll check later. Use `/runsync` for quick jobs where you want immediate results (with timeout protection).
{% endhint %}

### Queue-based request format <a href="#queue-based-request-format" id="queue-based-request-format"></a>

Queue-based endpoints expect input wrapped in an `{"input": {...}}` object:

```
curl -X POST https://api.runpod.ai/v2/abc123xyz/runsync \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
        "input": {
            "param1": "value1",
            "param2": "value2"
        }
    }'
```

The structure inside `"input"` depends on your `@Endpoint` function signature.

### Job status states <a href="#job-status-states" id="job-status-states"></a>

| Status        | Description                       |
| ------------- | --------------------------------- |
| `IN_QUEUE`    | Waiting for an available worker   |
| `IN_PROGRESS` | Worker is executing your function |
| `COMPLETED`   | Function finished successfully    |
| `FAILED`      | Execution encountered an error    |

## Load-balanced endpoints <a href="#load-balanced-endpoints" id="load-balanced-endpoints"></a>

Load-balanced endpoints (using `api = Endpoint(...); @api.post("/path")` pattern) provide custom HTTP routes with direct request/response patterns.

### Calling load-balanced routes <a href="#calling-load-balanced-routes" id="calling-load-balanced-routes"></a>

All routes share the same base URL. Append the route path to call specific functions:

```
# POST route
curl -X POST https://abc123xyz.api.runpod.ai/analyze \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"text": "Hello world from Flash"}'

# GET route
curl -X GET https://abc123xyz.api.runpod.ai/info \
    -H "Authorization: Bearer $RUNPOD_API_KEY"

# Another POST route (same endpoint URL)
curl -X POST https://abc123xyz.api.runpod.ai/validate \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"name": "Alice", "email": "alice@example.com"}'
```

### Load-balanced request format <a href="#load-balanced-request-format" id="load-balanced-request-format"></a>

Load-balanced endpoints accept direct JSON payloads (no `{"input": {...}}` wrapper):

```
curl -X POST https://abc123xyz.api.runpod.ai/process \
    -H "Authorization: Bearer $RUNPOD_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
        "param1": "value1",
        "param2": "value2"
    }'
```

The payload structure depends on your function signature. Each route can accept different parameters.

### Multiple routes, single endpoint <a href="#multiple-routes-single-endpoint" id="multiple-routes-single-endpoint"></a>

A single load-balanced endpoint can serve multiple routes:

```
from runpod_flash import Endpoint

api = Endpoint(name="api-server", cpu="cpu5c-4-8", workers=(1, 5))

# All these routes share one endpoint URL
@api.post("/generate")
async def generate_text(prompt: str): ...

@api.post("/translate")
async def translate_text(text: str): ...

@api.get("/health")
async def health_check(): ...
```

```
# All use the same base URL with different paths
curl -X POST https://abc123xyz.api.runpod.ai/generate -H "..." -d '{...}'
curl -X POST https://abc123xyz.api.runpod.ai/translate -H "..." -d '{...}'
curl -X GET https://abc123xyz.api.runpod.ai/health -H "..."
```

## Quick reference <a href="#quick-reference" id="quick-reference"></a>

| Endpoint Type | Routes                             | Request Format      | Response                        |
| ------------- | ---------------------------------- | ------------------- | ------------------------------- |
| Queue-based   | `/run`, `/runsync`, `/status/{id}` | `{"input": {...}}`  | Job ID (async) or result (sync) |
| Load-balanced | Custom paths (e.g., `/process`)    | Direct JSON payload | Direct response                 |

## Response status codes <a href="#response-status-codes" id="response-status-codes"></a>

| Code  | Meaning                                               |
| ----- | ----------------------------------------------------- |
| `200` | Success (load-balanced) or job accepted (queue-based) |
| `400` | Bad request (invalid input format)                    |
| `401` | Unauthorized (invalid or missing API key)             |
| `404` | Route not found                                       |
| `500` | Internal server error                                 |

## Error handling <a href="#error-handling" id="error-handling"></a>

Queue-based errors appear in the job output:

```
{
    "id": "job-abc-123",
    "status": "FAILED",
    "error": "Error message from your function"
}
```

Load-balanced errors return HTTP error codes with JSON body:

```
{
    "error": "Error message from your function",
    "detail": "Additional error context"
}
```

## Using SDKs <a href="#using-sdks" id="using-sdks"></a>

For programmatic access, use the Runpod Python SDK:

```
import runpod

# Set API key
runpod.api_key = "your_api_key"

# Connect to endpoint
endpoint = runpod.Endpoint("YOUR_ENDPOINT_ID")

# Async call (returns job object immediately)
run_request = endpoint.run({"prompt": "Hello world"})
status = run_request.status()  # Check status
output = run_request.output()  # Get result once complete

# Sync call (blocks until complete)
result = endpoint.run_sync({"prompt": "Hello world"})
```

See the [Runpod SDK documentation](https://docs.runpod.io/serverless/endpoints/send-requests) for complete SDK usage.

## Next steps <a href="#next-steps" id="next-steps"></a>

## Deploy apps <a href="#r_f6imndq6lkn4t9" id="r_f6imndq6lkn4t9"></a>

Deploy your Flash app to get endpoint URLs.

## Configuration reference <a href="#r_n6imndq6lkn4t9" id="r_n6imndq6lkn4t9"></a>

View all endpoint configuration parameters.

## Runpod SDK <a href="#r_v6imndq6lkn4t9" id="r_v6imndq6lkn4t9"></a>

Use the Python SDK for programmatic access.Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/apps/requests.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/apps/requests" target="_blank">Raise issue</a>
