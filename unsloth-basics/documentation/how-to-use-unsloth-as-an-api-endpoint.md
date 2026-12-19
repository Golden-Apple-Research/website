# How to use Unsloth as an API endpoint

You can run **local LLMs** with tools like [Claude Code](how-to-run-local-llms-with-claude-code.md) and [Codex](how-to-run-local-llms-with-openai-codex.md) by connecting those tools to Unsloth’s **OpenAI-compatible API endpoint**. This lets you run models like [Qwen](https://unsloth.ai/docs/models/qwen3.6) and [Gemma](https://unsloth.ai/docs/models/gemma-4) locally for agentic coding. Unsloth also has beneficial features such as self-healing **tool calling**, **code execution**, and **web search**.

Unsloth makes it easy to deploy a fast API inference endpoint that provides:

* [**Self-healing tool calling**](https://unsloth.ai/docs/new/studio/chat#auto-healing-tool-calling), which helps reduce broken or malformed tool calls by 50%
* [**Code execution**](https://unsloth.ai/docs/new/studio/chat#code-execution) support, allowing Bash and Python execution for more accurate code outputs.
* **Advanced** [**Web search**](https://unsloth.ai/docs/new/studio/chat#advanced-web-search) that visits and actually reads webpages to gather in-depth info.
* [**Automatic inference** settings](https://unsloth.ai/docs/new/studio/chat#auto-parameter-tuning) for GGUF models (temp, top-k etc.)

Models loaded in Unsloth (including GGUFs) are exposed as an **authenticated API** via `llama-server`. A long API key is generated for security reasons like how OpenAI provides one.

Your **local models** can then be used directly in your preferred AI agent, SDK, or chat client. Unsloth speaks two dialects on the same port. Both support streaming, tool calling (OpenAI `tools` / Anthropic `tools`), and vision inputs:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FgCthbL3uUmrNgxFBePK5%252Fimage.png%3Falt%3Dmedia%26token%3D060dbc41-6fd5-496d-ba00-0ba13fde86ff&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=193e3cecb4f60f919ad8977eaa5655d3&#x26;sv=3" alt="" height="841" width="988">

Whether your model is running through Unsloth’s inference or your own remote OpenAI-compatible endpoint, you can give it access to Unsloth’s full suite of tools, including web search, code execution, deep research, and more.

* **Anthropic-compatible `/v1/messages`** for Claude Code, OpenClaw, the Anthropic SDK, and any client that expects the Messages API.
* **OpenAI-compatible `/v1/chat/completions`** and **`/v1/responses`** for the OpenAI SDK, OpenCode, Cursor, Continue, Cline, Open WebUI, SillyTavern, and any OpenAI-compatible tool.

### ⚡ Quickstart <a href="#quickstart" id="quickstart"></a>

1

#### Download Unsloth <a href="#download-unsloth" id="download-unsloth"></a>

The easiest way to get started is by installing the [Unsloth Desktop](https://unsloth.ai/docs/desktop) app. It supports [MacOS](https://unsloth.ai/docs/get-started/install/mac), Linux, [Windows](https://unsloth.ai/docs/get-started/install/windows-installation), [NVIDIA](https://unsloth.ai/docs/get-started/install/pip-install), [AMD](https://unsloth.ai/docs/get-started/install/amd), Intel and CPU setups.

<a href="https://unsloth.ai/download" class="button primary">Download Unsloth</a>

* <a href="https://unsloth.ai/download/mac" target="_blank">Download for macOS</a>
* <a href="https://unsloth.ai/download/windows" target="_blank">Download for Windows</a>
* <a href="https://unsloth.ai/download/linux" target="_blank">Download for Linux</a>

Or, if you prefer manual installation:

**MacOS, Linux, WSL:**

```
curl -fsSL https://unsloth.ai/install.sh | sh
```

**Windows PowerShell:**

```
irm https://unsloth.ai/install.ps1 | iex
```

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

* **Create an API key.** Click your **Unsloth** avatar in the bottom-left → **Settings** → **API** → type a key name → **Create**. Copy the `sk-unsloth-…` value that appears. Unsloth only shows it once.
* **Point your client at Unsloth.** Use `http://localhost:PORT` as the base URL and your `sk-unsloth-…` key for auth. Jump to the recipe for your tool below.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FpAGvwjGD0iVMZKBoyu7m%252Fgreeennn.png%3Falt%3Dmedia%26token%3Dd17a5528-8375-444c-9aff-f9e9f7903bcd&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=a3410511eddef55858443f963e911cfb&#x26;sv=3" alt="" height="1600" width="2560">

### 🔑 Creating an API key <a href="#creating-an-api-key" id="creating-an-api-key"></a>

1. Open the sidebar, click your **Unsloth** avatar at the bottom-left.
2. Go to **Settings** → **API** (globe 🌐 icon).
3. Enter a friendly name (e.g. `claude-code-macbook`). Set an expiry (optional)
4. Click **Create**.
5. **Copy the key.** Unsloth stores only a hash and you won't be able to view it again.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FR7fhygHCl5RwG4P1MSoS%252Fimage.png%3Falt%3Dmedia%26token%3De2781a00-7fe5-4831-9fdb-a57234843b34&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=8dab7b3e61b010b00f8400a7b2deeefe&#x26;sv=3" alt="" height="841" width="988">

All keys start with the `sk-unsloth-` prefix. Revoke a key from the same page at any time. Requests made with a revoked key will fail with `401 Unauthorized`.

{% hint style="warning" %}
Treat your API key like a password. Anyone with the key and network access to your Unsloth instance can send requests to your loaded model.
{% endhint %}

### ⏳ Model Loading <a href="#model-loading" id="model-loading"></a>

1

#### Select Model <a href="#select-model" id="select-model"></a>

Before using the API, load a model from the **Select model** dropdown in the top-left corner of the Chat page.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FuZqd6tcZ5LgMSh4ZND5x%252Fexport-1778505117710-24fps.gif%3Falt%3Dmedia%26token%3D9defec95-5404-4654-9c33-67be967c9820&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=9dbeb02d664a821734b1f6d5b74a145a&#x26;sv=3" alt="" height="576" width="1024">

In this guide, we’ll use:

`unsloth/gemma-4-26B-A4B-it-GGUF` with the recommended `UD-Q4_K_XL` quantization.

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

### Unsloth run command <a href="#unsloth-run-command" id="unsloth-run-command"></a>

1. **Install or update Unsloth Studio.** Earlier versions don't expose the external API. See Installation.
2. **Load a GGUF model.** load a GGUF model using the run command. This will also load the UI on the default port. The endpoint URL and API Key will be printed out to the console , ready for you to be used with your client of choice.

Adjust settings as necessary.

#### Loading a model from the CLI <a href="#loading-a-model-from-the-cli" id="loading-a-model-from-the-cli"></a>

You can load a model and have an API key created for you automatically using the `unsloth` CLI tool. When the model finishes loading, the endpoint URL and API key are printed to your console. Copy them into your client of choice and you're ready to go.

#### Before you start <a href="#before-you-start" id="before-you-start"></a>

Make sure you're on a recent version of Unsloth Studio as earlier versions don't expose the external API. See [installation](https://unsloth.ai/docs/new/studio/install).

#### The quick way <a href="#the-quick-way" id="the-quick-way"></a>

Open a terminal and load a GGUF model:

This starts the server on the default port, loads the UI, and prints your endpoint URL and API key.

#### How the model name works <a href="#how-the-model-name-works" id="how-the-model-name-works"></a>

You can point at a model in a few different ways. Pick the one you find easiest:

### Tuning the run (optional) <a href="#tuning-the-run-optional" id="tuning-the-run-optional"></a>

You don't need any of this for a basic load, but `unsloth run` supports many llama-server runtime flags for customizing performance, memory usage, context length, generation behavior, networking, and tool access.

Additional flags are forwarded directly to the underlying inference server, and your values override Unsloth's defaults. If there are no settings/sampling flags set, Unsloth automatically selects the best/recommended settings for the model including context length, temperature etc.

#### Control reasoning behavior <a href="#control-reasoning-behavior" id="control-reasoning-behavior"></a>

Some reasoning-capable models support additional flags for controlling thinking and reasoning behavior.

Reasoning effort and flags depends on what the model supports.

#### Adjust generation behavior <a href="#adjust-generation-behavior" id="adjust-generation-behavior"></a>

Sampling settings control how creative, focused, or deterministic the model behaves during generation.

Lower temperature values usually produce more stable outputs, while top-p, top-k, min-p, and repeat penalty settings further control token selection and repetition.

#### Increase context length and CPU threads <a href="#increase-context-length-and-cpu-threads" id="increase-context-length-and-cpu-threads"></a>

Useful if you're working with large projects, long chats, or agent workflows that need more memory.

#### Expose the API on your local network <a href="#expose-the-api-on-your-local-network" id="expose-the-api-on-your-local-network"></a>

By default, Unsloth only runs locally on your machine. You can expose the API to other devices on your network by binding to `0.0.0.0`.

#### Enable or disable server-side tools <a href="#enable-or-disable-server-side-tools" id="enable-or-disable-server-side-tools"></a>

Control whether tools like web search and code execution are exposed by the inference server.

Unsloth supports most llama-server runtime flags, including context sizing, GPU layers, threading, sampling, networking, and tool configuration.

See the <a href="https://github.com/ggml-org/llama.cpp/tree/master/tools/server" target="_blank">llama-server</a> documentation for the full list of supported runtime flags.

#### **Server-side tool policy** <a href="#server-side-tool-policy" id="server-side-tool-policy"></a>

Server-side tools run web search, Python and terminal code on the host. Bind addresses do not affect tool policy.

**Defaults (without flags):**

* `unsloth run` / `unsloth studio run`: tools on, including on `0.0.0.0`. Requests can opt out with `"enable_tools": false`, as the UI does when tool toggles are off.
* `unsloth studio` / Desktop: per-request `enable_tools` controls access; omitted means off.

**Flags (both commands):**

* `--enable-tools`: forces tools on for OpenAI-compatible requests, overriding `"enable_tools": false`.
* `--disable-tools`: forces tools off on every endpoint; requests cannot override it. Use when exposing Unsloth or letting external agents run their own tools.
* `--yes` / `-y`: compatibility only. Tool policy never prompts.

**Anthropic-compatible** `/v1/messages`: requires `"enable_tools": true` or a built-in server tool such as `web_search`. Neither CLI defaults nor `--enable-tools` enable it alone. `--disable-tools` or `"enable_tools": false` disables it.

{% hint style="warning" %}
These tools execute code as your user. Keep your API key private: anyone with the key and network access can use enabled tools. Use `--disable-tools` when exposing Unsloth.
{% endhint %}

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZcUxtSPiIJ4cXqe3zCYg%252Funsloth_run_model.lossless.webp%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=bf1d70406c52b4e512e6e5e6b39c8836&#x26;sv=3" alt="" height="2160" width="3840">

### 🌐 Endpoints <a href="#endpoints" id="endpoints"></a>

Unsloth exposes its API on the port it started on, typically `http://localhost:8000` or `http://localhost:8888`.

Authenticate with an `Authorization: Bearer sk-unsloth-…` header on every request. Endpoint availability depends on your Unsloth version, backend, and model.

**Chat and text**

EndpointPurpose

`POST /v1/chat/completions`

OpenAI-compatible chat completions, including streaming and tool calling.

`POST /v1/responses`

OpenAI-compatible Responses API for Codex and other compatible clients.

`POST /v1/messages`

Anthropic-compatible Messages API for Claude Code, OpenClaw, and other compatible clients.

`POST /v1/completions`

Text completions without chat formatting. Requires a GGUF or MLX model.

For Responses requests, send conversation history in `input`. Server-managed history through `previous_response_id` or `conversation` is unsupported.

**Models, embeddings, and token counting**

EndpointPurpose

`GET /v1/models`

List loaded and locally available models. Check `loaded` to identify models currently in memory.

`GET /v1/models/{model_id}`

Get metadata for a model.

`GET /v1/props`

Read llama-server-compatible server properties.

`POST /v1/embeddings`

Generate embeddings using a loaded embedding GGUF or Unsloth’s configured embedding model.

`POST /v1/chat/count_tokens`

Count prompt tokens for OpenAI-format messages.

`POST /v1/messages/count_tokens`

Count input tokens for Anthropic-format messages.

**Images**

EndpointPurpose

`POST /v1/images/generations`

Generate images from a prompt using a supported diffusion model.

**Audio**

EndpointPurpose

`POST /v1/audio/speech`

OpenAI-compatible text-to-speech.

`POST /v1/audio/generate`

Generate speech from chat-format messages; returns base64 WAV audio.

`POST /v1/audio/transcriptions`

Transcribe an uploaded audio file.

`POST /v1/audio/translations`

Translate speech in an uploaded audio file to English.

`POST /v1/audio/inputs`

Upload audio for reuse. Send audio as the raw request body.

`POST /v1/audio/run`

Run an audio workflow, such as cloning, editing, conversion, music generation, or separation, depending on the model.

Stored audio inputs support `GET /v1/audio/inputs/{input_id}/file` and `DELETE /v1/audio/inputs/{input_id}`.

Manage saved voices through `GET` or `POST /v1/audio/voices`, `PATCH` or `DELETE /v1/audio/voices/{voice_id}`, and `GET /v1/audio/voices/{voice_id}/file`.

**Video**

EndpointPurpose

`POST /v1/videos`

Create a video generation job.

`GET /v1/videos`

List video jobs.

`GET /v1/videos/{video_id}`

Get a job’s status and metadata.

`GET /v1/videos/{video_id}/content`

Download a completed video.

`DELETE /v1/videos/{video_id}`

Delete a video job.

Image, audio, and video generation require models that support the requested task.

**Structured decisions**

EndpointPurpose

`POST /v1/systemone`

Answer structured questions using the Decision API.

Enable the Decision API in **Settings → API** and select a decision model first. Requests use `state` and named `questions`, with question types `noul`, `choice`, or `score`.

**Explore your local API**

Open `http://localhost:8888/docs` for Unsloth’s generated interactive API reference, or `/openapi.json` for its machine-readable schema. Replace `8888` with your Unsloth port.

This reference reflects your installed version and includes internal Unsloth routes. Some compatibility routes are hidden, and manually parsed request bodies may not have complete schemas.

See [Curl & HTTP](https://unsloth.ai/docs/integrations/connect-curl-and-http-to-unsloth) for request examples.

### 🖇️ Connecting your client <a href="#connecting-your-client" id="connecting-your-client"></a>

Unsloth enables you run local LLMs via most frameworks including [Claude Code](how-to-run-local-llms-with-claude-code.md), [Codex](how-to-run-local-llms-with-openai-codex.md), [OpenClaw](https://unsloth.ai/docs/integrations/openclaw), [OpenCode](https://unsloth.ai/docs/integrations/opencode) and more. Click the specific tools below for a guide:

[Claude Code](how-to-run-local-llms-with-claude-code.md)[OpenAI Codex](how-to-run-local-llms-with-openai-codex.md)[Curl & HTTP](https://unsloth.ai/docs/integrations/connect-curl-and-http-to-unsloth)[OpenClaw](https://unsloth.ai/docs/integrations/openclaw)[OpenCode](https://unsloth.ai/docs/integrations/opencode)[Python SDK](https://unsloth.ai/docs/integrations/connect-python-sdk-to-unsloth)

To reach this endpoint from another machine, launch with `unsloth studio --secure`. Unsloth stays bound to localhost and publishes itself on a free Cloudflare HTTPS URL; use that URL in place of `http://127.0.0.1:8888` as your client's base URL. Note that server-sent events do not survive a Cloudflare quick tunnel, so set `stream: false` when calling over one.

### 🧰 Tool calling <a href="#tool-calling" id="tool-calling"></a>

Both endpoints support function / tool calling in their native format, plus an Unsloth-specific shorthand for Unsloth's built-in tools.

**OpenAI-style tools:** send `tools` and `tool_choice` to `/v1/chat/completions` exactly as you would with OpenAI. Claude Code (via `/v1/messages`), opencode, Cursor, Continue, and Cline all work out of the box.

**Anthropic-style tools:** send `tools` (with `input_schema`) and `tool_choice` to `/v1/messages` exactly as you would with Claude.

Unsloth server side tools: Unsloth can execute Python, web search, and bash _server-side_ and stream the results back as `tool_result` events. Opt in by adding these extra fields to either endpoint:

The model sees each tool's output on its next turn. For deeper coverage (schemas, streaming events, chaining), see .

{% hint style="info" %}
If you're using the Anthropic `/v1/messages` endpoint, `tool_choice` maps cleanly: Anthropic `auto` → OpenAI `auto`, Anthropic `any` → OpenAI `required`, Anthropic `{type: "tool", name: "x"}` → OpenAI `{type: "function", function: {name: "x"}}`, Anthropic `none` → OpenAI `none`.
{% endhint %}

### 📈 API monitor <a href="#api-monitor" id="api-monitor"></a>

Every call through this endpoint is listed live in Unsloth, in two places:

The API monitor side panel opens itself in the corner as soon as API-key traffic arrives. It summarizes the active model, live requests, errors and average latency.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FqbcbkrU9tnkg5VCnDzCz%252Fimage.png%3Falt%3Dmedia%26token%3D733b2b37-4e57-48c6-b826-9f356d648344&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=448bb2965ad2b98a08ecf4482a8ff747&#x26;sv=3" alt="" height="387" width="433">

Press "Expand to full monitor" or go to Settings>API Monitor to navigate to the full **API** page where model loading, prompts, responses, token counts, time-to-first-token, throughput, and error messages are displayed in the monitor.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FfjIh57Mb278c072g27nk%252Fimage.png%3Falt%3Dmedia%26token%3D3a236c7c-1f00-430b-92f3-42799346aa3c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=0160c38a93b640c984a26c0ee5cd5d5d&#x26;sv=3" alt="" height="944" width="1142">

### ❔ Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

**`401 Unauthorized`** : either the `Authorization` header is missing or the key is wrong. Keys must be passed as `Authorization: Bearer sk-unsloth-…`. If you lost the key, create a new one from **Settings → API.** Unsloth doesn't show old keys after creation.

**`Lost connection to the model server`** : Unsloth couldn't reach the underlying llama.cpp server. Usually the model finished loading but crashed, or the model tab was closed inside Unsloth. Reload the model from **New Chat** and retry.

**Claude Code shows the default Anthropic model, not my local one** : check all three env vars are exported in the **same** shell where you run `claude`:

Then run `/model` inside Claude Code to confirm. On Windows PowerShell use `$env:ANTHROPIC_BASE_URL` etc.

**`stream: true` returns a single JSON blob instead of SSE** : make sure you're hitting the right path (`/v1/messages` or `/v1/chat/completions`) and that your HTTP client is actually consuming the response as a stream, not buffering it.

**I can't find the name of the model to add to opencode (or OpenClaw / any other client)** : ask Unsloth directly. `GET /v1/models` returns the exact model ID you need to plug into the client's "Model ID" field:

You'll get back a JSON payload of the form `{"data": [{"id": "gemma-4-26B-A4B-it-GGUF", ...}]}`. Copy the `id` value, that's the string opencode's **Model ID** field (left column) and OpenClaw's `models[].id` expect. The display name on the right is whatever you want users to see.

**Tool calls aren't executed** : The model needs to support tool calling for client-side tools (`tools` / `tool_choice`). For Unsloth's built-in tools, remember to set `enable_tools: true` **and** list the ones you want in `enabled_tools` (e.g. `["python", "web_search"]`).

* **My client reports a connection error.** Open the API monitor. No row for the call means it never reached Unsloth, compare your client's base URL against the **Base URL** shown at the top of that page.
* **The reply is cut short.** Check **Context used** on the request in the API monitor. Near 100%, or a stop reason of `length`, means the context window filled rather than the model failing.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Aider Polyglot Benchmarks</td><td><a href="unsloth-dynamic-3.0-ggufs/unsloth-dynamic-ggufs-on-aider-polyglot.md">unsloth-dynamic-ggufs-on-aider-polyglot.md</a></td></tr><tr><td><strong>Next</strong></td><td>Serve Models with HTTPS</td><td><a href="how-to-serve-local-llms-anywhere-secure-remote-access-with-cloudflare-and-unsloth.md">how-to-serve-local-llms-anywhere-secure-remote-access-with-cloudflare-and-unsloth.md</a></td></tr></tbody></table>

Last updated 15 days ago
