---
description: >-
  Storage options for Serverless workers: container disks, network volumes,
  global volumes, and S3-compatible storage.
---

# Storage options

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Storage options

> Storage options for Serverless workers: container disks, network volumes, global volumes, and S3-compatible storage.

### Storage types

#### Container disk

Temporary storage that exists only while a worker is running. Data is lost when the worker stops or scales down. Fast read/write speeds since storage is locally attached. Cost is included in the worker's running cost.

All data saved by a worker's [handler function](overview-5.md) is stored in the container disk by default. To persist data beyond the current worker session, use one of the following:

* A network volume.
* A global volume.
* S3-compatible storage.

#### Network volume

Persistent storage that can be attached to multiple workers. Ideal for sharing datasets, storing large models, and preserving data beyond individual worker sessions. Available in Standard and [High-Performance](https://docs.runpod.io/storage/high-performance-storage) tiers.

See [Network volumes for Serverless](https://docs.runpod.io/storage/network-volumes#network-volumes-for-serverless).

#### Global volume

Persistent storage that isn't tied to a data center, so attaching one doesn't restrict where your workers run. Best for model weights and other files that workers mostly read. Your first 100 GB of storage is free, and read and write requests are billed separately.

See [Global volumes for Serverless](https://docs.runpod.io/storage/globalvolume/globalvolume-serverless).

#### S3-compatible storage

Connect to external object storage (AWS S3, MinIO, Backblaze B2, DigitalOcean Spaces, etc.) using your own credentials. Useful for large files exceeding API payload limits. Storage exists outside Runpod infrastructure with billing based on your provider.

See [S3-compatible storage](send-api-requests.md#s3-compatible-storage).

### Comparison

| Feature         | Container disk           | Network volume                    | Global volume                                                                                                                    | S3-compatible storage        |
| --------------- | ------------------------ | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| **Persistence** | Temporary (lost on stop) | Permanent                         | Permanent                                                                                                                        | Permanent (external)         |
| **Sharing**     | Not shareable            | Multi-worker                      | Multi-worker, any data center                                                                                                    | Via S3 credentials           |
| **Speed**       | Fastest (local)          | Fast (networked NVMe)             | Optimized for reads                                                                                                              | Varies by provider           |
| **Cost**        | Included in worker cost  | $0.05-$0.07/GB/month              | First 100 GB free, then $0.09/GB/month, plus [request costs](https://docs.runpod.io/storage/globalvolume/overview#request-costs) | Varies by provider           |
| **Best for**    | Temporary processing     | Fast writes, multi-worker sharing | Model weights, read-heavy shared files                                                                                           | Large files, external access |
| **Data center** | Follows worker           | Pins endpoint to one region       | Any supported data center                                                                                                        | External                     |

### Behavior notes

* **Data isolation**: Workers don't share data unless you attach a network volume or a global volume.
* **Mount path**: Network volumes and global volumes mount at `/runpod-volume`. An endpoint can attach network volumes or one global volume, not both.
* **Caching**: Docker images cache locally on container disk, but loading large models into GPU memory still impacts cold start times. See [Reducing worker startup times](endpoint-settings.md#reducing-worker-startup-times).
* **Location constraints**: Network volumes constrain deployments to the volume's data center, which may impact GPU availability. Global volumes don't have this constraint.
