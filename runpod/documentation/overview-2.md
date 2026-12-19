---
description: >-
  Get on-demand access to powerful computing resources. Review setup,
  configuration, storage, networking, and operations guidance for Runpod Pods.
---

# Overview

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Overview

> Get on-demand access to powerful computing resources. Review setup, configuration, storage, networking, and operations guidance for Runpod Pods.

Pods provide instant access to powerful GPU and CPU resources for AI training (The initial phase of AI model development, in which a model analyzes a dataset to learn patterns and relationships.), fine-tuning (The process of adapting a pre-trained model to a specific task using a smaller, specialized dataset.), rendering, and other compute-intensive workloads. You have full control over your computing environment, allowing you to customize software, storage, and networking to match your exact requirements.

### Get started

> \[card] [Quickstart](https://docs.runpod.io/get-started)
>
> Create an account and deploy your first Pod.

> \[card] [Choose a Pod](choose-a-pod.md)
>
> Select the right GPU type and configuration for your workload.

> \[card] [Connect to your Pod](connection-options.md)
>
> Access your Pod via SSH, JupyterLab, or VS Code.

### Concepts

#### [Templates](overview-3.md)

Pre-configured [Docker image](https://docs.runpod.io/tutorials/introduction/containers#what-are-images) setups that let you quickly spin up Pods without manual environment configuration. Instead of installing PyTorch, configuring JupyterLab, and setting up all dependencies yourself, you can select an official Runpod PyTorch template and have everything ready to go instantly.

#### [Storage](storage-options.md)

Pods offer three types of storage: container disk (Temporary storage that exists only while a Pod is running, and is completely lost when the Pod is stopped or deleted.) for temporary files, volume disk (Persistent storage that remains available for the duration of the Pod's lease. It functions like a dedicated hard drive, allowing you to store data that needs to be retained even if the Pod is stopped or rebooted. Mounted at /workspace by default.) for persistent storage throughout the Pod's lease, and optional network volume (Persistent storage that exists independently of your other compute resources. Can be attached to multiple Pods or Serverless endpoints to share data between machines.)s for permanent storage that can be transferred between Pods.

#### [Connection](connection-options.md)

Once deployed, you can connect to your Pod through SSH for command-line access, web proxy for [exposed web services](expose-ports.md), JupyterLab for data science workflows, or [VS Code/Cursor](connect-to-a-pod-with-vscode-or-cursor.md) for local IDE integration.

### Deployment options

You can deploy Pods in several ways:

* [From a template](overview-3.md): Pre-configured environments for quick setup of common workflows.
* **Custom containers**: Pull from any compatible container registry such as Docker Hub, GitHub Container Registry, or Amazon ECR. Learn more about [creating your own container images](https://docs.runpod.io/tutorials/introduction/containers/create-dockerfiles).
* [From Serverless repos](https://docs.runpod.io/hub/overview#deploy-as-a-pod): Deploy any Serverless (A cloud computing platform that allows you to deploy AI/ML applications without provisioning or managing servers.)-compatible repository from the Runpod Hub (A repository for discovering, deploying, and sharing preconfigured AI projects optimized for Runpod.) directly as a Pod.

### Pod types

Runpod offers two cloud options:

* **Secure Cloud:** Operates in T3/T4 data centers, providing high reliability and security for enterprise and production workloads.
* **Community Cloud:** Connects individual compute providers to users through a vetted, secure peer-to-peer system, with competitive pricing options.

### Pricing

Pods are billed by the second with no fees for ingress/egress. See [Pod pricing](pricing-1.md) for details.

### Limitations

* **Docker Compose is not supported:** Runpod runs Docker for you, so you cannot spin up your own Docker instance or use Docker Compose on Pods.
* **UDP connections are not supported:** Pods only support TCP and HTTP connections.
* **Windows is not supported:** Pods do not currently support Windows.

### Tutorials

> \[card] [Run Ollama on a Pod](https://docs.runpod.io/tutorials/pods/run-ollama)
>
> Run LLM inference with HTTP API access.

> \[card] [Build Docker images with Bazel](https://docs.runpod.io/tutorials/pods/build-docker-images)
>
> Emulate a Docker-in-Docker workflow.

> \[card] [Create a custom template](build-a-custom-pod-template.md)
>
> Build your own reusable Pod template.
