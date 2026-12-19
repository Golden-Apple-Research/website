---
description: >-
  What to do when your Pod machine has zero GPUs. Review setup, configuration,
  storage, networking, and operations guidance for Runpod Pods.
---

# Zero GPU Pods on restart

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Zero GPU Pods on restart

> What to do when your Pod machine has zero GPUs. Review setup, configuration, storage, networking, and operations guidance for Runpod Pods.

When you restart a stopped Pod, you might see a message telling you that there are "Zero GPU Pods." This is because there are no GPUs available on the machine (The physical server hardware within a data center that hosts your compute resources.) where your Pod was running.

### Why does this happen?

When you deploy a Pod, it's assigned to a GPU on a specific physical machine. This creates a link between your Pod and that particular piece of hardware. As long as your Pod is running, that GPU is exclusively reserved for you. When you stop your Pod, you release that specific GPU, allowing other users to rent it. Your Pod's [volume storage](storage-options.md) remains on the physical machine, but the GPU slot becomes available.

If another user rents that GPU while your Pod is stopped, the GPU will be occupied when you try to restart. Because your Pod is still tied to that original machine, it cannot start with a GPU.

When this happens, Runpod gives you the option to start the Pod with zero GPUs. This is primarily a data recovery feature, allowing you to access your Pod's volume disk without access to the GPU.

### What are my options?

If you encounter this situation, you have four choices:

1. **Start with zero GPUs for data access**: Click **Start** and choose **CPU Only** in the GPU count selector to start the Pod without a GPU and access its local storage. With the GraphQL API, use `mutation { podResumeZeroGpu(input: { podId: "YOUR_POD_ID" }) { id desiredStatus } }`. The REST API's `start` action can't do this: it returns an error when the machine's GPU is taken. This is useful for retrieving files, but the Pod will have limited CPU resources and is not suitable for compute tasks. You should use this option to back up or transfer your data before terminating the Pod.
2. **Wait and retry**: You can wait and try to restart the Pod again later. The GPU may become available if the other user stops their Pod, but there is no guarantee of when that will happen.
3. **Migrate the Pod**: Let Runpod create a new Pod on a machine with a free GPU and copy your volume disk (`/workspace`) to it. See [Pod migration](pod-migration.md).
4. **Terminate and redeploy**: If you need a GPU immediately and don't need the data on the volume disk, terminate the current Pod and deploy a new one with the same configuration. The new Pod will be scheduled on any machine in the Runpod network with an available GPU of your chosen type.

### How do I prevent this?

The most effective way to avoid this issue is to use [**network volumes**](https://docs.runpod.io/storage/network-volumes).

Network volumes decouple your data from a specific physical machine. Your `/workspace` data is stored on a separate, persistent volume that can be attached to any Pod. If you need to terminate a Pod, you can simply deploy a new one and attach the same network volume, giving you immediate access to your data on a new machine with an available GPU.
