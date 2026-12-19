---
description: >-
  Learn how Unsloth Dynamic NVFP4 enables fast, accurate 4-bit inference on
  NVIDIA Blackwell GPUs.
---

# 🦥Run Unsloth Dynamic NVFP4 Guide

Unsloth Dynamic NVFP4 is a quantized model format that runs on NVIDIA Blackwell GPUs and is designed for faster, more accurate 4-bit inference. It combines NVIDIA’s native NVFP4 precision with [Unsloth Dynamic 2.0](./) quantization to preserve model accuracy while reducing VRAM usage and increasing speed. This guide explains FP4 quantization, compares NVFP4 with other formats, and shows how to run models like [Qwen3.8](https://unsloth.ai/docs/models/qwen3.8), [Gemma 4](https://unsloth.ai/docs/models/gemma-4) and [Qwen3.6](https://unsloth.ai/docs/models/qwen3.6) locally using vLLM or SGLang on RTX 5050-5090, B200, RTX PRO 6000 and more GPUs.

Dynamic NVFP4 works by selecting important layers to remain in FP8 (W8A8) or BF16 and the rest in W4A4 (not W4A16) instead of forcing every layer into FP4. This allows up to **2.5x faster inference** since W4A4 leverages Blackwell GPU's FP4 tensor cores. For all quants, we also provide FP8 KV cache calibration allowing for **2x longer context lengths**.

{% hint style="success" %}
**Aug 14:** [**Qwen3.8-27B**](https://unsloth.ai/docs/models/qwen3.8) **is out now along with our NVFP4 quant.**

**All** [**Gemma 4**](run-unsloth-dynamic-nvfp4-guide.md#gemma-4) **models are now available as Unsloth Dynamic NVFP4 quants:** E2B, E4B, 12B Unified, 26B-A4B MoE, and 31B Dense.

Explore the <a href="https://huggingface.co/collections/unsloth/nvfp4" target="_blank">Unsloth Dynamic NVFP4 Collection</a> for all our model uploads.
{% endhint %}

### Float4 vs other precisions <a href="#float4-vs-other-precisions" id="float4-vs-other-precisions"></a>

The trick for **faster GPUs is to lower the numerical precision of matrix multiplications**. The number of transistors needed for the matrix multiplication units is related to the **square of the mantissa**. The mantissa allows for numbers to have how many "fractional" decimals - so the more bits, the more accurate it can represent decimals. For example expressing 0.121332 is possible with more mantissa bits, whilst few mantissa bits will round it to 0.1.

FP32 has 23 mantissa bits, so 23^2+ 8 exponent bits = 537 space is needed. Bfloat16 has 7 mantissa bits, so 7^2 + 8 exponent = 57 space. This means bfloat16 needs around 9x less space than FP32! And when we go to float8 which has 3 mantissa bits so 3^2 + 4 exponent = 13 - this is 41x less space than FP32!

Finally float4 has 1 mantissa bit and 2 exponents so 3 space - a whopping 179x less space than FP32 - this essentially means a **GPU can do around 179x more FP4 matrix multiplication than FP32 multiplication FLOPs in the same space**!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FJQlcQbDGgw5qbkltc7jr%252Funknown.png%3Falt%3Dmedia%26token%3D75d1ec98-3fa5-4b5a-b51a-5577ac5a96ca&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=f8433e19da4d185aea320d3de93e00c2&#x26;sv=3" alt="" height="679" width="897">

### NVFP4 vs MXFP4 <a href="#nvfp4-vs-mxfp4" id="nvfp4-vs-mxfp4"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FRDyKe2OmFRK0tDbrrnMb%252Fimage.png%3Falt%3Dmedia%26token%3Daffd39c0-11e9-458f-982f-181ebc327b82&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b67ca2081399a7ae353c6b1eb95edd64&#x26;sv=3" alt="" height="358" width="833">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fj2COTZX8rNX5un1JeaNU%252Fimage.png%3Falt%3Dmedia%26token%3D9b5749d8-9e0e-4f04-8022-90379e9d544c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1db7d4ee0fca488a12722fe5bd0e5181&#x26;sv=3" alt="" height="303" width="853">

There is another FP4 format called MXFP4 - it's less accurate than NVFP4 due to 2 things:

1. NVFP4 uses a block size of 16 vs 32 for MXFP4 - this allows outliers to be isolated easier and scaling factors are provided for smaller subsets of weights which increases accuracy
2. A E4M3 (FP8) scale is used instead of a E8M0 (powers of 2 scaling) per block. Using a FP8 type block size looks to be much better especially for LLMs.

### Performance Analysis <a href="#performance-analysis" id="performance-analysis"></a>

Our new dynamic NVFP4 Qwen3.6 quants run \~**2.5× faster** than other NVFP4 quants, with **better performance** and comparable file sizes. Run Qwen3.6-27B NVFP4 **2.5x faster** on **24GB VRAM** and Qwen3.6-35B-A3B **1.7x faster** on **32GB VRAM**. We also added **FP8 KV cache calibration** for 2x longer context lengths! NVFP4 requires NVIDIA's Blackwell GPUs like RTX 50X, DGX Spark (see [Unsloth Dynamic NVFP4](run-unsloth-dynamic-nvfp4-guide.md#dgx-spark-with-nvfp4-quants)), B200, B300 GPUs. For older GPUs, our GGUFs work well!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F8zM7cg0Xgo2pAlop1iPW%252F01_qwen36_combined_throughput.png%3Falt%3Dmedia%26token%3D23131a96-4c41-42d7-aa16-5bfb21bb44a3&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=9583bd271a17702a070557a0de23b576&#x26;sv=3" alt="" height="1086" width="2179">

All benchmarks use 1x B200 128 concurrency. Higher concurrency can boost 35B to 17,561 tokens / s. We also just released our new [Qwen3.8](https://unsloth.ai/docs/models/qwen3.8) NVFP4 quants:

* <a href="https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4" target="_blank">Qwen3.8-27B NVFP4</a> (new)

We're also releasing two 35B-A3B NVFP4 versions:

* <a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4-Fast" target="_blank">Qwen3.6-35B-A3B-NVFP4-Fast</a> which is a full W4A4 quant - 1.79x faster
* <a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4" target="_blank">Qwen3.6-35B-A3B-NVFP4</a> which is slightly bigger but more accurate and 1.56x faster

For accuracy benchmarks, we conducted MMLU-Pro, AIME 2025, GPQA for FP8, BF16, NVIDIA's NVFP4 and our NVFP4s - we show our faster quants do similarly on all:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FFhOUUUlRBj3dafGnmvhK%252F03_qwen36_combined_accuracy%287%29.png%3Falt%3Dmedia%26token%3D9178447f-d5ae-4489-9bdc-73b2b7b1631b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=e79034ef21499e1332ea0e9e33ef62bc&#x26;sv=3" alt="" height="1269" width="3937">

Qwen3.8-27B (new)

<a href="https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4" target="_blank">Qwen3.8-27B NVFP4</a> (new)

Qwen3.6-35B-A3BQwen3.6-27B

<a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4" target="_blank">Qwen3.6-35B-A3B-NVFP4</a> (1.56x Faster)

<a href="https://huggingface.co/unsloth/Qwen3.6-27B-NVFP4" target="_blank">Qwen3.6-27B-NVFP4</a> (2.5x Faster)

<a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4-Fast" target="_blank">Qwen3.6-35B-A3B-NVFP4-Fast</a> (1.79x Faster)

**MTP tensors are also built directly into the quants for additional speedups.** Accuracy gains come from improvements to Qwen3.6’s chat template and dataset calibration. We use our previous chat template updates to help improve coding and tool-calling consistency while reducing looping and other reported issues. Our calibration uses a mix of our dataset optimized for coding, tool-calling and chat alongside UltraChat.

For Decode speed (tokens per person), ours is 1.03x faster for 27B and 1.17x and 1.22x faster for 35B.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FR3X2O3iOBhjMS1ekX7zO%252F03_qwen36_combined_decode.png%3Falt%3Dmedia%26token%3Da8b34056-7178-4e0d-851b-9467fa0ba2f6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=065b00e7ee370cdcff91d96d965f1205&#x26;sv=3" alt="" height="1086" width="2146">

### Overview <a href="#overview" id="overview"></a>

Below are the hardware requirements for models which you can use including Gemma 4 and Qwen3.6. Also see the overall speed boost you will achieve:

#### Gemma 4: <a href="#gemma-4" id="gemma-4"></a>

Gemma 4 variantRequired VRAMFaster than BF16

<a href="https://huggingface.co/unsloth/gemma-4-E2B-it-NVFP4" target="_blank">E2B</a>

7 GB

1.12× faster

<a href="https://huggingface.co/unsloth/gemma-4-E4B-it-NVFP4" target="_blank">E4B</a>

9 GB

1.22× faster

<a href="https://huggingface.co/unsloth/gemma-4-12b-it-NVFP4" target="_blank">12B Unified</a>

11 GB

1.26× faster

<a href="https://huggingface.co/unsloth/gemma-4-26B-A4B-it-NVFP4" target="_blank">26B A4B</a>

26 GB

1.41× faster

<a href="https://huggingface.co/unsloth/gemma-4-31B-it-NVFP4" target="_blank">31B</a>

32 GB

1.45× faster

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZw91MhTauyOZGP5HT7bl%252Fimage.png%3Falt%3Dmedia%26token%3Dae0051a9-af39-4ef7-8ed2-9f8c1fff33fc&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=3f62a9bc3d97477caa2558c29a562b84&#x26;sv=3" alt="" height="1218" width="3368">

#### Qwen3.6: <a href="#qwen3.6" id="qwen3.6"></a>

Qwen3.6 variantRequired VRAMFaster than other NVFP4 quants

<a href="https://huggingface.co/unsloth/Qwen3.6-27B-NVFP4" target="_blank">27B</a>

24 GB

2.5× faster

<a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4" target="_blank">35B A3B</a>

32 GB

1.56× faster

<a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4-Fast" target="_blank">35B A3B Fast</a>

32 GB

1.79× faster

### NVFP4 Benchmarks <a href="#nvfp4-benchmarks" id="nvfp4-benchmarks"></a>

NVFP4 runs 4-bit weights and matrix multiplications directly on Blackwell Tensor Cores. Our Qwen3.6 NVFP4 quants use W4A4 so they actually use the FP4 tensor cores, so they decode faster than NVIDIA's which use W4A16. We also dynamically quantize layers to retain accuracy, and we conducted MMLU-Pro, AIME 2025, GPQA for all quants including comparing to FP8 and BF16.

**Qwen3.6-27B NVFP4 Accuracy Benchmarks**

ProviderMMLU-ProGPQAAIME 2025

Unsloth

86.25

86.34

93.12

NVIDIA

85.96

86.87

93.12

FP8

86.11

86.87

93.75

BF16

85.96

88.13

93.33

**Qwen3.6-35B-A3B NVFP4 Accuracy Benchmarks**

ProviderMMLU-ProGPQAAIME 2025

Unsloth

85.85

86.74

92.29

**Unsloth Fast**

85.58

87.75

91.67

NVIDIA

85.60

87.12

91.88

FP8

85.75

86.74

93.12

BF16

85.75

86.36

92.50

We also checked the output length of all benchmarks, and they are comparable, so the new NVFP4 quants do not think for longer which defeats the purpose of quantizing them! (Ie if it's 2x faster, but thinks 2x more, then that's useless)

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FjG1C3y6GVWvnorRfmnIF%252Fqwen36_combined_output_length_reordered_estimated_no_footnote.png%3Falt%3Dmedia%26token%3D2aa2d784-c082-476e-895a-4bea77385956&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=16a31627309316e86fb0763df276ab91&#x26;sv=3" alt="" height="1299" width="4061">

## **Run NVFP4 Tutorials** <a href="#run-nvfp4-tutorials" id="run-nvfp4-tutorials"></a>

To run NVFP4 quants, see below for commands to run Qwen3.6-27B in [vLLM](vllm-deployment-and-inference-guide/) and [SGLang](inference-and-deployment/sglang-deployment-and-inference-guide.md) (you can change model name to `Qwen3.6-35-A3B-NVFP4`).

### **vLLM Tutorial** <a href="#vllm-tutorial" id="vllm-tutorial"></a>

You can run all NVFP4 models in <a href="https://github.com/vllm-project/vllm" target="_blank">vLLM</a>. Do NOT select any MoE backend - leave vLLM to select it - for eg Marlin is 2.5x slower! See [Marlin vs Flashinfer vs cutlass vs cute-DSL](run-unsloth-dynamic-nvfp4-guide.md#marlin-vs-flashinfer-vs-cutlass-vs-cute-dsl)If you have a DGX Spark, see [Unsloth Dynamic NVFP4](run-unsloth-dynamic-nvfp4-guide.md#dgx-spark-serving) you must use `--moe-backend flashinfer_b12x` or you will get much slower inference.

To install vLLM in a separate venv:

Then to serve the 35B Fast variant:

Change `unsloth/Qwen3.6-35B-A3B-NVFP4-Fast` to the NVFP4 quant names!

To enable MTP / speculative decoding (faster decode but somewhat less throughput), use:

If you get Torchcodec issues, be sure to do the below then relaunch vllm.

### **DGX Spark Tutorial** <a href="#dgx-spark-tutorial" id="dgx-spark-tutorial"></a>

To ensure DGX Spark has the correct kernels (or you will get **2x SLOWER inference**), first check:

which should NOT error out - if it did, please update vllm or reinstall via:

Then to serve in vLLM for DGX Spark:

If you get Torchcodec issues, be sure to do the below then relaunch vllm.

### **SGLang Tutorial:** <a href="#sglang-tutorial" id="sglang-tutorial"></a>

You can run all NVFP4 models in <a href="https://github.com/sgl-project/sglang" target="_blank">SGLang</a>. Remember to switch out the model name for your desired model.

**Qwen3.6:**

**Gemma 4:**

### Gemma 4 and others <a href="#gemma-4-and-others" id="gemma-4-and-others"></a>

Every Gemma 4 variant now has an Unsloth Dynamic NVFP4 checkpoint.

We show Gemma-4 having at most a 1.44x throughput boost on serving 128 concurrent people on 1x B200 vs BF16. Qwen3.5-122B-A10B is 1.38x faster and GLM-4.7-Flash is 1.27x faster.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F40mWjyryioZIww8kxH61%252F02_throughput_nvfp4_vs_bf16.png%3Falt%3Dmedia%26token%3D330f88e8-00d4-4573-8f79-24bd9886f2f9&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6ceae552eb1b5dc86b32c14b1d0b49ca&#x26;sv=3" alt="" height="1218" width="3368">

### Marlin vs Flashinfer vs cutlass vs cute-DSL <a href="#marlin-vs-flashinfer-vs-cutlass-vs-cute-dsl" id="marlin-vs-flashinfer-vs-cutlass-vs-cute-dsl"></a>

We also found Marlin kernels to not support W4A4 well - enabling it will cause a 2.5x performance degradation - so use CUTLASS, Flashinfer-TRTLLM or Cute-DSL (auto enabled in vLLM)! Also if you have a DGX Spark, see [Unsloth Dynamic NVFP4](run-unsloth-dynamic-nvfp4-guide.md#dgx-spark-serving) you must use `--moe-backend flashinfer_b12x` or you will get 2.5x slower inference.

**So don't set any backend - vLLM auto selects the best.**

Modelschemebackenddecode tok/sthr out tok/s

nvidia 27B

W4A16

marlin (auto)

115.6

2,403

unsloth 27B

W4A4

marlin

105.6

2,127

unsloth 27B

W4A4

cutlass

113.5

6,681

unsloth 27B

W4A4

flashinfer\_trtllm

112.6

6,158

unsloth 27B

W4A4

**cute-DSL (auto)**

125.9

**6,863**

nvidia 35B-A3B

W4A4

marlin (auto)

240.8

8,721

unsloth 35B-A3B

W4A4

marlin

215.8

8,619

unsloth 35B-A3B

W4A4

cutlass

158.3

11,017

unsloth 35B-A3B

W4A4

**cute-DSL (auto)**

295.2

**15,636**

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Train your own Decision Model</td><td><a href="train-your-own-decision-model-with-unsloth.md">train-your-own-decision-model-with-unsloth.md</a></td></tr><tr><td><strong>Next</strong></td><td>AMD</td><td><a href="train-and-run-models-on-amd-gpus-with-unsloth.md">train-and-run-models-on-amd-gpus-with-unsloth.md</a></td></tr></tbody></table>

Last updated 4 months ago
