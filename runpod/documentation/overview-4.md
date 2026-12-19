---
description: >-
  Pay-as-you-go compute for AI models and compute-intensive workloads. Review
  configuration and operations guidance for Runpod Serverless.
---

# Overview

Runpod Serverless is a cloud computing platform that lets you serve AI models for and run other compute-intensive workloads without managing servers. You pay only while workers run, and workers scale down to zero after a short [idle timeout](endpoint-settings.md#idle-timeout) when there are no requests.

## Get started <a href="#get-started" id="get-started"></a>

## Quickstart <a href="#r_4eimndq6lkn4t9" id="r_4eimndq6lkn4t9"></a>

Write a handler function, build a worker image, create an endpoint, and send your first request.

## Generate images with ComfyUI <a href="#r_8eimndq6lkn4t9" id="r_8eimndq6lkn4t9"></a>

Deploy a ComfyUI worker and generate images using JSON workflows.

## Fork a worker repository <a href="#r_ceimndq6lkn4t9" id="r_ceimndq6lkn4t9"></a>

Use Runpod’s worker templates on GitHub as a starting point.

## Concepts <a href="#concepts" id="concepts"></a>

### [Endpoints](overview-7.md) <a href="#endpoints" id="endpoints"></a>

The access point for your Serverless application. Endpoints provide a URL where users or applications can send requests to run your code. Each endpoint can be configured with different compute resources, scaling settings, and other parameters to suit your specific needs.

### [Workers](overview-6.md) <a href="#workers" id="workers"></a>

The container instances that execute your code when requests arrive at your endpoint. Each worker runs your custom Docker container with your application code and dependencies. Runpod automatically manages worker lifecycle, starting them when requests arrive and stopping them when there are no requests to optimize resource usage.

### [Handler functions](overview-5.md) <a href="#handler-functions" id="handler-functions"></a>

The core of your Serverless application. These functions define how a worker processes incoming requests and returns results. They follow a simple pattern:

```
import runpod  # Required

def handler(event):
    # Extract input data from the request
    input_data = event["input"]
    
    # Process the input (replace this with your own code)
    result = process_data(input_data)
    
    # Return the result
    return result

runpod.serverless.start({"handler": handler})  # Required
```

{% hint style="info" %}
Handler functions are only used for (i.e. traditional endpoints). If you’re using a , the request structure and endpoints will depend on how you define your HTTP servers.
{% endhint %}

### [Requests](send-api-requests.md) <a href="#requests" id="requests"></a>

An HTTP request that you send to an endpoint, which can include parameters, payloads, and headers that define what the endpoint should process. For example, you can send a `POST` request to submit a , or a `GET` request to check status of a job, retrieve results, or check endpoint health. When a user/client sends a request to your endpoint:

1. If no workers are active, Runpod automatically starts one (cold start).
2. The request is queued until a worker is available.
3. A worker processes the request using your handler function.
4. The result is returned to the user/client after they call `/status` (or automatically if you used `/runsync`).
5. The worker keeps running and waits for more requests for up to the [idle timeout](endpoint-settings.md#idle-timeout). It is billed while it waits.
6. If no new requests arrive, the worker scales down and billing stops.

### Cold starts <a href="#cold-starts" id="cold-starts"></a>

A “cold start” is the time from when Runpod starts a worker until the worker is ready to take its first job. It happens when a request arrives and no running worker can take it, either because none are running or because all running workers are busy. It covers starting the container, loading models into GPU memory, and initializing runtime environments. A worker is billed during its cold start. See [worker lifecycle](overview-6.md#worker-lifecycle). Larger models take longer to load into memory, increasing cold start time, and request response time by extension. Minimizing cold start times is key to creating a responsive and cost-effective endpoint. You can reduce cold starts by using [cached models](cached-models.md), enabling [FlashBoot](endpoint-settings.md#flashboot), setting [active worker counts](endpoint-settings.md#active-min-workers) above zero.

### [Load balancing endpoints](overview-9.md) <a href="#load-balancing-endpoints" id="load-balancing-endpoints"></a>

These endpoints route incoming traffic directly to available workers, distributing requests across the worker pool. Unlike , they provide no queuing mechanism for request backlog. When using load balancing endpoints, you can define your own custom API endpoints without a handler function, using any HTTP framework of your choice (like FastAPI or Flask).

### Fitness checks and preflight checks <a href="#fitness-checks-and-preflight-checks" id="fitness-checks-and-preflight-checks"></a>

Validate your worker’s environment at startup before it takes traffic. Fitness checks, also known as preflight checks, run registered checks in order before a worker begins processing jobs, catching issues like missing GPUs, unloaded models, or bad configuration before any request reaches your worker. [Learn more about fitness checks and preflight checks](fitness-checks-and-preflight-checks.md)

## Development workflow <a href="#development-workflow" id="development-workflow"></a>

Here’s a typical Serverless development workflow:

1. [Write a handler function](overview-5.md) to process API requests.
2. [Test it locally](local-testing.md) using the Runpod SDK.
3. [Create a Dockerfile](create-a-dockerfile.md) to package the handler function and all its dependencies.
4. [Build and push](deploy-workers-from-docker-hub.md) the worker image to Docker Hub (or another container registry).
   * … or [deploy directly from a GitHub repository](deploy-workers-from-github.md).
5. Deploy the worker image to a [Serverless endpoint](overview-7.md).
6. [Monitor logs](monitor-logs.md), debug running workers [with SSH](connect-to-workers-with-ssh.md).
7. Adjust your [endpoint settings](endpoint-settings.md) to [optimize performance and cost](optimize-your-endpoints.md).
8. To update your endpoint logic, go back to step 1 and repeat the process.

Last modified on November 2, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/overview" target="_blank">Raise issue</a>
