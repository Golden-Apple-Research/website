---
description: Performance of Unsloth Dynamic GGUFs on Aider Polyglot Benchmarks
---

# Unsloth Dynamic GGUFs on Aider Polyglot

We’re excited to showcase how Unsloth Dynamic GGUFs makes it possible to quantize LLMs like [DeepSeek-V3.1](https://unsloth.ai/docs/models/tutorials/deepseek-v3.1-how-to-run-locally) (671B) down to just **1-bit** or **3-bit**, and still be able to outperform SOTA models like **GPT-4.5, GPT-4.1** (April 2025) and **Claude-4-Opus** (May 2025).

Previously, [we demonstrated](../) how Unsloth Dynamic GGUFs outperform other quantization methods on 5-shot MMLU and KL Divergence. Now, we’re showcasing their performance on independent third-party evaluations using the **Aider Polyglot** **benchmark.**

Thinking Aider BenchmarksNo Thinking Aider Benchmarks

### ⭐**Key results** <a href="#key-results" id="key-results"></a>

* Our **1-bit** Unsloth Dynamic GGUF shrinks DeepSeek-V3.1 from **671GB → 192GB (-75% size)** and no-thinking mode greatly outperforms GPT-4.1 (Apr 2025), GPT-4.5, and DeepSeek-V3-0324.
* **3-bit** Unsloth DeepSeek-V3.1 (thinking) GGUF: Outperforms Claude-4-Opus-20250514 (thinking).
* **5-bit** Unsloth DeepSeek-V3.1 (non-thinking) GGUF: Matches Claude-4-Opus-20250514 (non-thinking) performance.
* Unsloth Dynamic GGUFs perform consistently better than other non-Unsloth Dynamic imatrix GGUFs
* Other non-Unsloth 1-bit and 2-bit DeepSeek-V3.1 quantizations, as well as standard 1-bit quantization without selective layer quantization, either failed to load or produced gibberish and looping outputs. This highlights how Unsloth Dynamic GGUFs are able to largely retain accuracy whereas other methods do not even function.

**Why the** <a href="https://aider.chat/docs/leaderboards/" target="_blank">**Aider Polyglot**</a> **benchmark?** Aider is one of the most comprehensive measures of how well LLMs can write, code, follow instructions, and apply changes without human intervention, making it one of the hardest and most valuable benchmarks for real-world use.

{% hint style="success" %}
The **key advantage** of using the Unsloth package and models is our active role in _**fixing critical bugs**_ in major models. We've collaborated directly with teams behind <a href="https://www.reddit.com/r/LocalLLaMA/comments/1kaodxu/qwen3_unsloth_dynamic_ggufs_128k_context_bug_fixes/" target="_blank">Qwen3</a>, <a href="https://github.com/ggml-org/llama.cpp/pull/12889" target="_blank">Meta (Llama 4)</a>, <a href="https://app.gitbook.com/o/HpyELzcNe0topgVLGCZY/s/xhOjnexMCB3dmuQFQ2Zq/~/changes/618/basics/tutorials-how-to-fine-tune-and-run-llms/devstral-how-to-run-and-fine-tune" target="_blank">Mistral (Devstral)</a>, <a href="https://news.ycombinator.com/item?id=39671146" target="_blank">Google (Gemma 1–3)</a> and <a href="https://simonwillison.net/2025/Jan/11/phi-4-bug-fixes" target="_blank">Microsoft (Phi-3/4)</a>, contributing essential fixes that significantly boost accuracy.
{% endhint %}

## 🦥Unsloth Dynamic Quantization <a href="#unsloth-dynamic-quantization" id="unsloth-dynamic-quantization"></a>

{% hint style="success" %}
**Dynamic 1 bit makes important layers in 8 or 16 bits and un-important layers in 1,2,3,4,5 or 6bits.**
{% endhint %}

In Nov 2024, our <a href="https://unsloth.ai/blog/dynamic-4bit" target="_blank">4-bit Dynamic</a> Quants showcased how you could largely restore QLoRA fine-tuning & model accuracy by just **selectively quantizing layers**. We later studied [DeepSeek-R1](https://unsloth.ai/docs/models/tutorials/deepseek-r1-how-to-run-locally)'s architecture and applied this similar methodology, where we quantized some layers to as low as 1-bit and important layers to higher bits (6, 8-bit). This approach quickly gained popularity and has proven especially effective for MoE models, making dynamic quantization the de facto for MoE quantization.

Our Dynamic GGUFs are even more effective when paired with our [imatrix calibration dataset](../#whats-new-in-dynamic-v2.0), designed for chat and coding performance. All of this enabled extreme LLM compression without catastrophic loss in quality.

For example in Qwen2-VL-2B-Instruct, naively quantizing all layers to 4bit causes the model to fail understanding the image below. It's a train, not a coastal scene!

![](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-379bd5cc72a8f8e9acb4b6a6ad9fe847bf1ec296%252FTrain_NPovU814oJVjqy9Gu3BSm.avif%3Falt%3Dmedia\&width=768\&dpr=3\&quality=100\&sign=69586d0268c027eebccacafad2032538\&sv=3)

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-38f5ea51c343a79bde7996d678761944f1dedaa7%252Fimage.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d96bf4ed956ce984185de4913a368a87&#x26;sv=3" alt="" height="743" width="2686">

We also showed dynamic benchmarks in <a href="https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs" target="_blank">https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs</a> for Gemma 3 and Llama 4 Scout, showing how effective our methodology is:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-28c5aa4355f5c09aef43217f2a02131aa6e3517f%252Fimage.avif%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=12a8f2b90238a497853373d0039f678d&#x26;sv=3" alt="" height="767" width="1536">

![](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-db47ebf519863f334f58c925dd6b39d0e01c359b%252Fimage.avif%3Falt%3Dmedia\&width=768\&dpr=3\&quality=100\&sign=8b431dd40db6615bb5da7c752192caf8\&sv=3)

### ⚙️Benchmark setup <a href="#benchmark-setup" id="benchmark-setup"></a>

For our DeepSeek-V3.1 experiments, we compared different bits of **Unsloth Dynamic GGUFs** against:

* **Full-precision, unquantized LLMs** including GPT 4.5, 4.1, Claude-4-Opus, DeepSeek-V3-0324 etc.
* _**Other**_**&#x20;dynamic imatrix V3.1 GGUFs**
* _**Semi-**_**dynamic** (some selective layer quantization) imatrix V3.1 GGUFs for **ablation purposes**.

Benchmark experiments were mainly conducted by <a href="https://www.linkedin.com/in/david-sluys-231348208/" target="_blank">David Sluys</a> (neolithic5452 on <a href="https://discord.com/channels/1131200896827654144/1408293692074360914" target="_blank">Aider Discord</a>), a trusted community contributor to Aider Polyglot evaluations. Tests were run \~3 times and averaged for a median score, and the Pass-2 accuracy is reported as by convention. There are some reproducible benchmark code snippets in Aider's Discord.

<details>

<summary>Expand for Reasoning model Aider benchmarks</summary>

ModelAccuracy

GPT-5

86.7

Gemini 2.5 Pro (June)

83.1

o3

76.9

DeepSeek V3.1

76.1

**(3 bit) DeepSeek V3.1 Unsloth**

**75.6**

Claude-4-Opus (May)

72

o4-mini (High)

72

DeepSeek R1 0528

71.4

**(2 bit) DeepSeek V3.1 Unsloth**

**66.7**

Claude-3.7-Sonnet (Feb)

64.9

**(1 bit) DeepSeek V3.1 Unsloth**

**57.8**

DeepSeek R1

56.9

</details>

<details>

<summary>Expand for Non Reasoning model Aider benchmarks</summary>

ModelAccuracy

DeepSeek V3.1

71.6

Claude-4-Opus (May)

70.7

**(5 bit) DeepSeek V3.1 Unsloth**

**70.7**

**(4 bit) DeepSeek V3.1 Unsloth**

**69.7**

**(3 bit) DeepSeek V3.1 Unsloth**

**68.4**

**(2 bit) DeepSeek V3.1 Unsloth**

**65.8**

Qwen3 235B A22B

59.6

Kimi K2

59.1

**(1 bit) DeepSeek V3.1 Unsloth**

**55.7**

DeepSeek V3-0324

55.1

GPT-4.1 (April, 2025)

52.4

ChatGPT 4o (March, 2025)

45.3

GPT-4.5

44.9

</details>

DeepSeek V3.1 has both a reasoning and a non reasoning mode, and we test both. For non reasoning, we see a clear trend of how our dynamic quantizations perform below. dynamic 5-bit attains 70.7% on Aider Pass-2, whilst dynamic 1-bit attains 55.7%. In terms of size and accuracy, the 3 and 4bit are extremely powerful!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-b085c16c7f8351308229f1341846cbf1a2617d0a%252Faider%2520non.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=e40666b105bc49d445b4ba1d6b3d7249&#x26;sv=3" alt="" height="1015" width="2100">

## 🎇Comparison to other quants <a href="#comparison-to-other-quants" id="comparison-to-other-quants"></a>

We also run the Aider Polyglot benchmark on other dynamic imatrix GGUFs from the community and compare it to ours. To ensure a **fair comparison**, we do the following:

1. We select similar sized files and bit types to each Unsloth quant.
2. We use our **fixed chat template** if the community quant fails to execute the benchmark. We found some community quants `{"code":500,"message":"split method must have between 1 and 1 positional arguments and between 0 and 0 keyword arguments at row 3, column 1908"}`, and this gets fixed by using our fixed chat template.

We see Unsloth dynamic quants doing remarkably well when compared to other community quantization for the same model size and quant type!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-bbebbacfa75126d246c3ca1ed2ca269bc815b028%252FOther%2520quants.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=ffb831df2a8af144b0bc5c8dbac719c8&#x26;sv=3" alt="" height="1177" width="2180">

<details>

<summary>Expand for raw numerical data comparison to other quants</summary>

QuantQuant Size (GB)Unsloth Accuracy %Comparison Accuracy %

IQ2\_XXS

164

43.6

TQ1\_0

170

50.7

IQ1\_M

206

55.7

IQ2\_M

215

56.6

IQ2\_XXS

225

61.2

IQ2\_M

235

64.3

Q2\_K\_L

239

64.0

Q2\_K\_XL

255

65.8

IQ3\_XXS

268

65.6

65.6

IQ3\_XXS

279

66.8

Q3\_K\_S

293

65.2

Q3\_K\_XL

300

68.4

IQ4\_XS

357

69.2

IQ4\_XS

360

66.3

Q4\_K\_XL

387

69.7

Q4\_K\_M

405

69.7

Q4\_K\_M

409

67.7

Q5\_K\_M

478

68.9

Q5\_K\_XL

484

70.7

</details>

### 🍰Dynamic quantization ablations <a href="#dynamic-quantization-ablations" id="dynamic-quantization-ablations"></a>

We did some ablations as well to confirm if our calibration dataset and our dynamic quantization methodology actually works. The trick of Unsloth's dynamic method is to quantize **important layers to higher bits** say 8bits, whilst **un-important layers are left in lower bis like 2bits**.

To test our method, we leave specific tensors in lower precision like 4bit vs higher precision. For example below we leave `attn_k_b` tensors in 4bit (semi-dynamic) vs 8bit (Unsloth current), and by increasing the quant size by only \~100MB or so (<0.1%), accuracy shoots up dramatically!

{% hint style="success" %}
`attn_k_b` and other tensors in DeepSeek V3.1 are highly important / sensitive to quantization and should left in higher precision to retain accuracy!
{% endhint %}

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-3b4f8ac3af4ec8d09763c2e5f5d7de912d0b042e%252FSemi%2520Dynamic.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b0994500d4031dc51567bd1608f5c099&#x26;sv=3" alt="" height="1177" width="2179">

### 🐛Chat Template Bug Fixes <a href="#chat-template-bug-fixes" id="chat-template-bug-fixes"></a>

During testing of DeepSeek-V3.1 quants, we found some lower bit quants not enclosing `<think> </think>` properly or doing some weird formatting. This caused some community quants to not work on lower bits, and so this caused unfair comparisons. We found llama.cpp's usage of minja (a simpler version of jinja) does not accept positional argument in `.split`. We had to change:

to the below:

See <a href="https://huggingface.co/unsloth/DeepSeek-V3.1-GGUF?chat_template=default&amp;format=true" target="_blank">here</a> for our fixed chat template or <a href="https://huggingface.co/unsloth/DeepSeek-V3.1/raw/main/chat_template.jinja" target="_blank">here</a> for a raw jinja file.

### 📊Pass Rate 1 <a href="#pass-rate-1" id="pass-rate-1"></a>

Aider is reported mainly on pass rate 2. We also report pass rate 1 to compare community quants of the same size. We see our dynamic quants do much better than other community quants of similar sizes especially on smaller than 2 bit and larger than 4bits. 3 and 4 bit perform similarly well.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-dfea83b4ef3e0d1a1c835476270eeb4f3f6db798%252FPass%2520Rate%25201%2520Non%2520Thinking.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=80eb14e9a6fd48a66fca8969bd442456&#x26;sv=3" alt="" height="1177" width="2180">

## 💻Run DeepSeek V3.1 Dynamic quants <a href="#run-deepseek-v3.1-dynamic-quants" id="run-deepseek-v3.1-dynamic-quants"></a>

Head over to our [DeepSeek V3.1 guide](https://unsloth.ai/docs/models/tutorials/deepseek-r1-how-to-run-locally/deepseek-r1-dynamic-1.58-bit) or to quickly get the dynamic 2bit version, do:

then use `llama.cpp` to directly download the weights. We set the optimal suggested parameters like temperature, the chat template etc already as well:

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Dynamic 3.1 GGUFs</td><td><a href="dynamic-3.1-ggufs.md">dynamic-3.1-ggufs.md</a></td></tr><tr><td><strong>Next</strong></td><td>Unsloth API</td><td><a href="../how-to-use-unsloth-as-an-api-endpoint.md">how-to-use-unsloth-as-an-api-endpoint.md</a></td></tr></tbody></table>

Last updated 7 months ago
