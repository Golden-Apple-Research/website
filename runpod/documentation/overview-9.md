---
description: >-
  Deploy custom direct-access REST APIs with load balancing Serverless
  endpoints. Review configuration and operations guidance for Runpod Serverless.
---

# Overview

Load balancing endpoints route incoming traffic directly to available workers, bypassing the queueing system. Unlike that process requests sequentially, load balancing distributes requests across your worker pool for lower latency. You can create custom REST endpoints accessible via a unique URL:

```
https://ENDPOINT_ID.api.runpod.ai/YOUR_CUSTOM_PATH
```

## Build a worker <a href="#r_8eimndq6lkn4t9" id="r_8eimndq6lkn4t9"></a>

Create and deploy a load balancing worker.

## vLLM load balancer <a href="#r_geimndq6lkn4t9" id="r_geimndq6lkn4t9"></a>

Deploy vLLM with load balancing.

## Load balancing vs. queue-based endpoints <a href="#load-balancing-vs-queue-based-endpoints" id="load-balancing-vs-queue-based-endpoints"></a>

### Queue-based endpoints <a href="#queue-based-endpoints" id="queue-based-endpoints"></a>

With queue-based endpoints, are placed in a queue and processed in order. They use the standard handler pattern (`def handler(job)`) and are accessed through fixed endpoints like `/run` and `/runsync`. These endpoints are better for tasks that can be processed asynchronously and guarantee request processing, similar to how TCP guarantees packet delivery in networking.

### Load balancing endpoints (new) <a href="#load-balancing-endpoints-new" id="load-balancing-endpoints-new"></a>

Load balancing endpoints send requests directly to workers without queuing. You can use any HTTP framework such as FastAPI or Flask, and define custom URL paths and API contracts to suit your specific needs. These endpoints are ideal for real-time applications and streaming, but provide no queuing mechanism for request backlog, similar to UDP’s behavior in networking.

## Endpoint type comparison table <a href="#endpoint-type-comparison-table" id="endpoint-type-comparison-table"></a>

| Aspect              | Load balancing                            | Queue-based                           |
| ------------------- | ----------------------------------------- | ------------------------------------- |
| **Request flow**    | Direct to worker HTTP server              | Through queueing system               |
| **Implementation**  | Custom HTTP server (FastAPI, Flask, etc.) | Handler function                      |
| **API flexibility** | Custom URL paths, any HTTP capability     | Fixed `/run` and `/runsync` endpoints |
| **Backpressure**    | Drops requests when overloaded            | Queue buffering                       |
| **Latency**         | Lower (single-hop)                        | Higher (queue + worker)               |
| **Error handling**  | No built-in retry                         | Automatic retries                     |

## Worker comparison <a href="#worker-comparison" id="worker-comparison"></a>

**Queue-based worker** (traditional):

```
import runpod

def handler(job):
    prompt = job["input"].get("prompt", "Hello world")
    return {"generated_text": f"Generated text for: {prompt}"}

runpod.serverless.start({"handler": handler})
```

**Load balancing worker** (custom HTTP server):

```
from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/ping")
async def health_check():
    return {"status": "healthy"}

@app.post("/generate")
async def generate(request: dict):
    return {"generated_text": f"Generated text for: {request['prompt']}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "80")))
```

This exposes custom endpoints: `https://ENDPOINT_ID.api.runpod.ai/ping` and `https://ENDPOINT_ID.api.runpod.ai/generate`

## Health checks <a href="#health-checks" id="health-checks"></a>

Each worker exposes a health check endpoint on the `PORT_HEALTH` port, and the load balancer polls it periodically to decide whether the worker is healthy enough to receive traffic. By default the load balancer polls `/ping`, but you can point it at any path by setting the `HEALTH_CHECK_PATH` environment variable. This is useful when you deploy a public image whose server already exposes a health check at a different path, such as a `llama.cpp` image that serves `/health`, so you don’t need to build a custom image just to satisfy the health check.

{% hint style="info" %}
You can also set the health check path directly in the Runpod console when creating a new endpoint. The **Health check endpoint** field appears on the Configure image step. Leave it empty to use the default `/ping`.
{% endhint %}

The load balancer interprets the response code from the health check endpoint as follows:

| Response code | Status       |
| ------------- | ------------ |
| `200`         | Healthy      |
| `204`         | Initializing |
| Other         | Unhealthy    |

Unhealthy workers are automatically removed from the routing pool.

{% hint style="info" %}
When calculating endpoint metrics, Runpod calculates the cold start time for load balancing workers by measuring the time it takes between the health check endpoint first returning `204` until it first returns `200`.
{% endhint %}

## Environment variables <a href="#environment-variables" id="environment-variables"></a>

| Variable            | Default | Description                                         |
| ------------------- | ------- | --------------------------------------------------- |
| `PORT`              | `80`    | Main application server port                        |
| `PORT_HEALTH`       | `80`    | Health check endpoint port                          |
| `HEALTH_CHECK_PATH` | `/ping` | Path the load balancer polls to check worker health |

Changing `PORT` doesn’t change `PORT_HEALTH`: each defaults to `80` separately. If you set `PORT` to another port, set `PORT_HEALTH` too, usually to the same value. Otherwise the load balancer checks health on port 80, gets no answer, and the worker never becomes ready. If using a custom port, add it to your endpoint’s environment variables and expose it in container configuration (under **Expose HTTP Ports (Max 10)**).

## Timeouts and limits <a href="#timeouts-and-limits" id="timeouts-and-limits"></a>

| Limit                  | Value                        |
| ---------------------- | ---------------------------- |
| **Request timeout**    | 2 min (no worker available)  |
| **Processing timeout** | 5.5 min (per request)        |
| **Payload limit**      | 30 MB (request and response) |

For payloads larger than 30 MB, use [network volumes](https://docs.runpod.io/storage/network-volumes) or implement chunking.

{% hint style="warning" %}
If your server ports are misconfigured, workers stay up for 8 minutes before terminating, returning `502` errors.
{% endhint %}

## Handling cold starts <a href="#handling-cold-starts" id="handling-cold-starts"></a>

When workers are initializing, you may get “no workers available” errors. Implement retry logic to handle this:

```
import requests
import time

def health_check_with_retry(base_url, api_key, max_retries=3, delay=5):
    headers = {"Authorization": f"Bearer {api_key}"}

    for attempt in range(max_retries):
        try:
            response = requests.get(f"{base_url}/ping", headers=headers, timeout=10)
            if response.status_code == 200:
                return True
        except Exception:
            pass
        if attempt < max_retries - 1:
            time.sleep(delay)
    return False

# Usage
if health_check_with_retry("https://ENDPOINT_ID.api.runpod.ai", "RUNPOD_API_KEY"):
    # Worker ready, send requests
    pass
```

Use at least 3 retries with 5-10 second delays.

## When to use queue-based endpoints <a href="#when-to-use-queue-based-endpoints" id="when-to-use-queue-based-endpoints"></a>

Use queue-based endpoints when you need:

* Job-based or long-running workloads that run for extended periods. Load balancing is not suited for long-running tasks and would time out or drop the request.
* Guaranteed execution where every request is queued and processed, even during traffic spikes. No requests are dropped when workers are busy.
* Batch or offline workloads processed asynchronously where latency is not critical, such as nightly dataset processing, pre-computing embeddings, or running evaluations.
* Automatic retries on failure without any client-side logic.
* Configurable concurrency that supports both low and high concurrency workloads depending on your needs.

Choose queue-based when your workload can tolerate higher latency in exchange for reliability and guaranteed delivery. If your use case is a short, real-time request/response transaction, use a load balancing endpoint instead.

## When to use load balancing endpoints <a href="#when-to-use-load-balancing-endpoints" id="when-to-use-load-balancing-endpoints"></a>

Use load balancing endpoints when you need:

* Direct access to your model’s HTTP server without queueing overhead.
* Internal batching systems like vLLM that manage their own request batching internally.
* Non-JSON payloads such as binary data or multipart uploads.
* Multiple endpoints within a single worker using custom URL paths and any HTTP framework.
* Low-latency real-time applications where responses are immediate and ephemeral, such as serving a file download or returning page stats.

Choose load balancing when your workload is latency-sensitive and responses are immediate. If your use case involves long-running jobs or requires guaranteed delivery, use a queue-based endpoint instead.Last modified on October 26, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/load-balancing/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/load-balancing/overview" target="_blank">Raise issue</a>
