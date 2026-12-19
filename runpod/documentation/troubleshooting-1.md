---
description: >-
  Common issues and solutions for Serverless endpoints and workers. Review
  configuration and operations guidance for Runpod Serverless.
---

# Troubleshooting

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Troubleshooting

> Common issues and solutions for Serverless endpoints and workers. Review configuration and operations guidance for Runpod Serverless.

### Deployment issues

#### Worker fails to start

If your worker fails to start or initialize:

1. **Check logs**: View endpoint logs in the [Runpod console](https://www.console.runpod.io/serverless) for error messages.
2. **Verify local testing**: Ensure your handler works in [local testing](local-testing.md) before deploying.
3. **Check dependencies**: Verify all dependencies are installed in your [Docker image](create-a-dockerfile.md).
4. **GPU compatibility**: Ensure your Docker image is compatible with the selected GPU type.
5. **Input format**: Verify your [input format](send-api-requests.md) matches what your handler expects.

#### Worker stays initializing after the SDK install fails

Starting with `runpod` 2.5.0, the Runpod Python SDK requires Python 3.11 or later. On a Python 3.10 image, an unpinned `pip install runpod` installs the last release that supports Python 3.10, so the worker still starts. If the image pins `runpod` 2.5.0 or later, for example `runpod>=2.5`, pip refuses the install. When that install runs in the worker's start command, the worker never starts and stays initializing. The pip error appears only in the worker logs.

To fix this, base your worker image on Python 3.11 or later, for example `FROM python:3.11-slim`. Then rebuild and redeploy the image.

#### Worker initializes but fails on requests

| Issue                   | Solution                                                                    |
| ----------------------- | --------------------------------------------------------------------------- |
| Input validation errors | Add input validation in your handler and check logs for the expected format |
| Missing dependencies    | Verify all required packages are in your Dockerfile                         |
| Model loading failures  | Check GPU memory requirements and model path                                |
| Permission errors       | Ensure files are readable and directories are writable                      |

### Job issues

#### Jobs stuck in queue

If jobs remain `IN_QUEUE` for extended periods:

* **No workers available**: Check if `max_workers` is set appropriately.
* **Workers throttled**: The hosts holding your workers have no free GPUs. Check the Workers tab for throttled workers, and consider adding more GPU types to your endpoint.
* **Cold start delays**: The first request after workers scale down has to wait for a worker to start. Consider increasing `min_workers` or enabling [FlashBoot](endpoint-settings.md#flashboot).

#### Jobs funneled to a single worker

If your endpoint has multiple workers but nearly all jobs run on one worker while the others sit idle, and jobs stay `IN_QUEUE` even though workers are available, you may be running an affected version of the Runpod Python SDK.

Versions 1.7.11 through 1.10.0 could corrupt per-worker job tracking on endpoints that use a network volume, causing most workers to stop pulling new jobs. This most often appeared on network volume endpoints such as ComfyUI workers.

To fix this, upgrade the Runpod Python SDK to version 1.10.1 or later:

```bash
pip install --upgrade "runpod>=1.10.1"
```

Then rebuild and redeploy your worker image so the fix takes effect. No configuration or code changes are required.

#### Jobs timing out

| Cause                     | Solution                                                                                  |
| ------------------------- | ----------------------------------------------------------------------------------------- |
| Processing takes too long | Increase `executionTimeout` in your [job policy](send-api-requests.md#execution-policies) |
| Model loading too slow    | Use [model caching](cached-models.md) or bake models into your image                      |
| TTL too short             | Set `ttl` to cover both queue time and execution time                                     |

#### Jobs failing

Check the job status response for error details. Common causes:

* **Handler exceptions**: Unhandled exceptions in your handler code. Add try/catch blocks and return structured errors.
* **OOM (Out of Memory)**: Model or batch size exceeds GPU memory. Reduce batch size or use a larger GPU.
* **Timeout**: Job exceeded execution timeout. Increase timeout or optimize processing.

### Endpoint scaling issues

#### My endpoint was scaled down unexpectedly

If your endpoint's max workers dropped without any change on your end, Runpod scaled the endpoint down automatically. This happens in two situations:

* **Prolonged inactivity**: When an endpoint receives no requests for 3 days, its max workers is reduced to 2, and after 7 days its max workers is set to 0. Runpod emails you when the first reduction happens. For more details, see [idle endpoint scale-down](endpoint-settings.md#idle-endpoint-scale-down).
* **Repeated unhealthy workers**: When an endpoint consistently produces unhealthy (crashing) workers, Runpod scales it down to stop billing and reduce thrashing, and sends you an email.

To bring the endpoint back, increase its max workers in the [Runpod console](https://www.console.runpod.io/serverless). If the scale-down was caused by unhealthy workers, fix the underlying problem first, or the endpoint may be scaled down again. Check the [logs](monitor-logs.md) for crash errors, and verify your worker using [local testing](local-testing.md).

### Cold start issues

#### Slow cold starts

Cold start time runs from when a worker starts until your handler is ready to take a job. It includes container startup, model loading, and initialization. To reduce cold starts:

1. **Use model caching**: Store models on [network volumes](cached-models.md) instead of downloading on each start.
2. **Enable FlashBoot**: Use [FlashBoot](endpoint-settings.md#flashboot) for faster container initialization.
3. **Optimize image size**: Use smaller base images and remove unnecessary dependencies.
4. **Initialize outside handler**: Load models at module level, not inside the handler function.

```python
# Good: Load model once at startup
model = load_model()

def handler(job):
    return model.predict(job["input"])

# Bad: Load model on every request
def handler(job):
    model = load_model()  # Slow!
    return model.predict(job["input"])
```

#### Too many cold starts

If you're seeing frequent cold starts:

* **Increase idle timeout**: Set a longer `idle_timeout` to keep workers warm between requests.
* **Set minimum workers**: Configure `min_workers` > 0 to maintain warm workers.
* **Check traffic patterns**: Sporadic traffic causes more cold starts than steady traffic.

### Logging issues

#### Missing logs

If logs aren't appearing in the console:

1. **Check throttling**: Excessive logging triggers throttling. Reduce log verbosity.
2. **Verify output streams**: Ensure you're writing to stdout/stderr, not just files.
3. **Check worker status**: Logs only appear for successfully initialized workers.
4. **Retention period**: Logs older than 32 days are automatically removed.

#### Log throttling

To avoid log throttling:

* Reduce log verbosity in production.
* Use structured logging for efficiency.
* Store detailed logs on [network volumes](storage-options-1.md) instead of console output.

### vLLM-specific issues

#### OOM errors

If your vLLM worker runs out of memory:

* Lower `GPU_MEMORY_UTILIZATION` from 0.90 to 0.85.
* Reduce `MAX_MODEL_LEN` to limit context window.
* Use a GPU with more VRAM.

#### Model not loading

| Issue                     | Solution                                                                                   |
| ------------------------- | ------------------------------------------------------------------------------------------ |
| Model not found           | Verify `MODEL_NAME` matches the Hugging Face model ID exactly                              |
| Gated model access denied | Set `HF_TOKEN` with a token that has access to the model                                   |
| Incompatible model        | Check [vLLM supported models](https://docs.vllm.ai/en/latest/models/supported_models.html) |

#### OpenAI API errors

| Error              | Cause              | Solution                                                        |
| ------------------ | ------------------ | --------------------------------------------------------------- |
| 401 Unauthorized   | Invalid API key    | Verify `RUNPOD_API_KEY` is correct                              |
| 404 Not Found      | Wrong endpoint URL | Use the format `https://api.runpod.ai/v2/ENDPOINT_ID/openai/v1` |
| Connection refused | Endpoint not ready | Wait for workers to initialize                                  |

### Load balancing endpoint issues

#### "No workers available" error

This means workers didn't initialize in time. Common causes:

* **First request**: Workers need time to start. Retry the request. (See [Handling cold starts](overview-9.md#handling-cold-starts) for more information.)
* **All workers busy**: Increase `max_workers` to handle more concurrent requests.
* **Workers crashing**: Check logs for initialization errors.

#### Requests not reaching workers

Verify your HTTP server is:

* Listening on port 8000 (or the port specified in your configuration).
* Binding to `0.0.0.0`, not `127.0.0.1`.
* Returning proper HTTP responses.

### Getting help

If you're still experiencing issues:

1. **Check endpoint logs** for detailed error messages.
2. **SSH into workers** using [SSH access](connect-to-workers-with-ssh.md) to debug in real-time.
3. **Review metrics** in the Metrics tab to identify patterns.
4. **Contact support** at [help@runpod.io](mailto:help@runpod.io) with your endpoint ID and error details.
