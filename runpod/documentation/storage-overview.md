---
description: >-
  Compare Runpod network volumes and global volumes, and learn how to attach
  persistent storage to Pods, Serverless endpoints, and Runpod SDK apps.
---

# Storage overview

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Storage overview

> Compare Runpod network volumes and global volumes, and learn how to attach persistent storage to Pods, Serverless endpoints, and Runpod SDK apps.

Runpod offers persistent storage that exists independently of your compute resources. Data on a persistent volume stays available after a Pod stops or a Serverless worker shuts down, and you can attach the same volume to multiple resources.

Pods and Serverless workers also include temporary disks that are tied to the resource's lifecycle. To learn about those, see [Pod storage options](https://docs.runpod.io/pods/storage/types) and [Serverless storage](https://docs.runpod.io/serverless/storage/overview).

### Storage options

* [**Network volumes**](network-volumes.md): Persistent storage located in a single data center. Network volumes are available in a standard tier and a [high-performance tier](high-performance-storage.md) that provides up to 3x the throughput and 4x the IOPS.
* [**Global volumes**](overview-10.md): Persistent storage that's available across data centers, so you can access the same files from compute in any supported region. Your first 100 GB of storage is free.
* [**S3-compatible API**](s3-compatible-api.md): Manage files on your network volumes using standard S3 tools, without starting a Pod or worker.

### Compare network and global volumes

|                 | Network volume                                                                         | Global volume                                                                                                                                                              |
| --------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Location**    | One data center. Compute that mounts it runs in that data center.                      | Not tied to a data center. Compute in any supported data center can mount it.                                                                                              |
| **Best for**    | Workloads that need fast, frequent writes, such as training with frequent checkpoints. | Data that many Pods or workers read, such as model weights. You can also write to them, including large files such as checkpoints, but writes can be slower.               |
| **Consistency** | Changes are visible right away.                                                        | Eventually consistent. Changes made after a worker starts may not be visible immediately.                                                                                  |
| **File system** | Full file system behavior.                                                             | Object-backed. No file locking, atomic rename, hard links, or permission bits.                                                                                             |
| **Compute**     | GPU and CPU.                                                                           | GPU Pods, and GPU and CPU Serverless endpoints.                                                                                                                            |
| **Capacity**    | You set the size and can increase it later.                                            | Grows automatically with your data.                                                                                                                                        |
| **Pricing**     | Billed per GB per month. See [Network volumes](network-volumes.md).                    | First 100 GB of storage free per account, then billed per GB per month. Read and write requests are billed separately. See [Global volumes](overview-10.md#storage-costs). |

### Choose a storage option

* Start with a **global volume** for model weights, datasets, and other files you mostly read. Your first 100 GB of storage is free, and compute in any supported data center can mount it, so you don't have to copy files between regions.
* Use a **network volume** when your workload runs in one data center and needs fast, frequent writes or full file system behavior, such as training with frequent checkpoints or installing a Python environment on the volume.
* Use the **S3-compatible API** when you want to upload or download files on a network volume from your local machine or a CI pipeline.

### Where volumes mount

| Compute                  | Mount path                                                                                                                                                                                                                                      | Limits                                                                                   |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| **Pods**                 | Network volumes mount at `/workspace` by default, and the console mounts each additional one at a numbered path such as `/workspace-2`. Global volumes mount at `/workspace`, or at `/workspace-global` when a network volume is also attached. | Up to four network volumes, all in the Pod's data center, and one global volume per Pod. |
| **Serverless endpoints** | Both volume types mount at `/runpod-volume`.                                                                                                                                                                                                    | An endpoint can attach network volumes or one global volume, not both.                   |
| **Runpod SDK apps**      | Set with the `mounts` parameter. Queue and API resources mount one volume at `/runpod-volume`.                                                                                                                                                  | Tasks can mount one network volume and one global volume at different paths.             |

### Next steps

* [Create a network volume](network-volumes.md).
* [Get started with global volumes](overview-10.md).
* [Transfer files with the S3-compatible API](s3-compatible-api.md).
