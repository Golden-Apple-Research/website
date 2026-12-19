---
description: >-
  Key concepts and terminology for understanding Runpod’s platform and products.
  Review setup steps and core concepts for building on Runpod.
---

# Concepts

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Concepts

> Key concepts and terminology for understanding Runpod's platform and products. Review setup steps and core concepts for building on Runpod.

### [Runpod console](https://console.runpod.io/)

The web interface for managing your compute resources, account, teams, and billing.

### [Serverless](https://docs.runpod.io/serverless/overview)

A pay-as-you-go compute solution designed for dynamic autoscaling in production AI/ML apps.

### [Runpod SDK](https://docs.runpod.io/sdk/overview)

The `runpod` Python package, the single SDK for building on Runpod. Define GPU functions with decorators such as `@app.queue`, `@app.task`, and `@app.api` on a `runpod.App`, deploy them as apps, call existing Serverless endpoints, build Serverless workers, and manage Pods and other resources. It includes the `rp` command-line interface.

### [Flash](https://docs.runpod.io/flash/overview)

The decorator-based framework that is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). The standalone `runpod-flash` package gets no fixes or updates after October 29, 2026. For new projects, use the Runpod SDK; to move existing code, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).

### [Pod](https://docs.runpod.io/pods/overview)

A dedicated GPU or CPU instance for containerized AI/ML workloads, such as training models, running inference, or other compute-intensive tasks.

### [Model API](https://docs.runpod.io/model-apis/overview)

An AI model API hosted by Runpod that you can access directly without deploying your own infrastructure.

### [Instant Cluster](https://docs.runpod.io/instant-clusters)

A managed compute cluster with high-speed networking for multi-node distributed workloads like training large AI models.

### [Network volume](https://docs.runpod.io/storage/network-volumes)

Persistent storage that exists independently of your other compute resources and can be attached to multiple Pods or Serverless endpoints to share data between machines. Available in standard and [high-performance](https://docs.runpod.io/storage/high-performance-storage) tiers.

### [S3-compatible API](https://docs.runpod.io/storage/s3-api)

A storage interface compatible with Amazon S3 for uploading, downloading, and managing files in your network volumes.

### [Runpod Hub](https://docs.runpod.io/hub/overview)

A repository for discovering, deploying, and sharing preconfigured AI projects optimized for Runpod.

### Container

A Docker-based environment that packages your code, dependencies, and runtime into a portable unit that runs consistently across machines.

### Data center

Physical facilities where Runpod's GPU and CPU hardware is located. Your choice of data center can affect latency, available GPU types, and pricing.

### Machine

The physical server hardware within a data center that hosts your workloads. Each machine contains CPUs, GPUs, memory, and storage.

### Training

The foundational phase of AI development, where a model analyzes a massive dataset to learn patterns and relationships.

### Fine-tuning

The process of adapting a pre-trained model to a specific task using a smaller, specialized dataset.

### Inference

The execution phase where a trained model makes predictions on new data. When you prompt a model and it responds, that's inference.

### Serving

The process of deploying and managing a model for inference. When you deploy a model to a Serverless endpoint, that's serving.
