---
description: Guide to use open models with Claude Code on your local device.
---

# How to Run Local LLMs with Claude Code

This step-by-step guide shows you how to connect open LLMs and APIs to Claude Code entirely locally, complete with screenshots. Run using any open model like Qwen3.6, DeepSeek and Gemma.

For this tutorial, we’ll use the open models: [Gemma 4](https://unsloth.ai/docs/models/gemma-4) and [Qwen3.5](https://unsloth.ai/docs/models/qwen3.5) which are strong agentic & coding models (works on 24GB RAM/unified mem device).

For inference, we'll use <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth Desktop</a> and <a href="https://github.com/ggml-org/llama.cpp" target="_blank">`llama.cpp`</a> which enables you to run/serve LLMs on macOS, Linux, and Windows. You can use any other model. For model quants, we utilize Unsloth [Dynamic GGUFs](./) to run any quantized LLM, while retaining accuracy.

Claude Code running with Qwen3.5 locally.

<a href="how-to-run-local-llms-with-claude-code.md#claude-code-setup" class="button primary">Claude Code Setup</a> <a href="how-to-run-local-llms-with-claude-code.md#quickstart-tutorials" class="button primary">📖 Setup Local Model Tutorial</a>

## Claude Code Setup <a href="#claude-code-setup" id="claude-code-setup"></a>

Before setting up our local LLM, we need to install Claude Code. Claude Code is a terminal-based coding agent that understands your codebase and handles complex Git workflows using natural language.

{% tabs %}
{% tab title="macOS, Linux, WSL" %}
#### **Install Claude Code:** <a href="#install-claude-code" id="install-claude-code"></a>

Paste into your terminal to install Claude Code:

```
curl -fsSL https://claude.ai/install.sh | bash
```

After install, navigate to your project folder. Then type `claude` into the `shell` to begin.

```
cd ~/projects/my-project 
claude
```
{% endtab %}

{% tab title="Windows" %}
#### **Install Claude Code:** <a href="#install-claude-code-1" id="install-claude-code-1"></a>

Enter into `PowerShell` to install Claude Code:

```
irm https://claude.ai/install.ps1 | iex
```

After install, navigate to your project folder. Then type `claude` into the `powershell` to begin.

```
cd /path/to/your/project
claude
```

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F49Pt77DNcx9d50uwiXWy%252Fimage.png%3Falt%3Dmedia%26token%3Df1561255-861b-481d-9c75-824d5bf297a7&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b6dd100e6d6f1658b7a8e757b350514a&#x26;sv=3" alt="" height="658" width="2068">
{% endtab %}
{% endtabs %}

### 🕵️Fixing 90% slower inference in Claude Code <a href="#fixing-90-slower-inference-in-claude-code" id="fixing-90-slower-inference-in-claude-code"></a>

{% hint style="warning" %}
Claude Code recently prepends and adds a Claude Code Attribution header, which **invalidates the KV Cache, making inference 90% slower with local models**.
{% endhint %}

The attribution is a line prepended to the **start of the system prompt** (`x-anthropic-billing-header: cc_version=...; cch=...;`) whose value changes on every request, so the whole prompt prefix misses the KV cache each turn.

The simplest fix is to disable it inline when you launch Claude Code, so there is no file to edit:

```
claude --settings '{"env":{"CLAUDE_CODE_ATTRIBUTION_HEADER":"0","CLAUDE_CODE_ENABLE_TELEMETRY":"0"}}' --model unsloth/gemma-4-26B-A4B-it-GGUF
```

{% hint style="info" %}
Recent Claude Code releases also honor `export CLAUDE_CODE_ATTRIBUTION_HEADER=0`; older builds ignored the shell variable, so the `--settings` form above (or the settings file below) is the reliable choice.
{% endhint %}

To make it permanent, add `CLAUDE_CODE_ATTRIBUTION_HEADER` set to 0 inside `"env"` in `~/.claude/settings.json`. For example do `cat > ~/.claude/settings.json` then add the below (when pasted, do ENTER then CTRL+D to save it). If you have a previous `~/.claude/settings.json` file, just add `"CLAUDE_CODE_ATTRIBUTION_HEADER" : "0"` to the "env" section, and leave the rest of the settings file unchanged.

## 📖 Quickstart Tutorials <a href="#quickstart-tutorials" id="quickstart-tutorials"></a>

Before we begin, we firstly need to complete setup for the specific model you're going to use. We use [Unsloth](https://unsloth.ai/docs/new/studio) (a web UI) and llama.cpp which are open-source frameworks for running and serving LLMs on your Mac, Linux, Windows devices.

Unsloth also has unique self-healing [tool-calling](https://unsloth.ai/docs/new/studio/chat#auto-healing-tool-calling) and [web search](https://unsloth.ai/docs/new/studio/chat#code-execution) capabilities. See right for Claude Code connected to Unsloth:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F1s98Id9xclzwMfxjXw2O%252Funsloth%2520api%2520cropped.png%3Falt%3Dmedia%26token%3D64fac263-ca5b-4447-a740-41f58ec94904&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=515c07ea0b0a02007f8955affa4d41db&#x26;sv=3" alt="" height="904" width="1328">

<a href="how-to-run-local-llms-with-claude-code.md#connect-claude-code" class="button primary">Connect Claude Code</a> <a href="how-to-run-local-llms-with-claude-code.md#unsloth-tutorial" class="button primary">🦥 Unsloth Tutorial</a> <a href="how-to-run-local-llms-with-claude-code.md#llama.cpp-tutorial" class="button primary">llama.cpp Tutorial</a>

## 🦥 Unsloth Tutorial <a href="#unsloth-tutorial" id="unsloth-tutorial"></a>

For this tutorial, we will serve/connect local models to Claude Code via a UI by using <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth</a>. Unsloth works on Windows, WSL, Linux and MacOS.

* Search, download, [run GGUFs](https://unsloth.ai/docs/new/studio#run-models-locally) and safetensor models
* [**Self-healing** tool calling](https://unsloth.ai/docs/new/studio#execute-code--heal-tool-calling) + **web search**
* [**Code execution**](https://unsloth.ai/docs/new/studio#run-models-locally) (Python, Bash)
* [Automatic inference](https://unsloth.ai/docs/desktop#feature-deep-dive) parameter selection (temp, top-p, etc.)
* Fast CPU + GPU inference via llama.cpp
* [Train LLMs](https://unsloth.ai/docs/new/studio#no-code-training) 2x faster with 70% less VRAM

See below for install instructions:

Example of Qwen3.6 2-bit running in Unsloth.1

#### Download Unsloth <a href="#download-unsloth" id="download-unsloth"></a>

The easiest way to get started is by installing the [Unsloth Desktop](https://unsloth.ai/docs/desktop) app. It supports [MacOS](https://unsloth.ai/docs/get-started/install/mac), Linux, [Windows](https://unsloth.ai/docs/get-started/install/windows-installation), [NVIDIA](https://unsloth.ai/docs/get-started/install/pip-install), [AMD](https://unsloth.ai/docs/get-started/install/amd), Intel and CPU setups.

<a href="https://unsloth.ai/download" class="button primary">Download Unsloth</a>

* <a href="https://unsloth.ai/download/mac" target="_blank">Download for macOS</a>
* <a href="https://unsloth.ai/download/windows" target="_blank">Download for Windows</a>
* <a href="https://unsloth.ai/download/linux" target="_blank">Download for Linux</a>

Or, if you prefer manual installation:

**MacOS, Linux, WSL:**

**Windows PowerShell:**

2

#### Install <a href="#install" id="install"></a>

1. Open the Unsloth installer (`.dmg`, `.exe` files)
2. Drag Unsloth to Applications for Mac or complete setup for Windows.
3. Launch the app and wait for installation to complete

3

#### Choose a model <a href="#choose-a-model" id="choose-a-model"></a>

Open 'Select model' dropdown ontop or 'Model hub' tab, choose a model and a quantization that fits your device, then download it. Once it finishes, start chatting - no setup required.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FNCEVgKLJI0goPqjgcg9B%252Fmodel%2520hub%2520models.png%3Falt%3Dmedia%26token%3D533b5e3c-a901-4b33-963e-4a703cc9d5a6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=566b6b8f42c0fe1e356e98495f9c1991&#x26;sv=3" alt="" height="1080" width="1920">

4

#### Unsloth is now ready <a href="#unsloth-is-now-ready" id="unsloth-is-now-ready"></a>

To start chatting, type a message and press Enter.

* **Connect tools:** [Claude Code](how-to-run-local-llms-with-claude-code.md), [Codex](how-to-run-local-llms-with-openai-codex.md), web search, [MCP](how-to-use-mcp-servers-with-local-llms/) and more
* **Train models:** Fine-tune text, diffusion, embedding, and more
* **Generate media:** Create and train images, video, TTS locally

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FpAGvwjGD0iVMZKBoyu7m%252Fgreeennn.png%3Falt%3Dmedia%26token%3Dd17a5528-8375-444c-9aff-f9e9f7903bcd&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=a3410511eddef55858443f963e911cfb&#x26;sv=3" alt="" height="1600" width="2560">

### Model Loading + API Guide <a href="#model-loading--api-guide" id="model-loading--api-guide"></a>

1

#### Select Model <a href="#select-model" id="select-model"></a>

Before using the API, load a model from the **Select model** dropdown in the top-left corner of the Chat page.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FuZqd6tcZ5LgMSh4ZND5x%252Fexport-1778505117710-24fps.gif%3Falt%3Dmedia%26token%3D9defec95-5404-4654-9c33-67be967c9820&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=9dbeb02d664a821734b1f6d5b74a145a&#x26;sv=3" alt="" height="576" width="1024">

In this guide, we’ll use: `unsloth/gemma-4-26B-A4B-it-GGUF` with the recommended `UD-Q4_K_XL` quantization.

2

#### Test the Model <a href="#test-the-model" id="test-the-model"></a>

Before using the Client, send a quick message:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F2Ivilke0aJX8AHWDwSmr%252Fimage.png%3Falt%3Dmedia%26token%3D9f9380b9-f963-4861-a17b-fd0fe16684d4&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=bee6b0d8cc377858255bd1a688075f66&#x26;sv=3" alt="" height="465" width="1228">

{% hint style="info" %}
This confirms that the model loaded correctly and is ready to respond.
{% endhint %}

3

#### **Unsloth API key** <a href="#unsloth-api-key" id="unsloth-api-key"></a>

In Unsloth, open **Settings → API** to view or create your API key.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FAZwaRmBVPpXA2SFhMGW9%252Fexport-1778506924396-30fps.gif%3Falt%3Dmedia%26token%3D96f3f1a7-fce4-4508-b1b0-e8b6294dc423&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1bd9028124a3f3fe0a8c484bb83f6a81&#x26;sv=3" alt="" height="576" width="1024">

Treat your API key like a password and avoid exposing it in screenshots or repositories.

## ⚙️ Connect Claude Code <a href="#connect-claude-code" id="connect-claude-code"></a>

Now that we have setup the local LLM for Claude Code, we now configure Claude Code to work with your tool. You can either connect easily with `unsloth start` below or do it [manually](how-to-run-local-llms-with-claude-code.md#connect-manually).

### ⚡ Run Claude Code with `unsloth start` <a href="#run-claude-code-with-unsloth-start" id="run-claude-code-with-unsloth-start"></a>

To launch Claude directly with a model, run:

{% hint style="success" %}
If there are no settings/sampling flags set, Unsloth automatically selects the best/recommended settings for the model including context length, temperature etc.
{% endhint %}

With a model loaded in Unsloth Studio, open your project folder and run:

Claude Code running against the model loaded in Unsloth Studio.

Unsloth sets the local endpoint, API key, model and context length for this launch. Your normal Claude Code configuration is left alone.

Claude Code already keeps conversations in its normal session store, so `--persist` is not needed. Continue your latest session with:

See the complete `unsloth start` reference for loading a model from the command line, remote Unsloth servers and advanced options.

The rest of this guide covers the manual `llama.cpp` setup.

#### 🔌 Connect manually <a href="#connect-manually" id="connect-manually"></a>

If you prefer to set it up manually, you can start by setting the following environment variables. These variables will not persist between sessions by default.

{% tabs %}
{% tab title="MacOS, Linux, WSL" %}
**Config:** Set the local API URL:

Copy your key from Unsloth Studio → Settings → API (or from the console when you start it with `unsloth run`, where it is printed as `sk-unsloth-...`), then set it.

Also set an empty `ANTHROPIC_API_KEY` so Claude Code does not prompt for a cloud key:

Optional: Use the name of the model currently loaded in Unsloth as a default.

Use the full model id exactly as it appears in `GET http://localhost:8888/v1/models` (the same string you pass to `claude --model`).
{% endtab %}

{% tab title="Windows" %}
**Config:** Set the local API URL in Powershell:

Copy your key from **Unsloth Studio → Settings → API**, then set it:

**Optional:** Use the name of the model currently loaded in Unsloth to set as a default.

{% hint style="info" %}
Model name should be the model that is currently loaded in Unsloth Studio.
{% endhint %}
{% endtab %}
{% endtabs %}

### Start Claude Code <a href="#start-claude-code" id="start-claude-code"></a>

Start Claude Code with the model that is currently loaded in Unsloth.

We will use `gemma-4-26B-A4B-it-GGUF`, but you can use any Unsloth compatible model.

{% hint style="info" %}
For an extra speed boost on local models, you can also launch with `--bare --exclude-dynamic-system-prompt-sections`. See Optional: shrink the system prompt below.
{% endhint %}

Claude Code should open and display the selected model.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FilIbwzXF5WyEzHSTzNgj%252Fimage.png%3Falt%3Dmedia%26token%3D0dcd2039-3bf5-4e73-b761-a73b28543d3b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=8a60abe8a3bab194ba86d893f3392952&#x26;sv=3" alt="" height="862" width="2758">

{% hint style="warning" %}
See [Fixing 90% slower inference in Claude Code](how-to-run-local-llms-with-claude-code.md#fixing-90-slower-inference-in-claude-code) first to fix open models being 90% slower due to KV Cache invalidation.
{% endhint %}

Try this prompt to research and rank high-quality SFT datasets:

After you submit the prompt, the agent will search the web, evaluate findings, and write the final report. This may take a few minutes.

Some workflows may require you to approve actions or answer follow up prompts.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F1YVUcdNbQoPtje5RbbBp%252Fimage.png%3Falt%3Dmedia%26token%3Dc12e8f31-2698-41be-ab71-17f093f75b0c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b42ebae0c4f621e3bba56b11d1f703ca&#x26;sv=3" alt="" height="847" width="1637">

{% hint style="info" %}
Some workflows may require you to approve actions or answer follow-up prompts.
{% endhint %}

Once complete, the generated `sft_report.md` will look similar to this.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FWRvFItbYmBXgxebQKL8e%252Fimage.png%3Falt%3Dmedia%26token%3Dc0196814-5dc7-4c43-a2cc-29721704dff4&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b2f5902ecf82631b5f74a4f2c9ed267f&#x26;sv=3" alt="" height="1043" width="1500">

{% hint style="warning" %}
If you see `Unable to connect to API (ConnectionRefused)` , remember to unset `ANTHROPIC_BASE_URL` via `unset ANTHROPIC_BASE_URL`

If you find open models to be 90% slower, [see here first](how-to-run-local-llms-with-claude-code.md#fixing-90-slower-inference-in-claude-code) to fix KV cache being invalidated.
{% endhint %}

### Optional: shrink the system prompt <a href="#optional-shrink-the-system-prompt" id="optional-shrink-the-system-prompt"></a>

Claude Code was built for Anthropic's hosted models, so its default system prompt is large. On local models you can trim it for faster responses and better KV-cache reuse by adding two flags when you launch:

{% hint style="info" %}
`--bare` skips auto-discovery of hooks, skills, plugins, MCP servers and CLAUDE.md (Claude keeps Bash and file read/edit), and `--exclude-dynamic-system-prompt-sections` moves per-machine sections out of the prompt prefix. Both shrink the prompt and improve KV-cache reuse, which makes local models noticeably faster. They are optional and do not change the connection setup above.
{% endhint %}

### Optional: tune the Unsloth server <a href="#optional-tune-the-unsloth-server" id="optional-tune-the-unsloth-server"></a>

Claude Code uses the model running in Unsloth. You can customize how the server behaves when starting it.

{% hint style="warning" %}
Use `--disable-tools` when driving Claude Code (or any external coding agent). By default Unsloth Studio runs its own server-side tools, which swallows the agent's tool calls, so Claude Code answers but never edits files. `--disable-tools` switches to passthrough, so Claude Code's own Write/Edit/Bash tools are used.
{% endhint %}

Use `--reasoning off` to turn thinking off, or `--reasoning on` to turn it on for models that support reasoning.

This starts the server on `0.0.0.0:8888`, allowing other devices on your local network to connect.

Use `-p` to change which port the server runs on. Use `-H 0.0.0.0` if you want phones, laptops, or other devices on your network to connect.

For more advanced runtime configuration, see the main [API tuning](how-to-use-unsloth-as-an-api-endpoint.md#unsloth-run-command) section.

## 🦙 Llama.cpp Tutorial <a href="#llama.cpp-tutorial" id="llama.cpp-tutorial"></a>

Before we begin, we firstly need to complete setup for the specific model you're going to use. We use `llama.cpp` which is an open-source framework for running LLMs on your Mac, Linux, Windows etc. devices. Llama.cpp contains `llama-server` which allows you to serve and deploy LLMs efficiently. The model will be served on port 8001, with all agent tools routed through a single OpenAI-compatible endpoint.

#### Qwen3.5 Tutorial <a href="#qwen3.5-tutorial" id="qwen3.5-tutorial"></a>

We'll be using [Qwen3.5](https://unsloth.ai/docs/models/qwen3.5)-35B-A3B and specific settings for fast accurate coding tasks. If you don't have enough VRAM and want a **smarter** model, **Qwen3.5-27B** is a great choice, but it will be \~2x slower, or you can use other Qwen3.5 variants like 9B, 4B or 2B.

{% hint style="info" %}
Use Qwen3.5-27B if you want a **smarter** model or if you don't have enough VRAM. It will be \~2x slower than 35B-A3B however. Or you can use [**Qwen3-Coder-Next**](https://unsloth.ai/docs/models/qwen3-coder-next) which is fantastic if you have enough VRAM.
{% endhint %}

1

#### Install llama.cpp <a href="#install-llama.cpp" id="install-llama.cpp"></a>

We need to install `llama.cpp` to deploy/serve local LLMs to use in Claude Code etc. We follow the official build instructions for correct GPU bindings and maximum performance. Change `-DGGML_CUDA=ON` to `-DGGML_CUDA=OFF` if you don't have a GPU or just want CPU inference. **For Apple Mac / Metal devices**, set `-DGGML_CUDA=OFF` then continue as usual - Metal support is on by default.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F4DmycqgjxOz6TOQd9PLJ%252Fimage.png%3Falt%3Dmedia%26token%3Dc94db0b5-8e4a-4043-b2a3-c68bad93213e&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=121ba4cea3fe598727d55832083f0acb&#x26;sv=3" alt="" height="441" width="1815">

2

#### Download and use models locally <a href="#download-and-use-models-locally" id="download-and-use-models-locally"></a>

Download the model via `huggingface_hub` in Python (after installing via `pip install huggingface_hub hf_transfer`). We use the **UD-Q4\_K\_XL** quant for the best size/accuracy balance. You can find all Unsloth GGUF uploads in our [Collection here](https://unsloth.ai/docs/get-started/unsloth-model-catalog). If downloads get stuck, see [Hugging Face Hub, XET debugging](troubleshooting-and-faqs/hugging-face-hub-xet-debugging.md)

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FRfXofrNzl1ypjfMTz15o%252Fimage.png%3Falt%3Dmedia%26token%3D8009de90-cd11-46ed-85b5-fca5c07b66fc&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=74b938abe4882dbe04ae0cd183856d0e&#x26;sv=3" alt="" height="310" width="2666">

{% hint style="success" %}
We used `unsloth/Qwen3.5-35B-A3B-GGUF` , but you can use another variant like 27B or any other model like `unsloth/`[`Qwen3-Coder-Next`](https://unsloth.ai/docs/models/qwen3-coder-next)`-GGUF`.
{% endhint %}

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FxlIrQGQ0cevb1ckkSFy5%252Fimage.png%3Falt%3Dmedia%26token%3Db1a42562-927a-4ad2-85f8-29c2993c46aa&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=84fdff346c9cc64d63b644971114edcf&#x26;sv=3" alt="" height="518" width="2797">

3

#### Start the Llama-server <a href="#start-the-llama-server" id="start-the-llama-server"></a>

To deploy Qwen3.5 for agentic workloads, we use `llama-server`. We apply [Qwen's recommended sampling parameters](https://unsloth.ai/docs/models/qwen3.5#recommended-settings) for thinking mode: `temp 0.6`, `top_p 0.95` , `top-k 20`. Keep in mind these numbers change if you use non-thinking mode or other tasks.

Run this command in a new terminal (use `tmux` or open a new terminal). The below should **fit perfectly in a 24GB GPU (RTX 4090) (uses 23GB)** `--fit on` will also auto offload, but if you see bad performance, reduce `--ctx-size` .

{% hint style="info" %}
We used `--cache-type-k q8_0 --cache-type-v q8_0` for KV cache quantization for less VRAM usage. For full precision, use `--cache-type-k bf16 --cache-type-v bf16` .Note bf16 KV Cache might be slightly slower on some machines.
{% endhint %}

{% hint style="success" %}
You can also disable thinking for Qwen3.5 which can improve performance for agentic coding stuff. To disable thinking with llama.cpp add this to the llama-server command:

`--chat-template-kwargs "{\"enable_thinking\": false}"`

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F373wtRRbMcobtjV5e6xf%252Fkerkekke.png%3Falt%3Dmedia%26token%3D2cd3b8c7-93b6-41cb-8bce-41f1aee819eb&#x26;width=300&#x26;dpr=3&#x26;quality=100&#x26;sign=03cbb845fd047eb837ff96c14721703a&#x26;sv=3" alt="" data-size="original">
{% endhint %}

### Start Claude Code with llama-server <a href="#start-claude-code-with-llama-server" id="start-claude-code-with-llama-server"></a>

{% hint style="success" %}
We used `unsloth/GLM-4.7-Flash-GGUF` , but you can use anything like `unsloth/Qwen3.6-27B-GGUF`.
{% endhint %}

{% hint style="warning" %}
See [Fixing 90% slower inference in Claude Code](how-to-run-local-llms-with-claude-code.md#fixing-90-slower-inference-in-claude-code) first to fix open models being 90% slower due to KV Cache invalidation.
{% endhint %}

Navigate to your project folder (`mkdir project ; cd project`) and run:

To use Qwen3.6-35B-A3B, simply change it to:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fnyc5BnXQiXPRZnyuYZt3%252Fimage.png%3Falt%3Dmedia%26token%3D72011cb6-abed-4a41-99b0-104ef5d0111f&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=e6abb4560db351ce1e86202214817a74&#x26;sv=3" alt="" height="701" width="2831">

To set Claude Code to execute commands without any approvals do **(BEWARE this will make Claude Code do and execute code however it likes without any approvals!)**

Try this prompt to install and run a simple Unsloth finetune:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FBkpEsVssYZG9wHvvWMRH%252Fimage.png%3Falt%3Dmedia%26token%3De1a8283f-49ed-4b78-8052-d8970f069d5b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6fde277217b3d9efce8dec0770696acc&#x26;sv=3" alt="" height="1267" width="2840">

After waiting a bit, Unsloth will be installed in a venv via uv, and loaded up:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FHATFwDrR1gP44XFbzWcv%252Fimage.png%3Falt%3Dmedia%26token%3D6ff63733-686d-4b08-bdd5-66a6fa4aa34c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b869021b851634f867fdb57d53acf2db&#x26;sv=3" alt="" height="1233" width="2793">

and finally you will see a successfully finetuned model with Unsloth!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZjQ6askaixcYOMrr2qMi%252Fimage.png%3Falt%3Dmedia%26token%3De0e0047d-b6a2-421f-a86b-68e093a3a17a&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=b6ce976bdd397a31ff26c49bb37a749c&#x26;sv=3" alt="" height="1332" width="2833">

{% hint style="warning" %}
If you see `Unable to connect to API (ConnectionRefused)` , remember to unset `ANTHROPIC_BASE_URL` via `unset ANTHROPIC_BASE_URL`

If you find open models to be 90% slower, [see here first](how-to-run-local-llms-with-claude-code.md#fixing-90-slower-inference-in-claude-code) to fix KV cache being invalidated.
{% endhint %}

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Fine-tuning Video Models</td><td><a href="fine-tuning-video-models-with-lora-locally.md">fine-tuning-video-models-with-lora-locally.md</a></td></tr><tr><td><strong>Next</strong></td><td>OpenAI Codex</td><td><a href="how-to-run-local-llms-with-openai-codex.md">how-to-run-local-llms-with-openai-codex.md</a></td></tr></tbody></table>

Last updated 15 days ago
