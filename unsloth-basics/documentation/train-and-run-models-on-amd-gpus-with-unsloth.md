# Train & run models on AMD GPUs with Unsloth

Unsloth now officially supports AMD hardware, making it easy to run, train, fine-tune, RL, and deploy models locally on AMD GPUs. Fully open source, [Unsloth](https://unsloth.ai/docs/desktop) runs on Windows, WSL, and Linux, supporting RDNA 1–4, Radeon RX 9000 and 7000 series GPUs, Instinct MI350 and MI300 data center GPUs, Vulkan, Strix Halo - powered Ryzen AI Max systems, and more.

We collaborated with <a href="https://www.amd.com/en/developer/resources/technical-articles/2026/train-and-run-models-on-amd-gpus-with-unsloth.html" target="_blank">AMD</a> and our community to enable up to 2x faster and 70% less VRAM training for all models with no accuracy loss. If you don't have a GPU, Unsloth still supports native AMD inference for [Qwen3.6](https://unsloth.ai/docs/models/qwen3.6), [Gemma 4](https://unsloth.ai/docs/models/gemma-4), DeepSeek-V4, GLM 5.2, DiffusionGemma, Kimi K2.7 and other models.

<a href="train-and-run-models-on-amd-gpus-with-unsloth.md#installing-unsloth-on-amd" class="button primary">Quickstart</a> <a href="train-and-run-models-on-amd-gpus-with-unsloth.md#id-2x-faster-training-and-50-more-accurate-tool-calls" class="button secondary">Features</a> <a href="https://github.com/unslothai/unsloth" class="button secondary">Github</a>

{% hint style="success" %}
**Sept 18 Update:** Added **RDNA 1, 2, Gorgon Halo, Vulkan support** + fixed not detecting GPUs on AMD GPUs. Better RDNA4, HIP / ROCm failure auto fixing and catching.
{% endhint %}

To install Unsloth on AMD, the easiest way is to download our [Desktop app](https://unsloth.ai/docs/desktop).

<a href="https://unsloth.ai/download/windows" class="button secondary">Download for Windows</a><a href="https://unsloth.ai/download/linux" class="button secondary">Download for Linux</a> For manual installation:

**MacOS, Linux, WSL:**

**Windows Powershell:**

```
irm https://unsloth.ai/install.ps1 | iex 
```

### ⭐ Features <a href="#features" id="features"></a>

Unsloth supports both inference and training for AMD, so if you don't have a GPU and only CPU, you can still run models with Unsloth. When using Unsloth, you get:

* [**Tool call healing**](https://unsloth.ai/docs/new/studio/chat#auto-healing-tool-calling) **for inference to increase accuracy by 50%**, unlimited free [web search](https://unsloth.ai/docs/new/studio/chat#advanced-web-search), HTML canvases, [**secure HTTPS deployment**](train-and-run-models-on-amd-gpus-with-unsloth.md#unsloth-on-phones-and-remote-https-tunneling) via Cloudflare and [Code Execution](https://unsloth.ai/docs/new/studio#execute-code--heal-tool-calling) all work.
* **Train Gemma 4 models in 8GB VRAM** or Qwen3.5 in 3GB VRAM. Triton kernels, math algorithms and memory tricks allow 70% less VRAM use for AMD with no accuracy loss.
* Up to **80% less VRAM usage for** [**reinforcement learning**](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide/grpo-long-context) such as GRPO. And weight sharing with vLLM to save 50% memory usage.
* Optimized support for **RDNA 3** and newer GPUs & data-center grade GPUs. Strix Halo is also optimized for Linux, WSL and Windows.
* [**Connect**](https://unsloth.ai/docs/integrations/unsloth-start) **your local models to any agent harness**: [Claude Code](how-to-run-local-llms-with-claude-code.md), [Codex](how-to-run-local-llms-with-openai-codex.md), [Hermes](https://unsloth.ai/docs/integrations/hermes-agent), [OpenClaw](https://unsloth.ai/docs/integrations/openclaw) and more.
* Support inference and training for nearly **all models**, including the latest [DeepSeek-V4](https://unsloth.ai/docs/models/deepseek-v4), [GLM-5.2](https://unsloth.ai/docs/models/glm-5.2), [Kimi-K2.7](https://unsloth.ai/docs/models/kimi-k2.7-code), [MiniMax M3](https://unsloth.ai/docs/models/minimax-m3), [DiffusionGemma](https://unsloth.ai/docs/models/diffusiongemma), [Inkling](https://unsloth.ai/docs/models/inkling) and more!
* AMD multi-GPU support + VRAM/RAM tracking. `llama.cpp` ROCm prebuilts are provided daily, so you always get the latest model updates!

DiffusionGemma running on AMD GPUs

### ⚡Quickstart <a href="#quickstart" id="quickstart"></a>

Unsloth auto installs the best ROCm builds for PyTorch, llama.cpp prebuilts, bitsandbytes, ROCm optimized kernels & Triton. We also ship our AMD optimizations and fixes together. You can read our more [detailed guide here](train-and-run-models-on-amd-gpus-with-unsloth.md#guide-to-using-unsloth-on-amd) for more details.

We made Unsloth installations seamless for Windows and WSL folks - but we generally recommend using Linux directly since it'll have the broadest support. Unsloth supports MacOS, Linux, [Windows](https://unsloth.ai/docs/get-started/install/windows-installation), [NVIDIA](https://unsloth.ai/docs/get-started/install/pip-install), Intel and CPU setups. See: [Unsloth Requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements). Updating are the same commands!

**MacOS, Linux, WSL:**

**Windows PowerShell:**

Unsloth will auto install ROCm, PyTorch, custom llama.cpp prebuilts and more!

#### Accessing Unsloth remotely <a href="#accessing-unsloth-remotely" id="accessing-unsloth-remotely"></a>

We also enabled [Cloudflare HTTPS tunneling](train-and-run-models-on-amd-gpus-with-unsloth.md#unsloth-on-phones-and-remote-https-tunneling) for free - so you can access Unsloth securely via HTTPS remotely.

Installing Unsloth on AMD Windows machines

#### 📥 Install Unsloth Notebooks & pip install <a href="#install-unsloth-notebooks-and-pip-install" id="install-unsloth-notebooks-and-pip-install"></a>

If you want plain Unsloth notebooks, see the general [AMD](https://unsloth.ai/docs/get-started/install/amd) install guide. Be sure to read[AMD](https://unsloth.ai/docs/get-started/install/amd) install guide! After you follow it for installing PyTorch and ROCm, then do:

#### ⏯️Unsloth Start <a href="#unsloth-start" id="unsloth-start"></a>

[Unsloth Start](https://unsloth.ai/docs/integrations/unsloth-start) lets you connect [Claude Code](how-to-run-local-llms-with-claude-code.md), [Codex](how-to-run-local-llms-with-openai-codex.md) and other agents to local models via the `unsloth start` command.

Start Unsloth, open your project folder, and run:

Replace `claude` with any agent below:

Claude Code running with Qwen3.5 locally.AgentCommand

Claude Code

`unsloth start claude`

OpenAI Codex

`unsloth start codex`

Hermes Agent

`unsloth start hermes`

OpenClaw

`unsloth start openclaw`

OpenCode

`unsloth start opencode`

Claude instances are all isolatedCodex running unsloth/gemma-4-E2B-it dynamic 4bit

### 📊 AMD Analysis <a href="#amd-analysis" id="amd-analysis"></a>

We brought many of our optimizations we made for non AMD GPUs over to make AMD GPUs shine! Getting AMD training to work on Windows devices and ensuring compatbility across nearly every AMD device was a lot of work but we're happy in the current state. We are still actively working on making AMD GPUs even better! Below are some analysis/benchmarks we conducted on a AMD MI300X.

#### Reinforcement learning: more accurate LoRA and QLoRA <a href="#reinforcement-learning-more-accurate-lora-and-qlora" id="reinforcement-learning-more-accurate-lora-and-qlora"></a>

During RL on AMD, Unsloth supports **weight sharing** with vLLM as introduced in [Memory Efficient RL](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide/memory-efficient-rl). We **halve memory usage** by directly accessing vLLM's allocation of the model.

During LoRA and QLoRA, we also do not do merging and demerging of the LoRA weights like below:

W=W+sABinference=XWW=W−sABW = W + sAB \\\ \text{inference} = XW \\\ W = W - sAB

The above causes issues as **IEEE floats are not associative due to rounding**. When W is in BF16, this causes subtle differences when subtracting as done in other RL engines. This means in IEEE land:

W≠(W+sAB)−(sAB)W \ne(W + sAB) - (sAB)

And when W is in bfloat16 with few mantissa bits, it **rounds small numbers to zero**. Since A and B are float32 during LoRA, this means W can drift over time after merging & demerging. Unsloth uses vLLM's LoRA path directly, so we avoid this. The base weights are never edited and will never drift.

#### Faster Reinforcement Learning <a href="#faster-reinforcement-learning" id="faster-reinforcement-learning"></a>

We benchmarked other setups with FA2 and vLLM co-located. Both use vLLM for generation, Unsloth pushes more of the step into generation while making training and roughly 2x faster.

All three benchmarks are reproducible: same seeds, same token budgets, and the loss curves match between the two stacks.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F31TQsJ8fBG7Vts7u37J8%252Fchart_grpo_combined.png%3Falt%3Dmedia%26token%3D719e2729-839e-4287-aa00-5e3b77e1ad7b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=f4afa52bb51362996c50eb73cb63c881&#x26;sv=3" alt="" height="1380" width="2440">

#### Faster & more memory efficient training <a href="#faster-and-more-memory-efficient-training" id="faster-and-more-memory-efficient-training"></a>

On Llama-3.1-8B LoRA SFT (batch 2 x grad-accum 4 x 2048 = 16,384 tokens/step, packed), Unsloth trains at 2.07 s/step vs 2.87 s/step for TRL + FA2, and peaks at 18.3 GB versus 24.3 GB. That is 1.39x faster and 1.33x less memory usage, with no change in accuracy. We plan to make this even better!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F1YySU2nLYyKoSyXh8lsi%252Fchart_llama8b_vram_over_time.png%3Falt%3Dmedia%26token%3D526b2488-315e-487b-8baa-ee71d5e1408a&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b39ca75ae1887be8f5b69ff85501e82f&#x26;sv=3" alt="" height="1320" width="2200">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FJQH7QTamM7zuK45NNnZY%252Fchart_llama8b_sft_efficiency.png%3Falt%3Dmedia%26token%3D81388e0a-e9ca-433d-9cca-1b32f406043b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d1a1f430bed1b96835d27e13be7aa082&#x26;sv=3" alt="" height="1160" width="2039">

The memory savings are not just a lower peak, they hold for the whole run. Sampling allocated VRAM every 0.1s, Unsloth stays flat and low the entire time, while other setups + FA2 spikes toward 22.8 GB on nearly every step and takes longer to finish (75s vs 56s for the same 25 steps).

### ✨Supported AMD Hardware <a href="#supported-amd-hardware" id="supported-amd-hardware"></a>

Unsloth’s AMD support focuses on popular consumer, workstation, and datacenter GPUs. Training, Unsloth Studio, and GGUF/llama.cpp inference support can vary by architecture, so the table below separates optimized support from compatibility paths.

ArchitectureSeriesgfxSupportPlatform

RDNA 4

Radeon™ RX 9000 Series

gfx1200, gfx1201

Full

Windows + WSL + Linux

RDNA 3.5

Ryzen AI 300 / Ryzen AI MAX (Strix Halo)

gfx1150, gfx1151, gfx1152

Full

Windows + WSL + Linux

RDNA 3

Radeon™ RX 7000 Series

gfx1100, gfx1101, gfx1102

Full

Windows + WSL + Linux

RDNA 2

Radeon™ RX 6000 Series

gfx1030, gfx1031, gfx1032, gfx1034

Full

Windows + WSL + Linux

RDNA 1

Radeon™ RX 5000 Series

gfx1010, gfx1012

Full

Windows + WSL + Linux

CDNA 4

Instinct™ MI350 Series GPUs

gfx950

Full

Linux only

CDNA 3

Instinct™ MI300 Series GPUs

gfx940, gfx941, gfx942

Full

Linux only

CDNA 2

Instinct™ MI200 Series GPUs

gfx90a

Full

Linux only

CDNA 1

Instinct™ MI100 Series GPUs

gfx908

Full

Linux only

### 🖥️ Guide to using Unsloth on AMD <a href="#guide-to-using-unsloth-on-amd" id="guide-to-using-unsloth-on-amd"></a>

After installation, you can open Unsloth Studio in your browser. From there, you can run and fine-tune local LLMs on AMD hardware automatically. See below for detailed install instructions:

<a href="https://unsloth.ai/docs/get-started/install/amd" class="button primary">AMD Install Guide</a> <a href="https://unsloth.ai/docs/new/studio/install" class="button primary">Install Unsloth Studio</a>

Select your model, dataset, and training settings to begin. For example, you can run QLoRA 4-bit fine-tuning on Gemma 4 12B with a context length of \~16k, LoRA rank 16, learning rate 0.0002, and 30 max steps.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F2GbvLBqN03qsvh5N9Uq1%252Fft%2520studio.png%3Falt%3Dmedia%26token%3D71fd643b-32f1-4f7f-8183-1e1fa97e80c0&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=abd917883abc5929d1a244bfb4888d72&#x26;sv=3" alt="" height="1125" width="1920">

Unsloth Studio’s fine-tuning screen is fully customizable, letting you configure your model, dataset, and training parameters. During training, Unsloth tracks progress in real time, including loss, RAM and VRAM usage, as well as support for multi-gpu. Once training starts you will see the progress plotted in real time.

After training, you can visit your history to see past and active training sessions. Select from any of your fine-tuned models to view past training logs:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FhATsVSzX50cDHFtnfRAN%252Fimage.png%3Falt%3Dmedia%26token%3Dce89695a-1579-4ae5-8423-e3ddace69f8e&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6e8c3eb9b52b5fad1d854a1de6101aa8&#x26;sv=3" alt="" height="1077" width="1182">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fxm20hpZ7TK1y3xrzN6vp%252Fimage.png%3Falt%3Dmedia%26token%3D77d9959c-4415-4f49-9413-684e83a3f4b8&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=bdb6b3a357cde864a879fdae2aa6c9de&#x26;sv=3" alt="" height="504" width="1304">

When training is complete, export your model as GGUF, merged model safetensors, or a LoRA Adapter for deployment with Hugging Face, llama.cpp, vLLM, or Unsloth. For GGUF exports, Unsloth uses AMD-aware llama.cpp ROCm prebuilts matched to your gfx architecture, with source compilation as a fallback when no prebuilt is available. Once export completes, you will see Export finished successfully. You can also push your model directly to the Hugging Face Hub.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FDVdUSCq0apPcx5mU2AYq%252Fimage.png%3Falt%3Dmedia%26token%3D481db1ed-bae7-44c5-976e-2f5e85f886b6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=bbe4b66a9fc633c584f21895a78a486d&#x26;sv=3" alt="" height="1029" width="1433">

Export your model to your preferred format and deploy it anywhere. After exporting, load your fine-tuned model from the Fine-tuned section of the model dropdown in New Chat or Recents.

Select your fine-tuned model from the dropdown and chat with it directly in Unsloth. You can now use your trained or downloaded models in New Chat, Recents, or Projects. Enable think, code, and search toggles for the best experience, and see the [Unsloth Studio Chat](https://unsloth.ai/docs/new/studio/chat) docs for more details.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FRcgOQ8zbfLAYhypopa0V%252Fimage.png%3Falt%3Dmedia%26token%3D393d9bb3-1eb7-4171-9dd3-ef0377a176d5&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=c8631972665d8fa6fd45d1160ae5c56f&#x26;sv=3" alt="" height="495" width="542">

And finally, you can chat with your newly fine-tuned model directly in Unsloth!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FCGaDuaOaNNzd6NrtpnD5%252Funsloth%2520studio%2520chat%2520screenshot.png%3Falt%3Dmedia%26token%3Dd179749f-f027-4ab4-8082-f1c87b8a59be&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=54aa1ac586d9fc2e6ca34c3ba635c1b3&#x26;sv=3" alt="" height="1462" width="2550">

You can also monitor throughput and generation tokens / s within the terminal just like vLLM logging. You will see `"gen_tok_s"` which is the tokens / s and `"prompt_tok_s"` which is prompt processing.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F0wOZYG4Y72hZInt9BBjk%252Fthroughput.png%3Falt%3Dmedia%26token%3D102dcc3a-75e6-4b7e-9631-4cd3115f7df9&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=cabbf9a886d7735debc2f60875398d4f&#x26;sv=3" alt="" height="591" width="2799">

### 📱Unsloth on phones and remote HTTPS tunneling <a href="#unsloth-on-phones-and-remote-https-tunneling" id="unsloth-on-phones-and-remote-https-tunneling"></a>

We added **free** Cloudflare HTTPS tunnels for Unsloth (similar to LM Link), so you can remotely chat / train models with Unsloth on your phone (iPhone, Android - any phone!) via a link or any other computer! This works on Mac, Linux, WSL and Windows devices.

* Train & finetune from your phone / **remotely with live training loss logs** - cancel or retrain!
* Chat in the browser from anywhere with tool calling and live streaming.
* Actual **interact-able HTML canvas** outputs right in your phone - play games made by LLMs!

Chat remotely!Live inference + tool callingRemote training logs!Run live HTML in the phone

To set it up, first in terminal after installing Unsloth, type `unsloth studio --secure` . Setup a password so no one unauthorized can access the HTTPS link!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FQfRsJGUWXMCGYczt1G0K%252Fsecure%2520login%2520password.png%3Falt%3Dmedia%26token%3D23f3976b-4e23-49da-a95c-e32fb53952f0&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b54a050645fd96c207fc52854a8b18e5&#x26;sv=3" alt="" height="168" width="2001">

Then in the logs - use the **green Cloudflare link** and enter this on our Phone or any remote device!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F5UifJGPRo0GfSbm8UeAG%252Fsecure%2520terminal%2520link.png%3Falt%3Dmedia%26token%3D8da77481-a380-4f26-af9f-c31342992d41&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=ccb0f9ee2bc6276b79e9a151bfc6015a&#x26;sv=3" alt="" height="894" width="2805">

And you're in! You can always monitor / cancel the live HTTPS served link by CTRL+C ing the terminal where Unsloth Studio was launched!

Edit inference settingsEdit temp, top\_p, ctx lengthCanvas auto renders HTML!

### ❓How AMD support was built for Unsloth <a href="#how-amd-support-was-built-for-unsloth" id="how-amd-support-was-built-for-unsloth"></a>

Unsloth’s custom kernels were ported to AMD in close collaboration with the AMD team. This required changes across the installer, hardware detection, runtime routing, monitoring, and prebuilt asset selection.

* **ROCm kernels:** HIP/Triton ports tuned for RDNA and CDNA, with architecture-specific precision, performance, and stability fixes. (<a href="https://github.com/unslothai/unsloth/pull/2520" target="_blank">#2520</a>)
* **4-bit training:** bitsandbytes-based QLoRA support for Radeon and CDNA GPUs. (<a href="https://github.com/unslothai/unsloth/pull/3748" target="_blank">#3748</a>)
* **Automatic setup:** robust AMD GPU detection and installation of the correct ROCm PyTorch wheel, including repair and platform safeguards. (<a href="https://github.com/unslothai/unsloth/pull/4770" target="_blank">#4770</a>)
* **Windows and Strix Halo:** native Windows ROCm installation, runtime compatibility patches, unified-memory reporting, and WSL support. (<a href="https://github.com/unslothai/unsloth/pull/5301" target="_blank">#5301</a>, <a href="https://github.com/unslothai/unsloth/pull/6227" target="_blank">#6227</a>)
* **ROCm inference:** architecture-specific llama.cpp prebuilts, source-build fallback, AMD VRAM detection, and monitoring. (<a href="https://github.com/unslothai/unsloth/pull/5172" target="_blank">#5172</a>)

### 🕐 Future work <a href="#future-work" id="future-work"></a>

Thanks so much to the AMD team for collaborating with us on making AMD work well! Upcoming priorities include:

* Continued development and engagement with the AMD team.
* Expanded hardware-backend CI/CD using AMD Strix Halo and Radeon Lab hardware.
* Support for new AMD GPU cards and architectures as they launch.
* Clearer multi-GPU guidance: AMD distributed training is currently Linux-only. On Linux, ROCm uses RCCL, so distributed training works. On Windows, AMD ROCm does not yet provide a GPU-collective backend, with GLOO/CPU-only support as of <a href="https://github.com/ROCm/TheRock/pull/5694" target="_blank">TheRock #5694</a>, use Linux if you plan to do AMD multi-GPU training.
* Further speed optimizations with respect to the ROCm stack.

### 💌 Thanks to AMD for collaborating! <a href="#thanks-to-amd-for-collaborating" id="thanks-to-amd-for-collaborating"></a>

Thanks so much to the AMD team and our amazing Unsloth community for collaborating with us on this release. We thank Strahinja Stamenkovic, Filip Jankovic, Iswarya Alex, Yue Yuan Bill He, Eda Zhou, Mahdi Ghodsi, Guruprasad and the entire AMD team for collaborating on making AMD support work great with Unsloth! Also huge thanks to community members: Nate, UBER6, AiwendilOfMirk..., Gene, Jimster480, VELICAN, Vintheboy, archmaker, BichonFriseMax, Calandracas, Chigoma333, Edd, electroglyph, jslowbell, mk 27B UD-, Satyam, snapcast3r, TotoMC for testing and debugging with us.

An easy way to use Unsloth on AMD is through <a href="https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html" target="_blank">AMD Developer Cloud</a>, with one-click notebooks powered by MI300X GPUs with 192GB VRAM. AMD also offers free credits through the <a href="https://www.amd.com/en/developer/ai-dev-program.html" target="_blank">AMD AI Developer Program</a>. To run an Unsloth notebook, use any AMD notebook from <a href="https://github.com/unslothai/notebooks" target="_blank">unslothai/notebooks</a> and swap the GitHub domain with the AMD Developer Cloud URL, since the notebook paths are the same.

Need help or want to share feedback? You can join our <a href="https://discord.com/invite/unsloth" target="_blank">Discord</a>, read the [AMD docs](https://unsloth.ai/docs/get-started/install/amd), open an issue or PR on <a href="https://github.com/unslothai/unsloth/issues" target="_blank">GitHub</a>, or post on our <a href="https://www.reddit.com/r/unsloth/" target="_blank">Reddit r/unsloth</a>.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Unsloth Dynamic NVFP4</td><td><a href="run-unsloth-dynamic-nvfp4-guide.md">run-unsloth-dynamic-nvfp4-guide.md</a></td></tr><tr><td><strong>Next</strong></td><td>MCP Server</td><td><a href="how-to-use-mcp-servers-with-local-llms/">how-to-use-mcp-servers-with-local-llms</a></td></tr></tbody></table>

Last updated 2 months ago
