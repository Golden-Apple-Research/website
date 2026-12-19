---
description: Use open models with OpenAI Codex on your device locally.
---

# How to Run Local LLMs with OpenAI Codex

This step-by-step guide shows you how to connect open LLMs and APIs to OpenAI Codex **entirely locally**, complete with screenshots. Codex only needs a local endpoint that speaks the OpenAI Responses API. Run using any open model like Qwen, DeepSeek, Gemma, and more.

For this tutorial, we’ll use the open models: [Gemma 4](https://unsloth.ai/docs/models/gemma-4) and [Qwen3.5](https://unsloth.ai/docs/models/qwen3.5) which are strong agentic & coding models (works on 24GB RAM/unified mem device). For inference, we'll use <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth Studio</a> and <a href="https://github.com/ggml-org/llama.cpp" target="_blank">`llama.cpp`</a> enables you to run/serve LLMs on macOS, Linux, and Windows. You can swap in any other model, just update the model names in your scripts and Codex config.

<a href="how-to-run-local-llms-with-openai-codex.md#setup-codex" class="button primary">Setup Codex</a> <a href="how-to-run-local-llms-with-openai-codex.md#quickstart-tutorials" class="button primary">📖 Setup Local Model Tutorial</a>

For model quants, we'll use Unsloth [**Dynamic GGUFs**](./) so you can run quantized GGUF models while retaining as much accuracy as possible.

{% hint style="info" %}
Codex has changed quite a lot since Jan 2026. It now uses the <a href="https://platform.openai.com/docs/api-reference/responses" target="_blank">**OpenAI Responses API**</a> **exclusively**, and Chat Completions support has been deprecated. [Unsloth Studio](how-to-run-local-llms-with-openai-codex.md#unsloth-tutorial) supports both, so we'll use `wire_api = "responses"` throughout this guide.
{% endhint %}

### Setup Codex <a href="#setup-codex" id="setup-codex"></a>

<a href="https://github.com/openai/codex" target="_blank">Codex</a> is OpenAI's official coding agent that runs locally. While designed for ChatGPT, it supports **custom API endpoints**, which makes it work for local LLMs. We'll later point it to Unsloth Studio's `/v1/responses` endpoint once Unsloth is up.

{% tabs %}
{% tab title="Linux / WSL" %}
Run in your terminal:

```
apt update
sudo apt install nodejs npm -y
npm install -g @openai/codex
```
{% endtab %}

{% tab title="Windows" %}
Run in Windows Powershel:

```
winget install --id OpenAI.Codex
```

{% hint style="info" %}
**Prefer the Codex desktop app? Install from the Microsoft Store:**

```
winget install --id 9PLM9XGG6VKS --source msstore
```

Or via the <a href="https://apps.microsoft.com/detail/9plm9xgg6vks" target="_blank">Microsoft app Store</a>. The app reads the same `%USERPROFILE%\.codex\config.toml`, so the provider config we set up later applies either way.
{% endhint %}

{% hint style="info" %}
**Prefer WSL?** Open PowerShell as admin, run `wsl --install`, restart, then follow the Linux tab above inside Ubuntu. You'll need a small networking trick to reach Unsloth on the Windows host - see the WSL hint in Connect Codex to Unsloth.
{% endhint %}
{% endtab %}

{% tab title="MacOS" %}
Run in your terminal:

```
bash brew install --cask codex
```
{% endtab %}
{% endtabs %}

That's it for the install - **don't run `codex` yet**. Running it bare drops you into OpenAI's "Sign in with ChatGPT" picker (which is modal - there's no escape hatch). Once we wire up a local profile, `codex --oss --profile unsloth_api` or `codex --oss --profile llama_cpp` skips that screen entirely because custom providers default to `requires_openai_auth = false`. Start the local model server first, then launch Codex against it.

## 📖 Quickstart Tutorials <a href="#quickstart-tutorials" id="quickstart-tutorials"></a>

Before we begin, we firstly need to complete setup for the specific model you're going to use. We use [Unsloth](https://unsloth.ai/docs/new/studio) (a web UI) and llama.cpp which are open-source frameworks for running and serving LLMs on your Mac, Linux, Windows devices.

Before we begin, we firstly need to complete setup for the specific model you're going to use. We use [Unsloth](https://unsloth.ai/docs/new/studio) (a web UI) and llama.cpp which are open-source frameworks for running and serving LLMs on your Mac, Linux, Windows devices.

Unsloth also has unique self-healing [tool-calling](https://unsloth.ai/docs/new/studio/chat#auto-healing-tool-calling) and [web search](https://unsloth.ai/docs/new/studio/chat#code-execution) capabilities. See right for Claude Code connected to Unsloth:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FEGEKo6oPthjtSf0shavs%252F%24GITBOOK_LOCALHOST%24_8889_chat%2520%282%29.png%3Falt%3Dmedia%26token%3Dc59c7110-402c-4d21-96c5-cd96c921a184&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=0b7100a9e09d5e43c9c50ca3263a8867&#x26;sv=3" alt="" height="700" width="1025">

<a href="how-to-run-local-llms-with-openai-codex.md#unsloth-tutorial" class="button primary">🦥 Unsloth Tutorial</a> <a href="how-to-run-local-llms-with-openai-codex.md#llama.cpp-tutorial" class="button primary">🦙 llama.cpp Tutorial</a>

## 🦥 Unsloth Tutorial <a href="#unsloth-tutorial" id="unsloth-tutorial"></a>

For this tutorial, we will serve/connect local models to Claude Code via a UI by using <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth</a>. Unsloth works on Windows, WSL, Linux and MacOS.

* Search, download, [run GGUFs](https://unsloth.ai/docs/new/studio#run-models-locally) and safetensor models
* [**Self-healing** tool calling](https://unsloth.ai/docs/new/studio#execute-code--heal-tool-calling) + **web search**
* [**Code execution**](https://unsloth.ai/docs/new/studio#run-models-locally) (Python, Bash)
* [Automatic inference](https://unsloth.ai/docs/desktop#feature-deep-dive) parameter tuning (temp, top-p, etc.)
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

In Unsloth, open **Settings → API** to view or create your API key. If you start Unsloth headless with `unsloth run`, the key is also printed to the console as `sk-unsloth-...`.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FAZwaRmBVPpXA2SFhMGW9%252Fexport-1778506924396-30fps.gif%3Falt%3Dmedia%26token%3D96f3f1a7-fce4-4508-b1b0-e8b6294dc423&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1bd9028124a3f3fe0a8c484bb83f6a81&#x26;sv=3" alt="" height="576" width="1024">

Treat your API key like a password and avoid exposing it in screenshots or repositories.

### Optional: adjust runtime settings <a href="#optional-adjust-runtime-settings" id="optional-adjust-runtime-settings"></a>

You can pass additional runtime options when starting a model with `unsloth run`.

Reasoning-capable models can be started with `--reasoning on` or `--reasoning off`. The `-c` flag controls the available context window.

Use `-p` if you need the API to run on a different port.

{% hint style="info" %}
When driving an external coding agent, add `--disable-tools`. This switches Unsloth Studio to passthrough so the agent's own tools are forwarded and returned as tool calls for the agent to run, instead of Unsloth executing its built-in tools server-side.
{% endhint %}

For more advanced runtime configuration, see the main [API tuning](how-to-use-unsloth-as-an-api-endpoint.md#unsloth-run-command) section.

## ⚙️ Connect Codex <a href="#connect-codex" id="connect-codex"></a>

Now that we have setup the local LLM for Codex, we now configure Codex to work with your tool. You can either connect easily with `unsloth start` below or do it [manually](how-to-run-local-llms-with-openai-codex.md#connect-manually).

### ⚡ Run OpenAI Codex with `unsloth start` <a href="#run-openai-codex-with-unsloth-start" id="run-openai-codex-with-unsloth-start"></a>

To launch Codex directly with a model, run:

{% hint style="success" %}
If there are no settings/sampling flags set, Unsloth automatically selects the best/recommended settings for the model including context length, temperature etc.
{% endhint %}

With a GGUF model loaded in Unsloth Studio, open your project folder and run:

Unsloth creates an isolated Codex home and a Unsloth backed Responses provider for the launch. Your normal `~/.codex` configuration is left alone.

Codex state is temporary by default. Use `--persist` when you want to keep its Unsloth-managed configuration and sessions:

Codex connected to a local GGUF model through the Unsloth Studio Responses endpoint.

> Codex currently requires a GGUF model served through the `llama-server` backend.

See the complete `unsloth start` reference for model loading, persistence and all wrapper options.

The rest of this guide covers a fully manual Codex provider setup.

#### 🔌 Connect manually <a href="#connect-manually" id="connect-manually"></a>

This section is for manual setting up, it is the same whether you used Unsloth Studio, llama.cpp, or another OpenAI-compatible local server. Codex needs three values: the **API key**, the **base URL**, and the **model name**. The example below uses Unsloth Studio; for llama.cpp, use the same shape with the `llama_cpp` profile in the llama.cpp section.

1

#### **Configure the Unsloth provider** <a href="#configure-the-unsloth-provider" id="configure-the-unsloth-provider"></a>

Codex looks for `~/.codex/config.toml` on macOS/Linux/WSL or `%USERPROFILE%\.codex\config.toml` on Windows. Create or edit it:

Next, create a Codex profile for Unsloth:

{% hint style="info" %}
`model` must match the id your server reports at `GET http://localhost:8888/v1/models`. Unsloth Studio exposes the full repo id (for example `unsloth/gemma-4-26B-A4B-it-GGUF`). The llama.cpp section below uses `--alias "unsloth/gemma-4-26B-A4B"`, so use that shorter id when pointing Codex at llama-server instead.
{% endhint %}

{% hint style="info" %}
This config registers an `unsloth_api` Codex model provider, points it at Unsloth Studio, and sets `unsloth_api` as the default local provider for `codex --oss`. The separate `unsloth_api` profile selects the Unsloth provider and model only when you launch Codex with `--profile unsloth_api`, so your normal Codex setup is not changed. Codex reads the API key from an environment variable named `UNSLOTH_STUDIO_AUTH_TOKEN`. You'll set the real key in the next step.
{% endhint %}

FieldWhat it does

`base_url`

Your local server endpoint + `/v1`

`env_key`

**Name** of the env var Codex reads your API key from. This is not the key itself.

`wire_api`

`responses`. Codex now exclusively uses OpenAI's Responses API.

`requires_openai_auth`

`false` makes Codex skip the "Sign in with ChatGPT" screen for this provider. Default is already `false`, but be explicit.

`model`

The model ID your server exposes. Hit `GET <base_url>/models` to confirm the exact string.

`oss_provider`

Sets `unsloth_api` as the default local provider when launching Codex with `--oss`.

`requires_openai_auth`

`false` makes Codex skip the "Sign in with ChatGPT" screen for this provider.

{% hint style="warning" %}
OpenAI removed `wire_api = "chat"` support. Always use `wire_api = "responses"`. If you set `wire_api = "chat"`, Codex refuses to start with `` `wire_api = "chat"` is no longer supported. How to fix: set `wire_api = "responses"` in your provider config. ``
{% endhint %}

{% hint style="info" %}
You can create multiple profile files, one for each Unsloth model you swap between. Launch the one you want with `codex --profile <profile-name>`.
{% endhint %}

2

#### Set the API key env var <a href="#set-the-api-key-env-var" id="set-the-api-key-env-var"></a>

Use the same env var name you wrote in `env_key`. In the Unsloth Studio example above, `env_key = "UNSLOTH_STUDIO_AUTH_TOKEN"`, so set `UNSLOTH_STUDIO_AUTH_TOKEN` in the same terminal you will run Codex from:

If you renamed `env_key`, rename the variable in the commands too. For example, a llama.cpp profile that uses `env_key = "LLAMA_CPP_API_KEY"` needs `LLAMA_CPP_API_KEY`, not `UNSLOTH_STUDIO_AUTH_TOKEN`.

**Session vs Persistent:** the commands above apply to the current terminal only. To persist:

* **MacOS / Linux / WSL:** add the `export` line to `~/.bashrc` (bash) or `~/.zshrc` (zsh).
* **Windows:** run `setx UNSLOTH_STUDIO_AUTH_TOKEN "YOUR_TOKEN"` once, or add the `$env:` line to your PowerShell `$PROFILE`.

{% hint style="warning" %}
**Running Codex inside WSL with Unsloth on Windows?** WSL is a separate network namespace, so `localhost` from inside WSL doesn't reach Unsloth. Edit your `config.toml` to use the Windows host IP instead:

Then set `base_url = "http://<that-ip>:8888/v1"`. If you have WSL2 mirrored networking enabled (`.wslconfig` → `networkingMode=mirrored`), `localhost` works as on native Windows.
{% endhint %}

3

#### **Launch Codex** <a href="#launch-codex" id="launch-codex"></a>

{% hint style="info" %}
**First launch in a new directory** Codex asks _"Do you trust the contents of this directory?"_ - pick _Yes, continue._ This is the per-cwd trust prompt, not the ChatGPT login (that one is skipped because of \`requires\_openai\_auth = false\`). Subsequent launches in the same directory skip this prompt.
{% endhint %}

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FWLWGwxYFup5JCptPghfx%252Fimage.png%3Falt%3Dmedia%26token%3De47961e9-20b6-4ec7-adec-919c819dc740&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=e6dd5f1988f88a3786fd376b7c142baa&#x26;sv=3" alt="" height="762" width="2502">

{% hint style="info" %}
**Seeing `Model metadata for` unsloth/gemma-4-26B-A4B `not found. Defaulting to fallback metadata`?** Codex ships with a built-in table of context windows, tool support, and input modalities for OpenAI's own models. For anything else - it falls back to safe defaults. The warning fires once per session for every non-OpenAI slug. Everything still works, you can ignore it.

**To fix it:** add `model_context_window = 131072` to the top of `~/.codex/config.toml` so Codex uses Gemma 4's real 128K context instead of its fallback guess. For full control over tool support and input modalities too, point `model_catalog_json` inside `[profiles.unsloth_api]` at a JSON file containing a custom `ModelInfo` entry for your slug.
{% endhint %}

The `--profile unsloth_api` flag tells Codex to load `~/.codex/unsloth_api.config.toml`, which selects the Unsloth Studio provider and model. Add `--oss` to run through Codex's local OSS provider flow. The model name appears in Codex's status bar.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F0EDBeLBbGfnBbW2Osnh9%252Fimage.png%3Falt%3Dmedia%26token%3De96a4905-5816-4c12-bd4d-a3a41500ef29&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1bfdc49cd71b4a6fdd2cd9738cad10e7&#x26;sv=3" alt="" height="425" width="2367">

Add `--search` to enable web search:

To bypass all approval prompts **(BEWARE this will make Codex do and execute code however it likes without any approvals!)**:

### Try a real task <a href="#try-a-real-task" id="try-a-real-task"></a>

Try this prompt to install and run a simple Unsloth finetune:

and if we wait a little longer, you will see a successfully fine-tuned model with Unsloth!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FFPuzCCHWIIXwuvTloNDh%252Fexport-1778571001272-30fps.gif%3Falt%3Dmedia%26token%3D2bcaeaf1-a906-4169-b4ac-f17388ebaebb&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1ca0c9358839f535f82cff27408c9a30&#x26;sv=3" alt="" height="576" width="1024">

### Disconnect or revert <a href="#disconnect-or-revert" id="disconnect-or-revert"></a>

Launch Codex without `-p unsloth_api` and it'll use its default provider. Or delete the `[profiles.unsloth_api]` and `[model_providers.unsloth_api]` blocks from `~/.codex/config.toml`.

You can leave Unsloth Studio running or shut it down. It doesn't intercept anything when stopped.

### Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

SymptomLikely causeFix

`Model metadata for ... not found`

Non-OpenAI slug, no built-in metadata

Harmless warning. To silence the side-effects, set `model_context_window = 131072` in `~/.codex/config.toml`, or point

Codex says it's GPT

Codex injects an OpenAI-referencing system prompt; local models mirror it

Not a routing bug. Verify via Unsloth's activity panel. Override the system prompt to change self-report.

`Connection refused`

Unsloth isn't running or wrong port

Confirm Unsloth is up at `http://localhost:8888`; check `base_url` in `config.toml`

`wire_api = "chat" is no longer supported`

Legacy `wire_api = "chat"` in config

Switch to `wire_api = "responses"`

`model not found`

Model ID typo

`GET http://localhost:8888/v1/models` and copy the exact ID

OOM mid-generation

Context too large for VRAM

Reduce context in Unsloth **Settings → Inference**, or use a smaller quant

Codex shows "Sign in with ChatGPT" picker

Launched bare `codex` (no `--oss`)

Quit (Ctrl+C), then re-launch with `codex --oss --profile unsloth_api`. Custom providers skip that

Tool calling unreliable

Need self-healing fallback

Unsloth's <a href="file:///1382377/new/studio/#execute-code--heal-tool-calling" target="_blank">self-healing tool calls</a> are on by default

WSL: `Connection refused` to `localhost`

WSL network namespace

Use the Windows host IP in `base_url`, or enable WSL2 mirrored networking

## 🦙 Llama.cpp Tutorial <a href="#llama.cpp-tutorial" id="llama.cpp-tutorial"></a>

We can also use `llama.cpp` directly. We need to deploy `llama-server` which is an open-source framework for running and serving LLMs efficiently on Mac, Linux and Windows devices. The model will be served on **port 8001** with all agent tool calls routed through that single OpenAI-compatible endpoint.

{% hint style="info" %}
The llama.cpp endpoint will be on **port 8001** instead of `8888` (Unsloth Studio's default). Adjust your Codex `base_url` accordingly in `~/.codex/config.toml`.
{% endhint %}

1

#### **Install llama.cpp** <a href="#install-llama.cpp" id="install-llama.cpp"></a>

We need to install `llama.cpp` to deploy/serve local LLMs to use in Codex. We follow the official build instructions for correct GPU bindings and maximum performance. Change `-DGGML_CUDA=ON` to `-DGGML_CUDA=OFF` if you don't have a GPU or just want CPU inference. **For Apple Mac / Metal devices**, set `-DGGML_CUDA=OFF` then continue as usual - Metal support is on by default.

2

#### **Download and use models locally** <a href="#download-and-use-models-locally" id="download-and-use-models-locally"></a>

Download the model via the `hf` CLI (`pip install huggingface_hub hf_transfer`). We use the **UD-Q4\_K\_XL** quant for the best size/accuracy balance. You can find all Unsloth GGUF uploads in our <a href="file:///1382377/get-started/unsloth-model-catalog.md" target="_blank">Collection here</a>. If downloads get stuck, see <a href="https://hugging-face-hub-xet-debugging.md/" target="_blank">https://hugging-face-hub-xet-debugging.md</a>.

{% hint style="info" %}
**Want vision support?** Add `--include "*mmproj-BF16*"` to also pull the vision projector, then pass `--mmproj unsloth/gemma-4-26B-A4B-it-GGUF/mmproj-BF16.gguf` to `llama-server`. Codex itself is text-only, so this is optional.
{% endhint %}

{% hint style="success" %}
We used `unsloth/gemma-4-26B-A4B-it-GGUF`, but you can use anything like `unsloth/Qwen3.6-35B-A3B-GGUF` - see [Qwen3.6-35B-A3B](https://unsloth.ai/docs/models/qwen3.6).
{% endhint %}

3

#### **Start the Llama-server** <a href="#start-the-llama-server" id="start-the-llama-server"></a>

To deploy Gemma-4-26B-A4B for agentic workloads, we use `llama-server`. We apply Google's recommended sampling parameters (`temp 1.0`, `top_p 0.95`, `top_k 64`) and enable `--jinja` for proper tool calling support.

Run this command in a new terminal (use `tmux` or open a new terminal). The below should **fit comfortably in a 24GB GPU (RTX 4090)** at \~18GB. `--fit on` will also auto offload, but if you see bad performance, reduce `--ctx-size`.

{% hint style="info" %}
We used `--cache-type-k q8_0 --cache-type-v q8_0` for KV cache quantization to reduce VRAM use. If you see reduced quality, use `bf16` instead (`--cache-type-k bf16 --cache-type-v bf16`), but VRAM doubles.
{% endhint %}

{% hint style="success" %}
**Disabling thinking** can improve performance for agentic coding tasks. Gemma 4 enables thinking by default via the chat template - to disable it, add the following flag to the llama-server command:

**MacOS / Linux / WSL:**

`--chat-template-kwargs '{"enable_thinking":false}'`

**Windows PowerShell:**

`--chat-template-kwargs "{\"enable_thinking\":false}"`
{% endhint %}

4

#### **Point Codex at port 8001** <a href="#point-codex-at-port-8001" id="point-codex-at-port-8001"></a>

Edit your `~/.codex/config.toml` to use the llama-server port:

Then launch with the new profile:

Since llama-server doesn't require a real key, you can set the auth token to anything:

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Claude Code</td><td><a href="how-to-run-local-llms-with-claude-code.md">how-to-run-local-llms-with-claude-code.md</a></td></tr><tr><td><strong>Next</strong></td><td>Train your own Decision Model</td><td><a href="train-your-own-decision-model-with-unsloth.md">train-your-own-decision-model-with-unsloth.md</a></td></tr></tbody></table>

Last updated 15 days ago
