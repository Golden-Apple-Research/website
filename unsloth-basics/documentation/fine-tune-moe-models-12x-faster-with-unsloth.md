---
description: Train MoE LLMs locally using Unsloth Guide.
---

# 💎Fine-tune MoE Models 12x Faster with Unsloth

We’re introducing \~12x faster Mixture of Experts (MoE) LLM training with **>35% less VRAM** and **\~6x longer context** with our new MoE Triton kernels and new mathematical optimizations, all with no loss in accuracy.

* Unsloth now supports fast training for MoE architectures including [gpt-oss](https://unsloth.ai/docs/models/gpt-oss-how-to-run-and-fine-tune), [Qwen3](https://unsloth.ai/docs/models/tutorials/qwen3-how-to-run-and-fine-tune) (30B, 235B, VL, Coder), DeepSeek [R1](https://unsloth.ai/docs/models/tutorials/deepseek-r1-0528-how-to-run-locally), [V3](https://unsloth.ai/docs/models/tutorials/deepseek-v3.1-how-to-run-locally) and GLM ([4.6](https://unsloth.ai/docs/models/tutorials/glm-4.6-how-to-run-locally#glm-4.6v-flash), [4.7](https://unsloth.ai/docs/models/tutorials/glm-4.7), [Flash](https://unsloth.ai/docs/models/tutorials/glm-4.7-flash)).
* gpt-oss-20b fine-tunes in **12.8 GB VRAM**. Qwen3-30B-A3B (16-bit LoRA) uses 63GB.
* Our kernels work on both data-center (B200, H100), **consumer** and older GPUs (e.g., RTX 3090), and FFT, LoRA and QLoRA.

In collaboration with 🤗Hugging Face, we made all MoE training runs standardized with PyTorch’s new `torch._grouped_mm` function. Transformers v5 was recently optimized with \~6x faster MoE than v4 and Unsloth pushes this even further with custom Triton grouped‑GEMM + LoRA kernels for an **additional** \~2x speedup, >35% VRAM reduction and >6x longer context (12-30x overall speedup vs v4).

Try our Unsloth Notebooks for fast MoE training:

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/gpt-oss-(20B)-Fine-tuning.ipynb" target="_blank">**gpt-oss (20b)**</a> **(free)**

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_MoE.ipynb" target="_blank">Qwen3-30B-A3B</a> (A100)

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/GLM_Flash_A100(80GB).ipynb" target="_blank">GLM-4.7-Flash</a> (A100)

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/gpt-oss-(120B)_A100-Fine-tuning.ipynb" target="_blank">gpt-oss-120b</a> (A100)

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/gpt_oss_(20B)_500K_Context_Fine_tuning.ipynb" target="_blank">gpt-oss (500K context)</a>

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/TinyQwen3_MoE.ipynb" target="_blank">TinyQwen3 MoE</a> (test only)

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZYAbbmao7vQbKGr7Rtiv%252Fgraph%2520results%2520only.png%3Falt%3Dmedia%26token%3D6cfb4f27-3e78-48d3-b3db-12eb4b3dcde3&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=7962c66a91f308289908538479a9012a&#x26;sv=3" alt="" height="1643" width="4000">

### 🦥 Unsloth MoE Triton Kernels <a href="#unsloth-moe-triton-kernels" id="unsloth-moe-triton-kernels"></a>

Alongside `torch._grouped_mm` (see [❓What is torch.\_grouped\_mm?](fine-tune-moe-models-12x-faster-with-unsloth.md#what-is-torch._grouped_mm)), we created custom Triton MoE kernels that can be even faster in some cases. They are also **backwards compatible** with older hardware like A100, and older PyTorch versions.

On A100, our **Triton kernels are \~2.5× faster** than `torch._grouped_mm`. The kernels also have a one‑time autotune step to pick the best kernel config.

Auto-tuning takes \~2 minutes once at the start of training, but can speed up the full run by 35% on A100 vs `_grouped_mm`, which is well worth it for longer runs.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F5COXvwLZwdY61BhFvjnI%252Funknown.png%3Falt%3Dmedia%26token%3D59f07dcc-cb11-47d4-bacc-ec27e7454f19&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=7ab63621a2c74184cf4ad3dd02881e12&#x26;sv=3" alt="" height="390" width="590">

{% hint style="success" %}
The larger the model and more context you use, **the more pronounced the memory savings from our Unsloth kernels will be** (efficiency will scale exponentially).
{% endhint %}

### 🧭 Automatic backend selection <a href="#automatic-backend-selection" id="automatic-backend-selection"></a>

Our main innovation is our **Split LoRA approach** for efficient MoE, which uses \~35% less memory and is 2x faster training when compared to Transformers v5 + `torch._grouped_mm`. Custom `torch._grouped_mm` + our Triton kernels are \~12-30x faster than Transformers v4.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FKHbKsPvtiK06Uogklven%252Fnicer_training_time_vs_batch_final_tweaks6_bold.png%3Falt%3Dmedia%26token%3D448853ff-b760-46ad-8e9b-599c6862762b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=76ba42bdd8c04145f6f0c119221db2ec&#x26;sv=3" alt="" height="864" width="1904">

{% hint style="warning" %}
Training MoE models in **4-bit** QLoRA isn’t recommended right now because BitsandBytes doesn’t support it. This isn’t specific to Unsloth. For now, use bf16 for LoRA or full fine-tuning.
{% endhint %}

Unsloth will auto select either the following backends depending on your hardware:

BackendOptimizations

grouped\_mm

`torch._grouped_mm` - available on T4s all the way until B200s, but optimized for H100s+.

unsloth\_triton

Unsloth Triton kernels - which will turn on automatically for A100s, and older PyTorch versions.

native\_torch

Native PyTorch. It's 12x slower, but our VRAM reductions are still there!

You can also toggle them yourself:

{% hint style="success" %}
To enable faster MoE training, update Unsloth via `pip install --upgrade unsloth unsloth_zoo`
{% endhint %}

### ❓What is torch.\_grouped\_mm? <a href="#what-is-torch._grouped_mm" id="what-is-torch._grouped_mm"></a>

Previously, Mixture-of-Experts (MoE) weights were stored as a `ModuleList` of per‑expert linear layers. The only practical way to run a forward pass was a for‑loop over experts, which is expensive and suboptimal.

PyTorch recently introduced <a href="https://docs.pytorch.org/docs/main/generated/torch.nn.functional.grouped_mm.html" target="_blank">`grouped_mm`</a> to address this exact bottleneck. In parallel, we provide our own MoE‑optimized Triton kernels. This also lines up with a key Transformers change: as of Transformers v5, expert weights are stored as a <a href="https://github.com/huggingface/transformers/blob/v5.0.0/src/transformers/models/qwen3_moe/modeling_qwen3_moe.py#L226" target="_blank">`single nn.Parameter`</a>, making `grouped_mm` a natural fit for faster MoE training and inference.

So <a href="https://github.com/huggingface/transformers/blob/v4.57.6/src/transformers/models/qwen3_moe/modeling_qwen3_moe.py#L222" target="_blank">transformers 4.57.6</a> changed:

to <a href="https://github.com/huggingface/transformers/blob/v5.0.0/src/transformers/models/qwen3_moe/modeling_qwen3_moe.py#L226" target="_blank">transformers 5.0.0</a> style:

`torch._grouped_mm` works on GPUs starting with the NVIDIA T4, and we’ve verified it on H100, A100, B200, and RTX 6000 Pro, so support is broadly available.

We also previously introduced Unsloth [Flex Attention](https://unsloth.ai/docs/models/gpt-oss-how-to-run-and-fine-tune/long-context-gpt-oss-training) for gpt-oss, and these optimizations should make it even more efficient.

## 📊 Kernel Results + Benchmarks <a href="#kernel-results--benchmarks" id="kernel-results--benchmarks"></a>

Below is a comparison across sequence lengths for training speed and memory usage versus Transformers v5 (which already uses `torch._grouped_mm` for MoE). For **gpt-oss BF16 MoE training, we see 7x faster training and 36% VRAM reduction** on NVIDIA B200. For Qwen3-30B-A3B, it's 1.8x faster, and **GLM 4.7 Flash is 2.1x faster on RTX PRO 6000**. All benchmarks are done with LoRA rank = 64 and all LoRA modules on MoE layers (gate, up, down).

### gpt-oss Benchmarks <a href="#gpt-oss-benchmarks" id="gpt-oss-benchmarks"></a>

We fine-tuned <a href="https://huggingface.co/unsloth/gpt-oss-20b-BF16" target="_blank">unsloth/gpt-oss-20b-BF16</a> for benchmarking. Unsloth is 7x faster and uses 36% less VRAM at 16K context lengths. Transformers v5 + TRL goes out of memory whilst Unsloth does not. Also the speed up increases with sequence length in this case thanks to our [Unsloth's Flex Attention implementation](https://unsloth.ai/docs/models/gpt-oss-how-to-run-and-fine-tune/long-context-gpt-oss-training#unsloths-flex-attention-implementation), and our MoE kernels.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fja0OUMPoIM4KrWJPJyas%252Fgptoss%2520new.png%3Falt%3Dmedia%26token%3D29205c0e-a3c9-4749-8ebc-f8125d49dcf1&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=385f3519fac1b3166bf745e892be4118&#x26;sv=3" alt="" height="2175" width="3561">

Comparison with transformers v4Context LengthUnsloth (ms)TF v5 (ms)Unsloth Mem (GB)TF v5 Mem (GB)Speed UpVRAM Saving

1024

275.35

376.99

40.91

43.88

1.4x

6.76%

2048

292.88

696.57

41.83

44.93

2.4x

6.89%

4096

370.30

1785.89

43.68

49.86

4.8x

12.39%

8192

712.33

5226.86

47.43

73.80

7.3x

35.73%

16384

1775.80

**OOM**

55.13

**OOM**

N/A

N/A

### Qwen3 Benchmarks <a href="#qwen3-benchmarks" id="qwen3-benchmarks"></a>

On an **NVIDIA B200**, we see **\~1.7x speedup and \~35% better memory efficiency with Qwen3-30B-A3B LoRA**, with memory savings improving further at longer sequence lengths.

Qwen3-Next and Coder surprisingly fit on a single B200 GPU in bf16 LoRA.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FonHXIql0XhGkLIDnuTfv%252Fimage.png%3Falt%3Dmedia%26token%3D06f97769-1d0e-4edb-b9c5-6c305376c6e8&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1d186f98ef5191260fa6631a988a3e37&#x26;sv=3" alt="" height="2175" width="4170">

On H100 GPU, we perform significantly better than the baseline getting up to **1.77x speed up** in training while also saving \~5.3GB when fine tuning at 4K context length. While we seamlessly scale to 8192 context lengths, Transformers v5 + TRL OOMs at 8K. Notice that we use less memory at 8K than the baseline does at 4K so we can keep pushing the context length further.

Context LengthUnsloth (ms)TF v5 (ms)Unsloth Mem (GB)TF v5 Mem (GB)Speed UpVRAM Saving

1024

366.3

628.3

80.88

104.80

1.7x

2.06%

2048

467.0

745.3

80.88

104.81

1.6x

2.57%

4096

711.6

975.5

80.89

104.80

1.4x

5.08%

8192

1376.6

1633.5

80.90

104.81

1.2x

9.17%

16384

3182.2

3407.9

85.53

116.61

1.1x

15.26%

### GLM 4.7 Benchmarks <a href="#glm-4.7-benchmarks" id="glm-4.7-benchmarks"></a>

Unsloth achieves **2.6x faster throughput with >15% less VRAM** across all batch sizes for GLM 4.7 Flash. GLM 4.7 Flash is a 30B MoE (3B active parameters) agentic & coding model and employs a configuration similar to the DeepSeek MoE style, featuring 64 routed experts and 1 shared expert. We benchmarked Unsloth MoE training vs the new optimized Transformers v5.

Use our new Colab notebook for GLM 4.7 Flash below:

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/GLM_Flash_A100(80GB).ipynb" target="_blank">![Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2Fssl.gstatic.com%2Fcolaboratory-static%2Fcommon%2F84612441351fe2e790189b84c430462f%2Fimg%2Ffavicon.ico\&width=20\&dpr=3\&quality=100\&sign=ef54706e87784d6ab721263719ad4472\&sv=3)Google Colabcolab.research.google.com</a>GLM 4.7 Flash MoE Notebook A100 80GB

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FbocwTistkljiMxGUA02y%252Fimage.png%3Falt%3Dmedia%26token%3D2a804b3a-44e4-4666-aa4f-ba6a31f69f39&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=15346cc5f83e83160a2a3a7659aeca3b&#x26;sv=3" alt="" height="2149" width="4167">

Context LengthUnsloth (ms)TF v5 (ms)Unsloth Mem (GB)TF v5 Mem (GB)Speed UpVRAM Saving

512

1145.0

2992.1

57.81

60.89

2.6x

6.51%

1024

1298.9

3323.3

58.76

62.55

2.6x

6.22%

2048

1831.9

4119.3

60.09

67.32

2.3x

9.46%

4096

2883.9

5646.1

63.34

76.78

2x

14.83%

### ⚡Faster LoRA MoE training <a href="#faster-lora-moe-training" id="faster-lora-moe-training"></a>

In Transformers/PEFT, the usual approach is to **merge the LoRA adapter into the base weight** and then run the MoE computation (especially since MoE often uses `nn.Parameter` instead of `nn.Linear`). The problem is that this merge effectively **materializes the LoRA delta (for all the experts)** `lora_B @ lora_A.t`, which is **very memory-hungry**.

Unsloth avoids that. We previously used the same idea to optimize generic LoRA training and inference, and we’ve now applied it to **MoE + LoRA** as well. The math is identical, so the loss, gradients, and outputs stay the same. The only change is **the order of operations**, made possible by matrix-multiplication associativity. With this reordering, we get major speedups and memory reductions.

{% hint style="warning" %}
Training MoE models in **4-bit** QLoRA isn’t recommended right now because BitsandBytes doesn’t support it. This isn’t specific to Unsloth. For now, use bf16 for LoRA or full fine-tuning.
{% endhint %}

These optimizations are **enabled by default** when training MoE models with Unsloth (notably Qwen-3 MoE, gpt-oss, and the models mentioned above). You can switch implementations via the `UNSLOTH_MOE_BACKEND` environment variable: either `torch._grouped_mm` **Triton kernels** or a **basic PyTorch for-loop**, depending on compatibility and preference. We default to `grouped_mm` for the best performance and broad support.

## 📚 Details of implementation <a href="#details-of-implementation" id="details-of-implementation"></a>

LoRA is a parameter-efficient fine-tuning method: instead of updating the full weight matrix, you train a low-rank “adapter” with far fewer parameters, which drastically reduces optimizer memory.

If the original weight has shape **(m, n)**, LoRA adds two trainable matrices with shapes **(m, r)** and **(r, n)**. Their product is **(m, n)**, but you only track optimizer states and gradients for:

* `m*r + r*n` parameters (LoRA) instead of
* `m*n` parameters (full fine-tuning)

{% hint style="info" %}
On fine-tuning MoE's - it's not a good idea to fine-tune the router layer so we disabled it by default.
{% endhint %}

For typical MLP layers, `m ≈ 4096, n ≈ 12k, and r ≈ 64`, that’s roughly **\~1M LoRA parameters vs \~48M full parameters -** about **\~2%,** often with minimal to no accuracy loss.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FogBmpbd8eAirmDJaDCMl%252FLoRA%2520Image%3Falt%3Dmedia%26token%3Dce533f2c-ad6a-4cca-8588-fe0f548f8bae&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=2c59de53733d7ad485036dabe7d42f2c&#x26;sv=3" alt="" height="299" width="340">

#### MoE LoRA changes things <a href="#moe-lora-changes-things" id="moe-lora-changes-things"></a>

MoE layers are different because you have **E expert MLPs in parallel**, so any per‑expert change (like adding LoRA) scales across all experts.

Take **Qwen3‑30B‑A3B**: hidden size **m=2048**, intermediate size **n=768**, **E=128** experts with **k=8** activated per token. Per expert:

* `gate_proj` and `up_proj`: `(m, n) = (2048, 768)`
* `down_proj`: `(n, m) = (768, 2048)`

With **LoRA rank r=64**, each projection adds `r*(m+n)=64*(2048+768)=180,224` parameters per expert (≈ `11%` of a `2048×768` matrix). The core issue is that `r/n = 64/768` is large compared to typical MLP setups, for e.g., `r/n = 64/25600` in <a href="https://huggingface.co/Qwen/Qwen3-32B/blob/main/config.json#L13" target="_blank">Qwen3-32B</a> of similar size.

If you materialize this across _all_ experts, memory adds up quickly. And since `gate_proj` and `up_proj` are often fused as `gate_up_proj`, you typically materialize both together, roughly doubling the overhead/peak memory.

**In terms of memory, for a sequence length s, E experts and `k` chosen, we have the following common for both approaches**

This is where things start to diverge. For peft’s approach we have

For Unsloth’s split LoRA approach, we perform the following operations

Now lets take the case of Qwen3-30B-A3B.

`E = 128, k = 8, m = 2048, n = 768.` Plugging all these in , we get `s < 32K.`

PEFT params:EmnUnsloth Split LoRA params:ks(r+n)In typical LoRA we have:r≪nSplit LoRA is better when:Emn>ksn  =  Em>ksFor Qwen3-30B-A3B, we haveE=128,k=8,m=2048,n=768So, Split LoRA is mathematically better whens\<Emnkn=32K\begin{aligned} \text{PEFT params} &:\quad Emn \\\ \text{Unsloth Split LoRA params} &:\quad ks(r+n) \\\ \text{In typical LoRA we have} &:\quad r \ll n \\\ \text{Split LoRA is better when} &:\quad Emn > ksn \\;=\\; Em > ks \\\ \\\ \text{For Qwen3-30B-A3B, we have} \\\ E &= 128, \quad k = 8, \quad m = 2048, \quad n = 768 \\\ \\\ \text{So, Split LoRA is mathematically better when} \\\ s &< \frac{Emn}{kn} = 32K \end{aligned}

**In terms of compute, for a sequence length `s`, `E` experts and top `k` chosen, we're doing:**

Δ=AB,A∈Rm×r,  B∈Rr×n⇒2mnr flops per expert loraW′=W+Δ⇒mn flopsXW′∣X∈Rs×m,  W′∈Rm×n⇒2smn flopsMoE peft lora flops=E(2mnr+mn)+2k smn\begin{aligned} \Delta = AB, A \in \mathbb{R}^{m \times r}, \\; B \in \mathbb{R}^{r \times n} &\quad \Rightarrow \quad 2mnr \text{ flops per expert lora} \\\ \\\ W' = W + \Delta \quad &\Rightarrow \quad mn \text{ flops} \\\ \\\ XW' \quad | \quad X \in \mathbb{R}^{s \times m}, \\; W' \in \mathbb{R}^{m \times n} \quad &\Rightarrow \quad 2smn \text{ flops} \\\ \\\ \text{MoE peft lora flops} &= E\big(2mnr + mn\big) + 2k\\,smn \end{aligned}

In case of Unsloth split lora that we mentioned, we have

XW=2smn flopsY=XA,=2smr(applied only to routed token–expert pairs) Z=YB=2srnMoE split lora flops=2k(smn+smr+srn)Crossover condition:2ksr(m+n)>2Emn(r+1/2)⇒s>Emnk(m+n)×(1+12r)For Qwen3-30B-A3B with:E=128,  m=2048,  n=768,  k=8⇒s  ≈  16K tokens\begin{aligned} XW &= 2smn \text{ flops} \\\ Y = XA, &= 2smr \quad \text{(applied only to routed token--expert pairs)} \\\ \ Z = YB &= 2srn \\\ \text{MoE split lora flops} &= 2k\big(smn + smr + srn\big) \\\ \text{Crossover condition} &:\quad 2ksr(m+n) > 2Emn(r+1/2) \Rightarrow s > \frac{Emn}{k(m+n)} \times (1+ \frac{1}{2r}) \\\ \\\ \text{For Qwen3-30B-A3B with} &: E = 128,\\; m = 2048,\\; n = 768,\\; k = 8 \\\ \\\ \Rightarrow \quad s & \\;\approx\\; 16\text{K tokens} \end{aligned}

The point till where the Split LoRA from analytical perspective is better is when `s > Emn/k(m+n)` which is in the order of `16K` tokens for Qwen3-30B-A3B style model.

Finally, some speedups come from **reduced memory traffic**: modern GPUs are often **bandwidth‑bound**, so transferring less data can matter more than FLOPs. A rough speedup estimate is `Emn / [k·s·(m+n)]`, so it depends strongly on **s, E, k**, and the matrix shapes.

### 🔮 Model Support <a href="#model-support" id="model-support"></a>

Unsloth supports faster MoE training for Qwen, gpt-oss, DeepSeek and GLM models:

* **Qwen3** (Thinking and Instruct): VL • 2507 • Coder
* **gpt-oss**: 20B • 120B • safeguard
* **GLM**: 4.5 • 4.6 • 4.6-Air • 4.7 • 4.7-Flash
* **DeepSeek**: V3 • R1 • V3.1 • V3.2

We may have not uploaded some MoE models, but Unsloth should still support them.

### 📈 More Benchmarks <a href="#more-benchmarks" id="more-benchmarks"></a>

#### gpt-oss BF16 Benchmarks <a href="#gpt-oss-bf16-benchmarks" id="gpt-oss-bf16-benchmarks"></a>

Training Speed including vs Transformers v4

Context lengthUnsloth (ms)TF v5 (ms)TF v4 (ms)Speed Up

1024

275.35

376.99

2111.18

1.37x

2048

292.88

696.57

2626.80

2.38x

4096

370.30

1785.89

4027.93

4.82x

8192

712.33

5226.86

8513.52

7.34x

16384

1775.80

OOM

OOM

N/A

**Memory VRAM usage**

Context lengthUnsloth Mem (GB)TF v5 Mem (GB)TF v4 Mem (GB)VRAM Saving

1024

40.91

43.88

89.75

6.76%

2048

41.83

44.93

90.47

6.89%

4096

43.68

49.86

92.72

12.39%

8192

47.43

73.80

100.3

35.73%

16384

55.13

OOM

OOM

N/A

## 🎉 Important Unsloth Updates <a href="#important-unsloth-updates" id="important-unsloth-updates"></a>

1. As part of our MoE release, we also made **Gemma-3 now use Flex-Attention** by default, and this works in float16 settings as well (there were infinities which we solved a while back). **Gemma-3 now uses O(N) memory and not O(N^2) memory, and trains >3x faster** (scales even better with context length). Previous Unsloth versions would OOM.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZiM9zMhVlUaJXC4Y1REp%252Fimage.png%3Falt%3Dmedia%26token%3Db2f1d12e-ccdb-431c-9b65-284db3892e2c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=5fea348dd2932306a548fe3c3af4d4e0&#x26;sv=3" alt="" height="640" width="986">

ContextOld Peak VRAMNew Peak VRAMVRAM Saving

1K

20.1 GB

20.1 GB

0 GB (0%)

2K

21.5 GB

21.1 GB

0.3 GB (2%)

4K

27.7 GB

23.3 GB

4.5 GB (16%)

8K

52.3 GB

27.5 GB

24.8 GB (47%)

16K

OOM

36.0 GB

\--

24K

OOM

44.6 GB

\--

32K

OOM

53.1 GB

\--

48K

OOM

38.4 GB

\--

64K

OOM

44.7 GB

\--

1. Vision fine-tuning now accepts mixed data of only images and text data!
2. [Windows is now officially supported with no need for WSL](https://unsloth.ai/docs/get-started/install/windows-installation).
3. `trl==0.27.1` and `transformers==5.1.0` are supported well - previous coverage was 30% of all our 120 notebooks, but now we have >80% coverage - we plan to make it 100% over the next few days.
4. Many bug fixes and other updates - see <a href="https://github.com/unslothai/unsloth/releases/tag/February-2026" target="_blank">https://github.com/unslothai/unsloth/releases/tag/February-2026</a>

{% hint style="success" %}
To enable faster MoE training, update Unsloth via `pip install --upgrade unsloth unsloth_zoo`
{% endhint %}

### Acknowledgements <a href="#acknowledgements" id="acknowledgements"></a>

We thank the Hugging Face team for collaborating with us on improving MoE training for the community.

We also sincerely thank the torchao team, especially Vasily Kuznetsov (vkuzo) for working helping us enabling grouped\_mm support for float16 to get it work on T4 and backward compatibility with A100.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Embedding Fine-tuning</td><td><a href="fine-tuning-embedding-models-with-unsloth-guide.md">fine-tuning-embedding-models-with-unsloth-guide.md</a></td></tr><tr><td><strong>Next</strong></td><td>Text-to-Speech Fine-tuning</td><td><a href="text-to-speech-tts-fine-tuning-guide.md">text-to-speech-tts-fine-tuning-guide.md</a></td></tr></tbody></table>

Last updated 8 months ago
