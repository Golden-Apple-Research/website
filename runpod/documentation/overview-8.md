---
description: >-
  Deploy scalable LLM inference endpoints using vLLM workers. Review setup,
  configuration, deployment, and operations guidance for Runpod Serverless.
---

# Overview

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Overview

> Deploy scalable LLM inference endpoints using vLLM workers. Review setup, configuration, deployment, and operations guidance for Runpod Serverless.

vLLM workers deploy and serve large language models on Runpod Serverless with fast inference and automatic scaling. Deploy directly from the [Runpod Hub](https://console.runpod.io/hub/listing/runpod-workers/worker-vllm) or customize using the [runpod-workers/worker-vllm](https://github.com/runpod-workers/worker-vllm) repository as a base.

> \[card] [Get started](deploy-vllm-on-runpod-serverless.md)
>
> Deploy your first vLLM worker in minutes.

> \[card] [Configuration](configure-vllm-to-work-with-your-model.md)
>
> Configure your vLLM endpoint with environment variables.

> \[card] [Send requests](send-requests-to-vllm-workers.md)
>
> Send requests using Runpod's native API.

> \[card] [OpenAI compatibility](openai-api-compatibility.md)
>
> Integrate vLLM with OpenAI-compatible tools.

### What is vLLM?

vLLM is an open-source inference engine optimized for serving large language models. It maximizes throughput and minimizes latency through techniques like PagedAttention and continuous batching.

* [**PagedAttention**](https://docs.vllm.ai/en/latest/design/paged_attention.html): Breaks KV cache into pages for efficient memory use, enabling higher concurrency and larger models on smaller GPUs.
* **Continuous batching**: Processes requests as they arrive rather than waiting for batches, keeping GPUs busy and reducing latency.
* **OpenAI compatibility**: Drop-in replacement for OpenAI's API. Switch by changing the endpoint URL and API key.
* **Hugging Face integration**: Supports most models including Llama, Mistral, Qwen, Gemma, DeepSeek, and [many more](https://docs.vllm.ai/en/latest/models/supported_models.html).
* **Auto-scaling**: Scales from zero to many workers based on demand, with per-second billing.

### Deployment options

* [**Cached models**](cached-models.md) (recommended): Fastest setup with lower storage costs. Best for most deployments.
* [**Baked-in models**](create-a-dockerfile.md#including-models-and-files): Eliminates download time and reduces cold starts to seconds. Requires building a custom Docker image.

### Configuration

Default settings work for many models, but some require additional [environment variables](vllm-environment-variables.md) (which map to `vllm serve` flags). Consult your model's Hugging Face README and the [vLLM documentation](https://docs.vllm.ai/en/latest/usage/) for model-specific requirements.
