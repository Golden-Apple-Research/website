---
description: >-
  Reference guide for all Serverless endpoint settings and parameters. Review
  configuration and operations guidance for Runpod Serverless.
---

# Endpoint settings

This guide details the configuration options available for Runpod Serverless endpoints.

{% hint style="info" %}
Some settings can only be updated after deploying your endpoint. See [Edit an endpoint](overview-7.md#edit-an-endpoint).
{% endhint %}

## Quick reference <a href="#quick-reference" id="quick-reference"></a>

These are the Runpod console defaults. REST v2 uses different defaults for idle timeout, execution timeout, and FlashBoot, and has no endpoint-level job TTL field; `type` and `scaling` are required when you create an endpoint through REST v2.

| Setting               | Default       | Description                                                           |
| --------------------- | ------------- | --------------------------------------------------------------------- |
| **Active workers**    | 0             | Always-on workers (eliminates cold starts)                            |
| **Max workers**       | 3             | Maximum concurrent workers                                            |
| **GPUs per worker**   | 1             | GPU count per worker instance                                         |
| **Idle timeout**      | 5s            | How long a running worker waits for a new request before scaling down |
| **Execution timeout** | 600s (10 min) | Max job duration                                                      |
| **Job TTL**           | 24h           | Total job lifespan in system                                          |
| **FlashBoot**         | Enabled       | Faster cold starts via state retention                                |

## General configuration <a href="#general-configuration" id="general-configuration"></a>

### Endpoint name <a href="#endpoint-name" id="endpoint-name"></a>

Display name for identifying your endpoint in the console. Does not affect the endpoint ID used for API requests.

### Endpoint type <a href="#endpoint-type" id="endpoint-type"></a>

**Queue-based endpoints** use a built-in queueing system with guaranteed execution and automatic retries. Ideal for async tasks, batch processing, and long-running jobs. Implemented using [handler functions](overview-5.md). **Load balancing endpoints** route traffic directly to workers, bypassing the queue. Designed for low-latency applications like real-time or custom REST APIs. See [Load balancing endpoints](overview-9.md).

### GPU configuration <a href="#gpu-configuration" id="gpu-configuration"></a>

Determines the hardware tier for your workers. Select multiple GPU categories to create a prioritized fallback list. If your first choice is unavailable, Runpod automatically uses the next option. Selecting multiple types improves availability during high demand.

| **GPU type(s)**         | **Memory** | **Cost per second** | **Description**                                       |
| ----------------------- | ---------- | ------------------- | ----------------------------------------------------- |
| A4000, A4500, RTX 4000  | 16 GB      | $0.00016            | The most cost-effective for small models.             |
| L4, A5000, 3090         | 24 GB      | $0.00019            | Great for small-to-medium sized inference workloads.  |
| 4090 PRO                | 24 GB      | $0.00031            | Extreme throughput for small-to-medium models.        |
| A6000, A40              | 48 GB      | $0.00034            | A cost-effective option for running big models.       |
| L40, L40S, 6000 Ada PRO | 48 GB      | $0.00053            | Extreme inference throughput on LLMs like Llama 3 7B. |
| A100                    | 80 GB      | $0.00076            | High throughput GPU, yet still very cost-effective.   |
| H100 PRO                | 80 GB      | $0.00116            | Extreme throughput for big models.                    |
| 6000s PRO               | 96 GB      | $0.00111            | High throughput for large model inference workloads.  |
| H200 PRO                | 141 GB     | $0.00155            | Extreme throughput for huge models.                   |
| B200                    | 180 GB     | $0.00240            | Maximum throughput for huge models.                   |

#### GPU priority and worker distribution <a href="#gpu-priority-and-worker-distribution" id="gpu-priority-and-worker-distribution"></a>

Specify up to three GPU types in priority order when configuring an endpoint. Runpod uses this ranking to distribute workers across available GPUs, improving availability during high demand. For endpoints with five or more workers, Runpod distributes workers across your selected GPU priorities. Most workers run on your primary GPU type, with fewer assigned to secondary and tertiary selections. This reduces throttling when your primary GPU is constrained. For endpoints with fewer than five workers, all workers use the highest-priority GPU type available.

## Worker scaling <a href="#worker-scaling" id="worker-scaling"></a>

### Active workers <a href="#active-workers" id="active-workers"></a>

Minimum number of workers that remain warm and ready at all times. Setting this to 1+ eliminates cold starts. Active workers incur charges continuously, including when they have no jobs.

### Max workers <a href="#max-workers" id="max-workers"></a>

Maximum concurrent instances your endpoint can scale to. Acts as a cost safety limit and concurrency cap. Set \~20% higher than expected max concurrency to handle traffic spikes smoothly.

### GPUs per worker <a href="#gpus-per-worker" id="gpus-per-worker"></a>

Number of GPUs assigned to each worker instance. Default is 1. Generally prioritize fewer high-end GPUs over multiple lower-tier GPUs.

### Auto-scaling type <a href="#auto-scaling-type" id="auto-scaling-type"></a>

**Queue delay**: Adds workers when requests wait longer than the threshold (default: 4 seconds). Best when slight delays are acceptable for higher utilization. **Request count**: More aggressive scaling based on pending + active work. Formula: `Math.ceil((requestsInQueue + requestsInProgress) / scalerValue)`. Use scaler value of 1 for max responsiveness. Recommended for LLM workloads or frequent short requests.

## Lifecycle and timeouts <a href="#lifecycle-and-timeouts" id="lifecycle-and-timeouts"></a>

### Idle timeout <a href="#idle-timeout" id="idle-timeout"></a>

How long a worker keeps running after its last job, waiting for a new request, before it scales down. The worker is billed while it waits, and a request that arrives in this window starts immediately with no cold start. Console default: 5 seconds. REST v2 default: `workers.idleTimeout` is 10 seconds. The console shows a waiting worker as **Running**. **Idle** in the console means a worker that has already scaled down and is not billed. See [worker lifecycle](overview-6.md#worker-lifecycle).

### Idle endpoint scale-down <a href="#idle-endpoint-scale-down" id="idle-endpoint-scale-down"></a>

Runpod automatically scales down endpoints that receive no requests for an extended period, so unused endpoints do not keep consuming your account balance.

* After 7 days with no requests, Runpod reduces max workers to 2 and sends you an email notification the day before.
* After 14 days with no requests, Runpod sets max workers to 0 and sends another email notification the day before.

This scale-down is automatic and system-driven. Any incoming request resets the timer, so an endpoint that continues to receive traffic is not affected.

{% hint style="success" %}
To prevent scale-down, send the endpoint at least one request every 7 days. A scheduled ping is enough to reset the timer.
{% endhint %}

Once an endpoint scales down, max workers stays at its reduced value until you raise it. To use the endpoint again, increase max workers in the Runpod console.

### Initialization timeout <a href="#initialization-timeout" id="initialization-timeout"></a>

Initialization timeout sets how long, in seconds, a worker can take to initialize before Runpod stops it. The default is 420 seconds. Range: 60 to 14400 seconds. The timeout starts when the worker moves to Running and ends when it reports ready. If your worker downloads a model during cold start, that download counts toward the timeout, so set a higher value for large models. For what’s billed during cold start, see [Compute cost breakdown](pricing-2.md#compute-cost-breakdown). With the REST API, set `workers.initTimeout` in seconds when you [create](https://docs.runpod.io/api-reference-v2/serverless/create-a-serverless-endpoint) or [update](https://docs.runpod.io/api-reference-v2/serverless/update-a-serverless-endpoint) an endpoint. Sending `null` on update clears the setting, and the worker falls back to `RUNPOD_INIT_TIMEOUT`, then 420 seconds. If you set the `RUNPOD_INIT_TIMEOUT` environment variable, it still applies when Initialization timeout is not set. When both are set, Initialization timeout wins.

### Execution timeout <a href="#execution-timeout" id="execution-timeout"></a>

Maximum duration for a single job. When exceeded, the job fails and the worker stops. Keep enabled to prevent runaway jobs. Console default: 600s (10 min). REST v2 default: `timeout` is 300000 ms (5 min). Range: 5s to 7 days. Configure in **Advanced** settings, or override per-request via `executionTimeout` in the [job policy](send-api-requests.md#execution-policies).

### Job TTL (time-to-live) <a href="#job-ttl-time-to-live" id="job-ttl-time-to-live"></a>

Total lifespan of a job in the system. When TTL expires, job data is deleted regardless of state (queued, running, or completed). Default: 24 hours. Range: 10s to 7 days. The timer starts at submission, not execution. If a job queues for 45 minutes with a 1-hour TTL, only 15 minutes remain for execution. REST v2 has no endpoint-level job TTL field when you [create an endpoint](https://docs.runpod.io/api-reference-v2/serverless/create-a-serverless-endpoint). Set `ttl` per request in the [job policy](send-api-requests.md#execution-policies) instead.

{% hint style="warning" %}
TTL is a hard limit. If it expires while a job is running, the job is immediately removed and status checks return 404. Set TTL to cover both expected queue time and execution time.
{% endhint %}

Override per-request via `ttl` in the [job policy](send-api-requests.md#execution-policies).

### Result retention <a href="#result-retention" id="result-retention"></a>

| Request type      | Retention | Notes                                                       |
| ----------------- | --------- | ----------------------------------------------------------- |
| Async (`/run`)    | 30 min    | Retrieve via `/status/{job_id}`                             |
| Sync (`/runsync`) | 1 min     | Returned in response; also available via `/status/{job_id}` |

Results are permanently deleted after retention expires.

## Performance features <a href="#performance-features" id="performance-features"></a>

### FlashBoot <a href="#flashboot" id="flashboot"></a>

Reduces cold starts by retaining worker state after spin-down, allowing faster “revival” than fresh boots. Most effective on endpoints with consistent traffic where workers frequently cycle between active and idle. FlashBoot applies only to Serverless endpoint workers and has no effect on Pods, which stay provisioned until you stop or terminate them. The console enables FlashBoot by default for new GPU and CPU endpoints, and you can edit existing endpoints to enable or disable it. REST v2 default: `flashboot` is `OFF`. Set it to `FLASHBOOT` to enable it.

### Model <a href="#model" id="model"></a>

Select from [cached models](cached-models.md) to schedule workers on with model files pre-loaded. Significantly reduces model loading time during initialization.

## Advanced settings <a href="#advanced-settings" id="advanced-settings"></a>

### Data centers <a href="#data-centers" id="data-centers"></a>

Restrict your endpoint to specific regions. For maximum availability, allow all data centers:restricting decreases the available GPU pool.

### Network volumes <a href="#network-volumes" id="network-volumes"></a>

[Network volumes](https://docs.runpod.io/storage/network-volumes) provide persistent storage across worker restarts. Tradeoffs: adds network latency and restricts your endpoint to the volume’s data center. Use only when you need shared persistence or datasets exceeding container limits.

### CUDA version selection <a href="#cuda-version-selection" id="cuda-version-selection"></a>

Ensures workers run on with compatible drivers. Select your required version plus all newer versions, since CUDA is backward compatible and a wider range increases available hardware.

### Expose HTTP/TCP ports <a href="#expose-http-tcp-ports" id="expose-http-tcp-ports"></a>

Exposes the worker’s public IP and port for direct external communication. Required for persistent connections like WebSockets.Last modified on December 18, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/endpoints/endpoint-configurations.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/endpoints/endpoint-configurations" target="_blank">Raise issue</a>
