---
description: >-
  Compare Runpod Pods, Serverless, Clusters, Model APIs, and storage options to
  choose the right infrastructure for your AI workload.
---

# Runpod product overview

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Runpod product overview

> Compare Runpod Pods, Serverless, Clusters, Model APIs, and storage options to choose the right infrastructure for your AI workload.

Runpod offers cloud computing resources for AI and machine learning workloads. You can choose from instant GPUs for development, auto-scaling Serverless (A cloud computing platform that allows you to deploy AI/ML applications without provisioning or managing servers.) computing, pre-deployed AI models, or multi-node clusters for distributed training.

### [Serverless](https://docs.runpod.io/serverless/overview)

Serverless provides pay-per-second computing with automatic scaling for production AI workloads. You pay only while workers run, and workers scale down to zero when there are no requests, making Serverless ideal for variable workloads and cost-efficient production deployments.

### [Pods](https://docs.runpod.io/pods/overview)

Pods (Dedicated GPU or CPU instances for containerized AI/ML workloads.) give you dedicated GPU or CPU instances for containerized workloads. Pods are billed by the second and stay available as long as you keep them running, making them perfect for development, training, and workloads that need continuous access.

### [Model APIs](https://docs.runpod.io/model-apis/overview)

Model API (A Runpod-managed endpoint providing instant access to state-of-the-art AI models through simple API calls.)s provide instant API access to pre-deployed AI models for image, video, and text generation without any setup. You only pay for what you generate, making it easy to integrate AI into your applications without managing infrastructure. Browse all available models in the [model reference](https://docs.runpod.io/model-apis/reference).

### [Instant Clusters](https://docs.runpod.io/instant-clusters)

Instant Cluster (A managed compute cluster with high-speed networking for multi-node distributed workloads like training large AI models.)s deliver fully managed multi-node compute clusters for large-scale distributed workloads. With high-speed networking between nodes, you can run multi-node training, fine-tune large language models, and handle other tasks that require multiple GPUs working in parallel.

### Choosing the right option

Choose **Serverless** when you need auto-scaling for inference workloads with variable traffic. Pay-per-second billing minimizes costs, and automatic worker management handles unpredictable workloads and API services efficiently.

Choose **Pods** when you need full control for development and experimentation. They work best for training models, iterative development, and custom workflows that require persistent storage and long-running processes.

Choose **Model APIs** when you want to quickly integrate AI capabilities without managing infrastructure. They're ideal for prototyping and production applications that use popular AI models with simple pay-per-use pricing.

Choose **Instant Clusters** when your workload requires multiple GPUs across multiple nodes. They provide the infrastructure for training or fine-tuning large language models and other distributed computing tasks with high-speed networking.

You can combine these products as well. For example, use Pods for development and experimentation, Serverless for production inference, and Instant Clusters for large-scale training runs.
