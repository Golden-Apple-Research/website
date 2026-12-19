---
description: >-
  Understand how Runpod handles planned and unplanned maintenance and how to
  protect your data. See setup and usage details for Runpod Pods.
---

# Maintenance, outages, and data safety

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Maintenance, outages, and data safety

> Understand how Runpod handles planned and unplanned maintenance and how to protect your data. See setup and usage details for Runpod Pods.

> Learn what to expect during planned and unplanned maintenance events, and how to keep your data safe.

Runpod operates on shared infrastructure. Like any cloud platform, maintenance and unexpected outages can occur. This page explains how these situations are handled and what you can do to protect your work.

### Planned maintenance

When scheduled maintenance is required on a machine hosting your pod, Runpod notifies you in advance. Notifications are sent via email before the maintenance window begins so you have time to save your work, back up data, or migrate to another pod.

During a maintenance window, Runpod does not charge you for the time your pod is unavailable. If you cannot wait for maintenance to complete, you can deploy another resource in the meantime.

If you have questions about a maintenance window or believe your pod was impacted, [contact Runpod Support](https://www.runpod.io/contact).

### Unplanned outages

Hardware failures and sudden crashes can happen without warning. In these cases:

* Runpod may only be able to notify you **after** the outage has begun, not before.
* You will be notified as soon as the issue is identified.

If you believe your workload was impacted by an unplanned outage, [contact Runpod Support](https://www.runpod.io/contact) with your pod ID to understand the impact, timeline, and current status of the incident.

### Data safety

Pods use temporary container storage by default. If your pod is interrupted, restarted, stopped, or terminated, any data that is only stored on container storage will be lost. To protect your work, always store important data on a network volume or an external backup.

#### Use a network volume

Attach a [network volume](https://docs.runpod.io/storage/network-volumes) to your pod to persist data across restarts and pod deletions. This is the most reliable way to ensure your data survives unexpected outages.

#### Set up checkpointing

For long-running jobs, implement checkpointing to save progress periodically (every hour to every few hours depending on job length). This limits the amount of work lost if a pod restarts unexpectedly.

Most machine learning frameworks include built-in checkpointing support. See your framework's documentation to get started:

* PyTorch: [Saving and Loading Models](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html).
* Hugging Face Transformers: [Checkpointing with Trainer](https://huggingface.co/docs/transformers/main_classes/trainer).
* Hugging Face Accelerate: [Checkpointing guide](https://huggingface.co/docs/accelerate/usage_guides/checkpoint).
* PyTorch Lightning: [Checkpointing](https://lightning.ai/docs/pytorch/stable/common/checkpointing).

#### Maintain backups

The industry standard for data protection is the **3-2-1 rule**:

* **3** copies of your data
* **2** different storage types (for example, a network volume and an external object store)
* **1** copy stored offsite or in a separate location

Use runpodctl or cloud syncs to automate backups. Runpod cannot guarantee recovery of data stored only on ephemeral container disk.

> \[card] [Network volumes](https://docs.runpod.io/storage/network-volumes)
>
> Set up persistent, portable storage that survives pod restarts and deletions.

> \[card] [Storage options](storage-options.md)
>
> Compare container disk, volume disk, and network volume storage types.
