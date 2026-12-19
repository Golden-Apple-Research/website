---
description: >-
  Fully managed compute clusters for multi-node training and AI inference.
  Review configuration and operations guidance for Runpod Clusters.
---

# Overview

Instant Clusters provide fully managed multi-node compute with high-performance networking for distributed workloads. Deploy jobs or large-scale without managing infrastructure, networking, or cluster configuration.

* **Scale beyond single machines**: Train models too large for one GPU, or accelerate training across multiple nodes.
* **High-speed networking**: 1600-3200 Gbps between nodes for efficient gradient synchronization and data movement.
* **Zero configuration**: Pre-configured static IPs, environment variables, and framework support.
* **On-demand**: Deploy in minutes, pay only for what you use.

## Get started <a href="#get-started" id="get-started"></a>

To run Ray workloads across multiple nodes, follow the [Ray Clusters quickstart](deploy-your-first-ray-cluster.md).

## Deploy a Slurm cluster <a href="#r_4mimndq6lkn4t9" id="r_4mimndq6lkn4t9"></a>

Managed Slurm for HPC workloads.

## PyTorch distributed training <a href="#r_8mimndq6lkn4t9" id="r_8mimndq6lkn4t9"></a>

Multi-node PyTorch for deep learning.

## Axolotl fine-tuning <a href="#r_cmimndq6lkn4t9" id="r_cmimndq6lkn4t9"></a>

Fine-tune LLMs across multiple GPUs.

## Deploy a Ray Cluster <a href="#r_gmimndq6lkn4t9" id="r_gmimndq6lkn4t9"></a>

Managed Ray for distributed GPU workloads.

## How it works <a href="#how-it-works" id="how-it-works"></a>

Runpod provisions multiple GPU nodes in the same connected with high-speed networking. One node is designated primary (`NODE_RANK=0`), and all nodes receive pre-configured environment variables for distributed communication. The high-speed interfaces (`ens1`-`ens8`) handle inter-node communication for , , and . The `eth0` interface on the primary node handles external traffic. See the [configuration reference](configuration-reference.md) for environment variables and network details.

## Supported hardware <a href="#supported-hardware" id="supported-hardware"></a>

| GPU  | Network speed | Nodes                  |
| ---- | ------------- | ---------------------- |
| B200 | 3200 Gbps     | 2-8 nodes (16-64 GPUs) |
| H200 | 3200 Gbps     | 2-8 nodes (16-64 GPUs) |
| H100 | 3200 Gbps     | 2-8 nodes (16-64 GPUs) |
| A100 | 1600 Gbps     | 2-8 nodes (16-64 GPUs) |

For clusters larger than 8 nodes (up to 512 GPUs), <a href="https://ecykq.share.hsforms.com/2MZdZATC3Rb62Dgci7knjbA" target="_blank">contact our sales team</a>.

## Pricing <a href="#pricing" id="pricing"></a>

Pricing is based on GPU type and number of nodes. See <a href="https://www.runpod.io/pricing" target="_blank">Instant Clusters pricing</a> for current rates. Custom pricing is available for enterprise workloads. <a href="https://ecykq.share.hsforms.com/2MZdZATC3Rb62Dgci7knjbA" target="_blank">Contact our sales team</a> for details.

{% hint style="info" %}
Instant Clusters require the $250 [usage tier](https://docs.runpod.io/accounts-billing/usage-tiers) or higher. The $250 usage tier allows up to 2 nodes per cluster and the $750 usage tier allows up to 6. All accounts also have a default spending limit. To deploy larger clusters, contact <a href="mailto:help@runpod.io" target="_blank">help@runpod.io</a>.
{% endhint %}

Last modified on December 9, 2026<a href="https://github.com/runpod/docs/edit/main/instant-clusters.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/instant-clusters" target="_blank">Raise issue</a>
