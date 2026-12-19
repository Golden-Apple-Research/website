---
description: >-
  Select the right Pod by evaluating your resource requirements. Review setup,
  configuration, and operations guidance for Runpod Pods.
---

# Choose a Pod

Selecting the right Pod configuration maximizes performance and cost efficiency for your workload. This guide helps you match your requirements to the right GPU, VRAM, and storage configuration.

## Quick selection by workload <a href="#quick-selection-by-workload" id="quick-selection-by-workload"></a>

Start by identifying your primary workload type:

| Workload                           | Recommended GPU tier                        | Minimum VRAM | Notes                                |
| ---------------------------------- | ------------------------------------------- | ------------ | ------------------------------------ |
| **LLM inference** (7B–13B params)  | Mid-range (RTX 4090, L4, PRO 6000 MIG 24GB) | 24 GB        | Sufficient for most quantized models |
| **LLM inference** (30B–70B params) | High-end (A100, H100, PRO 6000 MIG 48GB)    | 48–80 GB     | May require multi-GPU setup          |
| **LLM training/fine-tuning**       | High-end (A100, H100)                       | 40–80 GB     | Memory bandwidth critical            |
| **Image generation** (SDXL, Flux)  | Mid-range (RTX 4090, L4, PRO 6000 MIG 24GB) | 16–24 GB     | Benefits from fast inference         |
| **Computer vision**                | Entry to mid-range                          | 8–16 GB      | Depends on model and batch size      |
| **3D rendering**                   | Mid-range with RT cores                     | 16–24 GB     | RT cores accelerate ray tracing      |
| **Data processing**                | CPU-focused or entry GPU                    | 8 GB+        | Prioritize CPU cores and RAM         |

For a full list of available GPUs and their specifications, see [GPU types](https://docs.runpod.io/references/gpu-types).

{% hint style="info" %}
RTX PRO 6000 Multi-Instance GPU (MIG) slices are partitioned GPU instances with dedicated memory and compute. Available on Secure Cloud only. All MIG slices use Blackwell architecture. Verify your CUDA version and framework versions support Blackwell before deploying.
{% endhint %}

## Estimate VRAM requirements <a href="#estimate-vram-requirements" id="estimate-vram-requirements"></a>

VRAM is the most common bottleneck. Use these guidelines: **For LLMs:** Allocate approximately **2 GB of VRAM per billion parameters**. For example:

* 7B model → \~14 GB VRAM
* 13B model → \~26 GB VRAM
* 70B model → \~140 GB VRAM (requires multi-GPU)

{% hint style="success" %}
Quantization reduces VRAM requirements significantly. A 4-bit quantized 70B model can run on \~35 GB VRAM.
{% endhint %}

**For image models:** SDXL requires \~8 GB minimum, but 16–24 GB provides headroom for larger batch sizes and LoRA training.

### Resource calculators <a href="#resource-calculators" id="resource-calculators"></a>

Use these tools to estimate your specific requirements:

* <a href="https://huggingface.co/spaces/hf-accelerate/model-memory-usage" target="_blank">Hugging Face Model Memory Calculator</a>: Memory estimates for transformer models
* <a href="https://huggingface.co/spaces/Vokturz/can-it-run-llm" target="_blank">Can it run LLM?</a>: Check if hardware can run specific language models
* <a href="https://vram.asmirnov.xyz/" target="_blank">VRAM Estimator</a>: GPU memory requirement approximations

## Storage configuration <a href="#storage-configuration" id="storage-configuration"></a>

Choose storage based on your data persistence needs:

| Storage type       | Persists after stop? | Persists after delete? | Best for                                   |
| ------------------ | -------------------- | ---------------------- | ------------------------------------------ |
| **Container disk** | No                   | No                     | OS, temporary files                        |
| **Volume disk**    | Yes                  | No                     | Working files, checkpoints                 |
| **Network volume** | Yes                  | Yes                    | Datasets, model weights, long-term storage |

For data-intensive workloads, ensure sufficient volume disk or network volume capacity for your datasets, model weights, and output files.

## Optimize for cost <a href="#optimize-for-cost" id="optimize-for-cost"></a>

Right-size your resources. Start with the minimum viable configuration, then scale up based on actual usage. Development and testing often need less power than production.

## Secure Cloud vs Community Cloud <a href="#secure-cloud-vs-community-cloud" id="secure-cloud-vs-community-cloud"></a>

|                    | Secure Cloud               | Community Cloud          |
| ------------------ | -------------------------- | ------------------------ |
| **Infrastructure** | T3/T4 data centers         | Peer-to-peer providers   |
| **Reliability**    | High redundancy            | Variable                 |
| **Best for**       | Production, sensitive data | Cost-sensitive workloads |
| **Pricing**        | Standard                   | Competitive              |

{% hint style="info" %}
Runpod is no longer accepting new hosts for Community Cloud. Existing Community Cloud resources remain available.
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

## Deploy a Pod <a href="#r_76imndq6lkn4t9" id="r_76imndq6lkn4t9"></a>

Create your first Pod with your chosen configuration.

## GPU types reference <a href="#r_b6imndq6lkn4t9" id="r_b6imndq6lkn4t9"></a>

Compare all available GPUs and specifications.

## Storage options <a href="#r_f6imndq6lkn4t9" id="r_f6imndq6lkn4t9"></a>

Learn more about storage types and pricing.

## Manage Pods <a href="#r_j6imndq6lkn4t9" id="r_j6imndq6lkn4t9"></a>

Learn how to create, start, stop, and delete Pods.Last modified on October 23, 2026<a href="https://github.com/runpod/docs/edit/main/pods/choose-a-pod.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/choose-a-pod" target="_blank">Raise issue</a>
