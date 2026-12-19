---
layout:
  width: wide
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: false
  outline:
    visible: false
  pagination:
    visible: false
  metadata:
    visible: false
  tags:
    visible: true
  actions:
    visible: false
  anchors:
    visible: false
---

# 🦥Unsloth Dynamic 3.0 GGUFs

**Unsloth Dynamic V3.1** (Nov 2026) is our latest quantization algorithm for Qwen3.8-27B, DeepSeek-V4.1-Flash-1017 and Qwen3.8-Flash-Next, resulting in **10-15% increased accuracy** and **50% less token usage** vs other quants of the same size. We're working on an even better version of Dynamic quants which will be applied to [Qwen4](https://unsloth.ai/docs/models/qwen4) and all future models.

Unsloth [Qwen3.8-27B](https://unsloth.ai/docs/models/qwen3.8) Dynamic V3.1 pushes the pareto frontier for all quants, surpassing our previous UD3 quants, Exllama-3 and GSQ-RCO.

[Qwen3.8-Flash-Next](https://unsloth.ai/docs/models/qwen3.8-next) 1-bit quant achieves 54.0% on DeepSWE v1.1 and 68.3% on Terminal Bench 2.1.

[DeepSeek-V4.1-Flash-1017](https://unsloth.ai/docs/models/deepseek-v4.1-flash) Dynamic V3.1 IQ1\_S achieves 65.8% on DeepSWE v1.1, 69.5% on Terminal Bench 2.1, and 51.5% on Automation Bench v1.0.6.

Qwen3.8-27B benchmarksDeepSeek-V4.1-Flash-1017 benchmarksQwen3.8-Flash-Next BenchmarksQwen3.8-Flash-Next GGUF token consumption and speed Benchmarks

### Dynamic v3.0 <a href="#dynamic-v3.0" id="dynamic-v3.0"></a>

Earlier Dynamic v3.0 release notes and benchmarks follow.

We’re releasing [**Qwen3.8-27B**](https://unsloth.ai/docs/models/qwen3.8) Dynamic v3.0 quants that deliver **>10% top-1 better accuracy at the same size** compared to **every other provider**. This is an update of our first shared **early preview** version of Dynamic v3.0. The new 3.0 GGUFs work with most inference engines including **llama.cpp** and [**Unsloth Desktop**](https://unsloth.ai/docs/desktop).

Dynamic v3.0 overall preserves more model quality while keeping the same size, with stronger results across metrics like **Divergence-300** @32 and **KL Divergence**.

Also a huge thanks to all your support! We saw over 5.1 million Unsloth Qwen3.8 downloads in just 5 days!

See below for more graphs/benchmarks and analysis

Our new methodology composes of many new features and improvements. We now use a much higher-quality imatrix calibration dataset from diverse sources. The dataset is refined for **agentic coding, chat**, and multilingual performance. We also improved **layer selection** and introduced many more quantization techniques to preserve as much model quality as possible.

We **do not train on the imatrix calibration dataset**, and we do NOT use **QAT** or **QAD**. Everything is done through **post-training quantization**. Our imatrix file used is available for the community to test, evaluate, and use. We encourage researchers and developers to create variations and fine-tunes of Qwen3.8 using our Unsloth quants/imatrix. You can read our [overfitting analysis](./#not-overfitting) as well.

* We also removed the MTP module from smaller quants under `UD-Q2_K_XL` (8.37GB and lower) to converse around 500MB of disk space - you can use the `Q4_0` MTP separate module if needed
* We also made some smaller UD-1bit quants with `UD-IQ1_S` being 6.2GB (without MTP) which retain around 72% top-1 accuracy yet being 89% smaller.
* `UD-Q2_K_XL` is around +8% more accurate on top-1 than the next best and it's 9.83GB and managed to create a working HTML program with 1 small JS bug - previously it would break.

Generated with a 2-bit Qwen3.8-27B GGUF

### 🔀 Divergence-300 @32 <a href="#divergence-300-32" id="divergence-300-32"></a>

We generally report top-1 accuracy like how for Kimi-K3 "Dynamic 1-bit reaches **\~78.9%** top-1 accuracy while being **62% smaller**." However top-1 is an argmax on 1 prediction, so it's not really effective on gauging actual inference.

We created a dataset of 300 held out examples (NOT in calibration dataset) from Terminal-Bench 2.1 + DeepSWE + Harbor + MathArena 2025-26 + non-Latin/long-doc prompts and we did greedy argmax decoding for 32 tokens for BF16 vs all quants and providers. See [overfitting analysis](./#not-overfitting) for more details on overfitting.

This allows us to gauge if there is overfitting and if quant outputs are similar to BF16's trajectories over multiple tokens. This is a better metric than top-1 accuracy since we extend KLD top-1 to more like KLD top-1 at 32 tokens.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FySCIjoinQuhNqfGz3C4Q%252Fimage.png%3Falt%3Dmedia%26token%3Ddcc5a2be-3445-4a67-b1e2-0ca5e89fbcf6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=bea0132e0be0b5f4b10157e00a0d16e0&#x26;sv=3" alt="" height="1979" width="3778">

### ❓1-bit should not be used for agentic use-cases <a href="#id-1-bit-should-not-be-used-for-agentic-use-cases" id="id-1-bit-should-not-be-used-for-agentic-use-cases"></a>

As seen in [🔀 Divergence-300 @32](./#divergence-300-32), there is a sharp drop off from UD-Q2\_K\_XL to UD-IQ2\_S for 32 token prediction from around 25% accuracy to under 8-10%. This sharp drop off means tool calling and non thinking modes break down. Some issues and mitigations if using the 1-bit:

1. **Excessive looping** You will see a lot of looping when using quants below UD-Q2\_K\_XL - use `presence_penalty = 1.5` in all cases (or higher)
2. **Empty responses** Always enable thinking at least on low reasoning for 1-bit quants - non reasoning modes cause the model to not even output anyway
3. **Agentic use cases and tool calling** Do not use the model for tool calling - only **general knowledge is retained** when quantized heavily, and the model will either fail to call tools, keep calling tools or not even call them.
4. **General Knowledge works** A Top-1 recovery of 77% is not a replacement for Divergence-300 @32 at 8% which is a better indicator for actual inference workloads - you can use the model for very short general knowledge fact questions, but best to use UD-Q2\_K\_XL.

### 🔀 KL Divergence Benchmarks <a href="#kl-divergence-benchmarks" id="kl-divergence-benchmarks"></a>

We ran KLD benchmarks for all providers as well and report Top-1 and KLD mean. At all levels especially on the smaller quant sizes, Unsloth UD-3 quants get up to +10% extra top-1 accuracy at the same disk space!

All plots remove the MTP head from the x axis when calculating disk space to provide a fair comparison to everyone.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F4ipZ74oiCRRLbB2FJa4J%252Fimage.png%3Falt%3Dmedia%26token%3D09f263b9-4cd9-45dc-bd31-8c7ecff2ca41&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=06a581d6347f7a7b170559d228d94954&#x26;sv=3" alt="" height="1979" width="3778">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FA6YPmwKLaJ7IZ4U4bQE3%252Fimage.png%3Falt%3Dmedia%26token%3De003bf7b-5c78-4eb4-bbae-5358410ef3fa&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=f13eb862b59648ca4ab10dd93c08a2db&#x26;sv=3" alt="" height="1979" width="3778">

### 🕊️Not Overfitting <a href="#not-overfitting" id="not-overfitting"></a>

When comparing to our older UD-2 on unseen Wikitext and Code, we show great improvement on KLD - the bigger ones not so much, so we still use our old UD-2 for the larger quants - we plan to experiment and improve them as well!

We also control for overfitting by using totally different datasets for calibration and remove all leakages as much as possible. We test KLD on these unseen datasets, and also we do NOT do QAD / QAT, just pure PTQ so overfitting is less of a concern vs other QAD / QAT approaches.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FP6ro1GH2PqtO63Zdvale%252Fimage.png%3Falt%3Dmedia%26token%3D109ca035-6fe1-4154-a33e-20d609f2bf57&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=cfd7dac5e3e651625759090ad7964c14&#x26;sv=3" alt="" height="700" width="2016">

Similarly [🔀 Divergence-300 @32](./#divergence-300-32) uses an unseen dataset of 300 prompts from DeepSWE, Terminal Bench and others, and acts as another dataset to gauge overfitting - and shows our new UD-3 methods do not overfit.

***

## Dynamic v2.0 (Old) <a href="#dynamic-v2.0-old" id="dynamic-v2.0-old"></a>

We're introducing <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth</a> Dynamic v2.0 quantization - a major upgrade to our previous quants. This new method outperforms leading quantization methods and sets new benchmarks for [Aider Polyglot](unsloth-dynamic-3.0-ggufs/unsloth-dynamic-ggufs-on-aider-polyglot.md), 5-shot MMLU and KL Divergence.

This means you can now run + fine-tune [quantized LLMs](https://unsloth.ai/docs/models/tutorials) while preserving as much accuracy as possible! You can run the 2.0 GGUFs on most inference engines like llama.cpp, [Unsloth Studio](https://unsloth.ai/docs/new/studio) etc.

**Apr 20, 2026 Update:** See our new GGUF Benchmarks for [Qwen3.6](https://unsloth.ai/docs/models/qwen3.6#unsloth-gguf-benchmarks) and [Gemma 4](https://unsloth.ai/docs/models/gemma-4#unsloth-gguf-benchmarks).

[Feb 27, 2026 Update:](https://unsloth.ai/docs/models/qwen3.5/gguf-benchmarks) **Qwen3.5** is out and we fixed some tool-calling chat template issues and benchmarked every GGUF on perplexity & KL Divergence. [See benchmarks!](https://unsloth.ai/docs/models/qwen3.5/gguf-benchmarks)

The **key advantage** of using the <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth package</a> and quants is our active role in fixing bugs in major models. We've collaborated directly with teams behind <a href="https://www.reddit.com/r/LocalLLaMA/comments/1kaodxu/qwen3_unsloth_dynamic_ggufs_128k_context_bug_fixes/" target="_blank">Qwen3</a>, <a href="https://github.com/ggml-org/llama.cpp/pull/12889" target="_blank">Meta (Llama 4)</a>, <a href="https://app.gitbook.com/o/HpyELzcNe0topgVLGCZY/s/xhOjnexMCB3dmuQFQ2Zq/~/changes/618/basics/tutorials-how-to-fine-tune-and-run-llms/devstral-how-to-run-and-fine-tune" target="_blank">Mistral (Devstral)</a>, <a href="https://news.ycombinator.com/item?id=39671146" target="_blank">Google (Gemma 1–3)</a> and <a href="https://simonwillison.net/2025/Jan/11/phi-4-bug-fixes" target="_blank">Microsoft (Phi-3/4)</a>, contributing fixes that increase accuracy.

Gemma 4 26B A4B Benchmarks (lower is better)Qwen3.6 Benchmarks (lower is better)

{% hint style="success" %}
Unsloth Dynamic GGUFs can now be run in [Unsloth Studio](https://unsloth.ai/docs/new/studio) ✨

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FsERzR65n4jc1UtuSHozZ%252Fwedefrwfwe.gif%3Falt%3Dmedia%26token%3De303ed9e-0d90-456d-8d57-874a06803903&#x26;width=300&#x26;dpr=3&#x26;quality=100&#x26;sign=4409ae9bf37281d59d25d8520cabe3ab&#x26;sv=3" alt="" data-size="original">
{% endhint %}

{% hint style="success" %}
[Sept 10, 2025 update:](unsloth-dynamic-3.0-ggufs/unsloth-dynamic-ggufs-on-aider-polyglot.md) You asked for tougher benchmarks, so here's Aider Polyglot results! Our Dynamic 3-bit DeepSeek V3.1 GGUF scores **75.6%**, surpassing many full-precision SOTA LLMs. [Read more.](unsloth-dynamic-3.0-ggufs/unsloth-dynamic-ggufs-on-aider-polyglot.md)

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-a114143bdd47add988182aabf9313ab40be38d7d%252Faider%2520thinking.png%3Falt%3Dmedia&#x26;width=300&#x26;dpr=3&#x26;quality=100&#x26;sign=5835ec7f1da8a601b771dbdfea58934d&#x26;sv=3" alt="DeepSeek-V3.2 Thinking Aider Benchmarks" data-size="original"><img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-b085c16c7f8351308229f1341846cbf1a2617d0a%252Faider%2520non.png%3Falt%3Dmedia&#x26;width=300&#x26;dpr=3&#x26;quality=100&#x26;sign=e40666b105bc49d445b4ba1d6b3d7249&#x26;sv=3" alt="Llama 4 5-shot MMLU Benchmarks" data-size="original">
{% endhint %}

You can also view real-world use-case benchmarks conducted by Benjamin Marie for LiveCodeBench v6, MMLU Pro etc.:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FhfO2gsbz2lWrZXg3ojyE%252FHCGBTzgboAASv_A.png%3Falt%3Dmedia%26token%3D7d6334ca-4f3c-4946-aacd-d55527375fce&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4e3d017962d731d39884f3c42ac7610e&#x26;sv=3" alt="" height="574" width="1078">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Ftbfnqq8ppzwFbeqPhnw0%252FHAfMRrrXQAALkQb.png%3Falt%3Dmedia%26token%3D9730d4e1-3d4a-4ae6-92bf-32aa6724ab86&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1c8da38becf960b15b2846639285574f&#x26;sv=3" alt="" height="371" width="600">

You can see how Unsloth's GGUFs performs better than the non-Unsloth quants despite being \~8GB smaller.

Detailed analysis of our benchmarks and evaluation further below.

### 💡 What's New in Dynamic v2.0? <a href="#whats-new-in-dynamic-v2.0" id="whats-new-in-dynamic-v2.0"></a>

* **Revamped Layer Selection for GGUFs + safetensors:** Unsloth Dynamic 2.0 now selectively quantizes layers much more intelligently and extensively. Rather than modifying only select layers, we now dynamically adjust the quantization type of every possible layer, and the combinations will differ for each layer and model.
* Current selected and all future GGUF uploads will utilize Dynamic 2.0 and our new calibration dataset. The dataset contains more than >1.5M **tokens** (depending on model) and comprise of high-quality, hand-curated and cleaned data - to greatly enhance conversational chat performance.
* Previously, our Dynamic quantization (DeepSeek-R1 1.58-bit GGUF) was effective only for MoE architectures. **Dynamic 2.0 quantization now works on all models (including MOEs & non-MoEs)**.
* **Model-Specific Quants:** Each model now uses a custom-tailored quantization scheme. E.g. the layers quantized in Gemma 3 differ significantly from those in Llama 4.
* To maximize efficiency, especially on Apple Silicon and ARM devices, we now also add Q4\_NL, Q5.1, Q5.0, Q4.1, and Q4.0 formats.

To ensure accurate benchmarking, we built an internal evaluation framework to match official reported 5-shot MMLU scores of Llama 4 and Gemma 3. This allowed apples-to-apples comparisons between full-precision vs. Dynamic v2.0, **QAT** and standard **imatrix** GGUF quants.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-fd0a92a2bea8efa37b71946ea934a22f00589f40%252Fkldivergence%2520graph.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4b6abad1b9222e3cb681367765d5c8cd&#x26;sv=3" alt="" height="1281" width="2563">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-76662317725a3b76fb1e5e33b586c86e712bee6f%252F5shotmmlu.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=7d5e15d21205745fd308935c77ad2403&#x26;sv=3" alt="" height="1400" width="2560">

All future GGUF uploads will utilize Unsloth Dynamic 2.0, and our Dynamic 4-bit safe tensor quants will also benefit from this in the future.

## 📊 Why KL Divergence? <a href="#why-kl-divergence" id="why-kl-divergence"></a>

<a href="https://arxiv.org/pdf/2407.09141" target="_blank">Accuracy is Not All You Need</a> showcases how pruning layers, even by selecting unnecessary ones still yields vast differences in terms of "flips". A "flip" is defined as answers changing from incorrect to correct or vice versa. The paper shows how MMLU might not decrease as we prune layers or do quantization,but that's because some incorrect answers might have "flipped" to become correct. Our goal is to match the original model, so measuring "flips" is a good metric.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-5a97c101b0df31fb49df20ce4241930897098cf8%252Fimage.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=dc014ad72855addcd6bb1323a01bfd8d&#x26;sv=3" alt="" height="942" width="1941">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-e4a60354ad8613b6f2361f63fa82c552e00fdda9%252Fimage.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=8a41a2137b5b93f3dbafbe4d2d737595&#x26;sv=3" alt="" height="776" width="1951">

{% hint style="info" %}
**KL Divergence** should be **one of the gold standards for reporting quantization errors** as per the research paper "Accuracy is Not All You Need". **Using perplexity is incorrect** since output token values can cancel out, so we must use KLD or harder benchmarks like [Aider](unsloth-dynamic-3.0-ggufs/unsloth-dynamic-ggufs-on-aider-polyglot.md).
{% endhint %}

The paper also shows that interestingly KL Divergence is highly correlated with flips, and so our goal is to reduce the mean KL Divergence whilst increasing the disk space of the quantization as less as possible.

## ⚖️ Calibration Dataset Overfitting <a href="#calibration-dataset-overfitting" id="calibration-dataset-overfitting"></a>

Most frameworks report perplexity and KL Divergence using a test set of Wikipedia articles. However, we noticed using the calibration dataset which is also Wikipedia related causes quants to overfit, and attain lower perplexity scores. We utilize <a href="https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8" target="_blank">Calibration\_v3</a> and <a href="https://gist.github.com/tristandruyen/9e207a95c7d75ddf37525d353e00659c/" target="_blank">Calibration\_v5</a> datasets for fair testing which includes some wikitext data amongst other data. **Also instruct models have unique chat templates, and using text only calibration datasets is not effective for instruct models** (base models yes). In fact most imatrix GGUFs are typically calibrated with these issues. As a result, they naturally perform better on KL Divergence benchmarks that also use Wikipedia data, since the model is essentially optimized for that domain.

To ensure a fair and controlled evaluation, we do not to use our own calibration dataset (which is optimized for chat performance) when benchmarking KL Divergence. Instead, we conducted tests using the same standard Wikipedia datasets, allowing us to directly compare the performance of our Dynamic 2.0 method against the baseline imatrix approach.

## 🔢 MMLU Replication Adventure <a href="#mmlu-replication-adventure" id="mmlu-replication-adventure"></a>

* Replicating MMLU 5 shot was nightmarish. We **could not** replicate MMLU results for many models including Llama 3.1 (8B) Instruct, Gemma 3 (12B) and others due to **subtle implementation issues**. Llama 3.1 (8B) for example should be getting \~68.2%, whilst using incorrect implementations can attain **35% accuracy.**

MMLU implementation issues

* Llama 3.1 (8B) Instruct has a MMLU 5 shot accuracy of 67.8% using a naive MMLU implementation. We find however Llama **tokenizes "A" and "\_A" (A with a space in front) as different token ids**. If we consider both spaced and non spaced tokens, we get 68.2% (+0.4%)
* Interestingly Llama 3 as per Eleuther AI's <a href="https://github.com/EleutherAI/lm-evaluation-harness/blob/main/lm_eval/tasks/llama3/instruct/mmlu/_continuation_template_yaml" target="_blank">LLM Harness</a> also appends **"The best answer is"** to the question, following Llama 3's original MMLU benchmarks.
* There are many other subtle issues, and so to benchmark everything in a controlled environment, we designed our own MMLU implementation from scratch by investigating <a href="https://github.com/hendrycks/test" target="_blank">github.com/hendrycks/test</a> directly, and verified our results across multiple models and comparing to reported numbers.

## ✨ Gemma 3 QAT Replication, Benchmarks <a href="#gemma-3-qat-replication-benchmarks" id="gemma-3-qat-replication-benchmarks"></a>

The Gemma team released two QAT (quantization aware training) versions of Gemma 3:

1. Q4\_0 GGUF - Quantizes all layers to Q4\_0 via the formula `w = q * block_scale` with each block having 32 weights. See <a href="https://github.com/ggml-org/llama.cpp/wiki/Tensor-Encoding-Schemes" target="_blank">llama.cpp wiki </a>for more details.
2. int4 version - presumably <a href="https://github.com/pytorch/ao/blob/main/torchao/quantization/README.md" target="_blank">TorchAO int4 style</a>?

We benchmarked all Q4\_0 GGUF versions, and did extensive experiments on the 12B model. We see the **12B Q4\_0 QAT model gets 67.07%** whilst the full bfloat16 12B version gets 67.15% on 5 shot MMLU. That's very impressive! The 27B model is mostly nearly there!

Metric1B4B12B27B

MMLU 5 shot

26.12%

55.13%

**67.07% (67.15% BF16)**

**70.64% (71.5% BF16)**

Disk Space

0.93GB

2.94GB

**7.52GB**

16.05GB

**Efficiency\***

1.20

10.26

**5.59**

2.84

We designed a new **Efficiency metric** which calculates the usefulness of the model whilst also taking into account its disk size and MMLU 5 shot score:

Efficiency=MMLU 5 shot score−25Disk Space GB\text{Efficiency} = \frac{\text{MMLU 5 shot score} - 25}{\text{Disk Space GB\}}

{% hint style="warning" %}
We have to **minus 25** since MMLU has 4 multiple choices - A, B, C or D. Assume we make a model that simply randomly chooses answers - it'll get 25% accuracy, and have a disk space of a few bytes. But clearly this is not a useful model.
{% endhint %}

On KL Divergence vs the base model, below is a table showcasing the improvements. Reminder the closer the KL Divergence is to 0, the better (ie 0 means identical to the full precision model)

QuantBaseline KLDGBNew KLDGB

IQ1\_S

1.035688

5.83

0.972932

6.06

IQ1\_M

0.832252

6.33

0.800049

6.51

IQ2\_XXS

0.535764

7.16

0.521039

7.31

IQ2\_M

0.26554

8.84

0.258192

8.96

Q2\_K\_XL

0.229671

9.78

0.220937

9.95

Q3\_K\_XL

0.087845

12.51

0.080617

12.76

Q4\_K\_XL

0.024916

15.41

0.023701

15.64

If we plot the ratio of the disk space increase and the KL Divergence ratio change, we can see a much clearer benefit! Our dynamic 2bit Q2\_K\_XL reduces KLD quite a bit (around 7.5%).

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-5b352d0449e723556e6e871396c2ee78ae8ec3dc%252Fchart%282%29.svg%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=0e8203802b79f8b73e3366a1848f9942&#x26;sv=3" alt="" height="371" width="600">

Truncated table of results for MMLU for Gemma 3 (27B). See below.

1. **Our dynamic 4bit version is 2GB smaller whilst having +1% extra accuracy vs the QAT version!**
2. Efficiency wise, 2bit Q2\_K\_XL and others seem to do very well!

QuantUnslothUnsloth + QATDisk SizeEfficiency

IQ1\_M

48.10

47.23

6.51

3.42

IQ2\_XXS

59.20

56.57

7.31

4.32

IQ2\_M

66.47

64.47

8.96

4.40

Q2\_K\_XL

68.70

67.77

9.95

4.30

Q3\_K\_XL

70.87

69.50

12.76

3.49

**Q4\_K\_XL**

**71.47**

**71.07**

**15.64**

**2.94**

**Google QAT**

**70.64**

**17.2**

**2.65**

<details>

<summary>Click here for Full Google's Gemma 3 (27B) QAT Benchmarks:</summary>

ModelUnslothUnsloth + QATDisk SizeEfficiency

IQ1\_S

41.87

43.37

6.06

3.03

IQ1\_M

48.10

47.23

6.51

3.42

IQ2\_XXS

59.20

56.57

7.31

4.32

IQ2\_M

66.47

64.47

8.96

4.40

Q2\_K

68.50

67.60

9.78

4.35

Q2\_K\_XL

68.70

67.77

9.95

4.30

IQ3\_XXS

68.27

67.07

10.07

4.18

Q3\_K\_M

70.70

69.77

12.51

3.58

Q3\_K\_XL

70.87

69.50

12.76

3.49

Q4\_K\_M

71.23

71.00

15.41

2.98

**Q4\_K\_XL**

**71.47**

**71.07**

**15.64**

**2.94**

Q5\_K\_M

71.77

71.23

17.95

2.58

Q6\_K

71.87

71.60

20.64

2.26

Q8\_0

71.60

71.53

26.74

1.74

**Google QAT**

**70.64**

**17.2**

**2.65**

</details>

## 🦙 Llama 4 Bug Fixes + Run <a href="#llama-4-bug-fixes--run" id="llama-4-bug-fixes--run"></a>

We also helped and fixed a few Llama 4 bugs:

*   Llama 4 Scout changed the RoPE Scaling configuration in their official repo. We helped resolve issues in llama.cpp to enable this <a href="https://github.com/ggml-org/llama.cpp/pull/12889" target="_blank">change here</a>

    <img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-7ff8229dfa96425f50c2c87f9ca988ef9cc99eff%252Fimage.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1ed3ad5feeebfa8e306ffba7163df87b&#x26;sv=3" alt="" height="630" width="2527">
* Llama 4's QK Norm's epsilon for both Scout and Maverick should be from the config file - this means using 1e-05 and not 1e-06. We helped resolve these in <a href="https://github.com/ggml-org/llama.cpp/pull/12889" target="_blank">llama.cpp</a> and <a href="https://github.com/huggingface/transformers/pull/37418" target="_blank">transformers</a>
* The Llama 4 team and vLLM also independently fixed an issue with QK Norm being shared across all heads (should not be so) <a href="https://github.com/vllm-project/vllm/pull/16311" target="_blank">here</a>. MMLU Pro increased from 68.58% to 71.53% accuracy.
*   <a href="https://x.com/WolframRvnwlf/status/1909735579564331016" target="_blank">Wolfram Ravenwolf</a> showcased how our GGUFs via llama.cpp attain much higher accuracy than third party inference providers - this was most likely a combination of the issues explained above, and also probably due to quantization issues.

    <img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fgit-blob-76c49d8c8e3e42f7407f431a2cede369f87878e4%252FGoC79hYXwAAPTMs.jpg%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=fb0dd224381c8f37782c758033411b74&#x26;sv=3" alt="" height="2187" width="4096">

As shown in our graph, our 4-bit Dynamic QAT quantization deliver better performance on 5-shot MMLU while also being smaller in size.

### Running Llama 4 Scout: <a href="#running-llama-4-scout" id="running-llama-4-scout"></a>

To run Llama 4 Scout for example, first clone llama.cpp:

Then download out new dynamic v 2.0 quant for Scout:

And and let's do inference!

{% hint style="success" %}
Read more on running Llama 4 here: <a href="https://docs.unsloth.ai/basics/tutorial-how-to-run-and-fine-tune-llama-4" target="_blank">https://docs.unsloth.ai/basics/tutorial-how-to-run-and-fine-tune-llama-4</a>
{% endhint %}

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Qwen3.5 GGUF Benchmarks</td><td><a href="https://unsloth.ai/docs/models/qwen3.5/gguf-benchmarks">https://unsloth.ai/docs/models/qwen3.5/gguf-benchmarks</a></td></tr><tr><td><strong>Next</strong></td><td>Dynamic 3.1 GGUFs</td><td><a href="unsloth-dynamic-3.0-ggufs/dynamic-3.1-ggufs.md">dynamic-3.1-ggufs.md</a></td></tr></tbody></table>

Last updated 15 days ago
