---
description: >-
  Explore our guides and examples to deploy your AI/ML application on Runpod.
  Review setup and usage guidance in the Runpod documentation.
---

# Welcome to Runpod

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Welcome to Runpod

> Explore our guides and examples to deploy your AI/ML application on Runpod. Review setup and usage guidance in the Runpod documentation.

Runpod is a cloud computing platform built for AI, machine learning, and general compute needs. Whether you're training (The initial phase of AI model development, in which a model analyzes a dataset to learn patterns and relationships.) or fine-tuning (The process of adapting a pre-trained model to a specific task using a smaller, specialized dataset.) AI models, or deploying cloud-based applications for inference (The execution phase where a trained model makes predictions on new data. When you prompt a model and it responds, that's inference.), Runpod provides scalable, high-performance GPU and CPU resources to power your workloads.

### Access GPUs instantly

> \[card] [Quickstart](https://docs.runpod.io/get-started)
>
> Create an account, deploy your first GPU Pod, and use it to execute code.

> \[card] [Manage credentials](https://docs.runpod.io/get-started/credentials)
>
> Create API keys, SSH keys, and other credentials.

> \[card] [Concepts](https://docs.runpod.io/get-started/concepts)
>
> Learn about the key concepts and terminology for the Runpod platform.

> \[card] [Flash](https://docs.runpod.io/flash/overview)
>
> Run Python functions on remote GPUs directly from your local terminal.

> \[card] [Serverless](https://docs.runpod.io/serverless/overview)
>
> Pay-per-second computing with automatic scaling for production AI/ML apps.

> \[card] [Pods](https://docs.runpod.io/pods/overview)
>
> Dedicated GPU or CPU instances for containerized AI/ML workloads.

### Use our model endpoints

Runpod offers [Model APIs](https://docs.runpod.io/model-apis/overview) for instant API access to pre-deployed AI models for image, video, audio, and text generation. No deployment or infrastructure required—just [create an API key](https://docs.runpod.io/get-started/credentials#api-keys) and make a request:

```python
import requests

response = requests.post(
    "https://api.runpod.ai/v2/black-forest-labs-flux-1-schnell/runsync",
    headers={
        "Authorization": "Bearer YOUR_API_KEY", # Replace YOUR_API_KEY with your actual API key
        "Content-Type": "application/json"
    },
    json={
        "input": {
            "prompt": "A beautiful sunset over mountains", # Customize your prompt
            "width": 1024,
            "height": 1024
        }
    }
)

result = response.json()
print(result["output"]["image_url"])
```

```bash
# Replace YOUR_API_KEY with your actual API key
curl -X POST "https://api.runpod.ai/v2/black-forest-labs-flux-1-schnell/runsync" \
    -H "Authorization: Bearer YOUR_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
    "input": {
        "prompt": "A beautiful sunset over mountains",
        "width": 1024,
        "height": 1024
    }
    }'
```

For a list of available models, see the [model reference](https://docs.runpod.io/model-apis/reference).

### Guides and examples

> \[card] [Generate images with ComfyUI](https://docs.runpod.io/tutorials/pods/comfyui)
>
> Deploy a dedicated GPU with ComfyUI pre-installed and start generating images.

> \[card] [Generate images at scale](https://docs.runpod.io/tutorials/serverless/comfyui)
>
> Build a ComfyUI worker and deploy it as a Serverless endpoint.

> \[card] [Generate images with Flash scripts](https://docs.runpod.io/tutorials/flash/image-generation-with-sdxl)
>
> Use a hybrid local/remote script to generate images with SDXL.

> \[card] [Text-to-video pipeline](https://docs.runpod.io/tutorials/model-apis/text-to-video-pipeline)
>
> Create a multi-model pipeline for video generation.

> \[card] [Build a load balancing API](https://docs.runpod.io/tutorials/flash/build-rest-api-with-load-balancer)
>
> Create a REST API with automatic load balancing using Flash.

> \[card] [Deploy vLLM for text generation](https://docs.runpod.io/serverless/vllm/get-started)
>
> Deploy a large language model in minutes using vLLM on Serverless.

### High-performance clusters

Create a multi-node [Instant Cluster](https://docs.runpod.io/instant-clusters) for fully managed distributed GPU computing with high-speed networking between nodes.

> \[card] [Overview](https://docs.runpod.io/instant-clusters)
>
> Learn how Instant Clusters work and when to use them.

> \[card] [Deploy a Slurm cluster](https://docs.runpod.io/instant-clusters/slurm-clusters)
>
> Set up managed Slurm for HPC workloads.

> \[card] [Deploy a PyTorch cluster](https://docs.runpod.io/instant-clusters/pytorch)
>
> Run distributed PyTorch training across multiple nodes.

### Support

> \[card] [Contact](https://contact.runpod.io/)
>
> Submit a support request using our contact page.

> \[card] [Status page](https://uptime.runpod.io/)
>
> Check the status of Runpod services and infrastructure.

> \[card] [Discord](https://discord.com/invite/cUpRmau42V)
>
> Join the Runpod community on Discord.
