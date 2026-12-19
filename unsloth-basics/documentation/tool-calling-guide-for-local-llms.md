# Tool Calling Guide for Local LLMs

Tool calling is when a LLM is allowed to trigger specific functions (like “search my files,” “run a calculator,” or “call an API”) by emitting a structured request instead of guessing the answer in text. You use tool calls because they make outputs **more reliable and up-to-date**, and they let the model **take real actions** (query systems, validate facts, enforce schemas) rather than hallucinating.

In this tutorial, you will learn how to use local LLMs via Tool Calling with Mathematical, story, Python code and terminal function examples. Inference is done locally via llama.cpp, llama-server and OpenAI endpoints.

Tool calling is automatically setup when you use [Unsloth Studio](https://unsloth.ai/docs/new/studio/chat#auto-healing-tool-calling). Just select your model and toggle on or off tool-calling.

See right for an example of tool-calling being automatically applied for [Gemma 4](https://unsloth.ai/docs/models/gemma-4). Unsloth also has self-healing tool-calling ensuring you always have working tool calls.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FstfdTMsoBMmsbQsgQ1Ma%252Flandscape%2520clip%2520gemma.gif%3Falt%3Dmedia%26token%3Deec5f2f7-b97a-4c1c-ad01-5a041c3e4013&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4c4aa3a765cc7bbddb8b66896c591ae6&#x26;sv=3" alt="" height="720" width="1280">

Our guide should work for nearly [any model](https://unsloth.ai/docs/get-started/unsloth-model-catalog) including:

* [**Qwen3**-Coder-Next](https://unsloth.ai/docs/models/qwen3-coder-next), [Qwen3-Coder](https://unsloth.ai/docs/models/qwen3-coder-how-to-run-locally), and other **Qwen** models
* [**GLM**-4.7](https://unsloth.ai/docs/models/glm-4.7), 4.6, [GLM-4.7-Flash](https://unsloth.ai/docs/models/glm-4.7-flash) and [**Kimi K2.5**](https://unsloth.ai/docs/models/kimi-k2.5), [Kimi K2 Thinking](https://unsloth.ai/docs/models/tutorials/kimi-k2-thinking-how-to-run-locally)
* [**DeepSeek**-V3.1](https://unsloth.ai/docs/models/tutorials/deepseek-v3.1-how-to-run-locally), DeepSeek-V3.2 and **MiniMax**
* [**gpt-oss**](https://unsloth.ai/docs/models/gpt-oss-how-to-run-and-fine-tune) and [**NVIDIA Nemotron** 3 Nano](https://unsloth.ai/docs/models/tutorials/nemotron-3) and [**Devstral** 2](https://unsloth.ai/docs/models/tutorials/devstral-2)

<a href="tool-calling-guide-for-local-llms.md#qwen3-coder-next-tool-calling" class="button primary">Qwen3-Coder-Next Tutorial</a> <a href="tool-calling-guide-for-local-llms.md#glm-4.7-flash--glm-4.7-calling" class="button secondary">GLM-4.7-Flash Tutorial</a>

### 🔨Tool Calling Setup <a href="#tool-calling-setup" id="tool-calling-setup"></a>

Our first step is to Obtain the latest `llama.cpp` on <a href="https://github.com/ggml-org/llama.cpp" target="_blank">GitHub here</a>. You can follow the build instructions below as well. Change `-DGGML_CUDA=ON` to `-DGGML_CUDA=OFF` if you don't have a GPU or just want CPU inference. **For Apple Mac / Metal devices**, set `-DGGML_CUDA=OFF` then continue as usual - Metal support is on by default.

```
apt-get update
apt-get install pciutils build-essential cmake curl libcurl4-openssl-dev -y
git clone https://github.com/ggml-org/llama.cpp
cmake llama.cpp -B llama.cpp/build \
    -DBUILD_SHARED_LIBS=OFF -DGGML_CUDA=ON
cmake --build llama.cpp/build --config Release -j --clean-first --target llama-cli llama-mtmd-cli llama-server llama-gguf-split
cp llama.cpp/build/bin/llama-* llama.cpp
```

In a new terminal (if using tmux, use CTRL+B+D), we create some tools like adding 2 numbers, executing Python code, executing Linux functions and much more:

We then use the below functions (copy and paste and execute) which will parse the function calls automatically and call the OpenAI endpoint for any model:

{% hint style="info" %}
In this example we're using Devstral 2, when switching a model, ensure you use the correct sampling parameters. You can view all of them in our [guides here](https://unsloth.ai/docs/models/tutorials).
{% endhint %}

Now we'll showcase multiple methods of running tool-calling for many different use-cases below:

### Writing a story: <a href="#writing-a-story" id="writing-a-story"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F04clxomfFQjhIKiS5FAY%252Fimage.png%3Falt%3Dmedia%26token%3D299279c9-cca6-48d6-ab74-523edef04160&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d6ee6433a884972d265cd10870136230&#x26;sv=3" alt="" height="448" width="2826">

### Mathematical operations: <a href="#mathematical-operations" id="mathematical-operations"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fi15WEhfSIPuFeZUWjrG1%252Fimage.png%3Falt%3Dmedia%26token%3D74818449-637b-442a-b1d6-aa72b09fb6b5&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=e95facdaf8bd37086ec4040a49d8e439&#x26;sv=3" alt="" height="439" width="2833">

### Execute generated Python code <a href="#execute-generated-python-code" id="execute-generated-python-code"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FDsfcIrunKtsZ2RXRrjBo%252Fimage.png%3Falt%3Dmedia%26token%3D6aa2ab38-7def-4792-a2dc-c663329a41ff&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=9dd3fb1cd0debdfca466b80d79f7bdbf&#x26;sv=3" alt="" height="524" width="2838">

### Execute arbitrary terminal functions <a href="#execute-arbitrary-terminal-functions" id="execute-arbitrary-terminal-functions"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FMhmXE34IBuR8H8SnuSMe%252Fimage%2520%283%29.png%3Falt%3Dmedia%26token%3D689114b7-5b50-41c9-8678-88f8f5da87a7&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=8652842a06ebff9374e63570b20b6dc2&#x26;sv=3" alt="" height="291" width="2304">

## 🌠 Qwen3-Coder-Next Tool Calling <a href="#qwen3-coder-next-tool-calling" id="qwen3-coder-next-tool-calling"></a>

In a new terminal, we create some tools like adding 2 numbers, executing Python code, executing Linux functions and much more:

We then use the below functions which will parse the function calls automatically and call OpenAI endpoint for any LLM:

Now we'll showcase multiple methods of running tool-calling for many different use-cases below:

#### Execute generated Python code <a href="#execute-generated-python-code-1" id="execute-generated-python-code-1"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F7fY3LSeNCjHXNjBwQkbI%252Fimage.png%3Falt%3Dmedia%26token%3D50eba62e-f8b2-424a-833b-be56696b4710&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=cffc95019c266a334b067afffc178390&#x26;sv=3" alt="" height="563" width="2825">

#### Execute arbitrary terminal functions <a href="#execute-arbitrary-terminal-functions-1" id="execute-arbitrary-terminal-functions-1"></a>

We confirm the file was created and it was!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FabplwVbEMlsCEJTmxzSA%252Fimage.png%3Falt%3Dmedia%26token%3Deb27f30a-c91e-4aec-8fb0-f4a35921d3db&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6edf44e239c2b88aa8c504037f11b541&#x26;sv=3" alt="" height="554" width="2786">

## ⚡ GLM-4.7-Flash + GLM 4.7 Calling <a href="#glm-4.7-flash--glm-4.7-calling" id="glm-4.7-flash--glm-4.7-calling"></a>

We first download [GLM-4.7](https://unsloth.ai/docs/models/tutorials/glm-4.7) or [GLM-4.7-Flash](https://unsloth.ai/docs/models/tutorials/glm-4.7-flash) via some Python code, then launch it via llama-server in a separate terminal (like using tmux). In this example we download the large GLM-4.7 model:

If you ran it successfully, you should see:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FqZCvBkQPi7GZj50pPHsJ%252Fimage.png%3Falt%3Dmedia%26token%3D2e97888a-fafe-4477-b99c-c7f3e2e316bf&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=c5eb5296d41be0e4e84f82583226f82e&#x26;sv=3" alt="" height="526" width="2837">

Now launch it via llama-server in a new terminal. Use tmux if you want:

And you will get:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FMIqGMOXIMvl68jzDfyWy%252Fimage.png%3Falt%3Dmedia%26token%3Dc5739da8-b9eb-4a31-9878-3f0d5f51416e&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d436ada8292efaea6ee1426e28afcfb1&#x26;sv=3" alt="" height="1259" width="2844">

Now in a new terminal and executing Python code, reminder to run [Tool Calling Setup](tool-calling-guide-for-local-llms.md#tool-calling-setup) We use GLM 4.7's optimal parameters of temperature = 0.7 and top\_p = 1.0

#### Tool Call for mathematical operations for GLM 4.7 <a href="#tool-call-for-mathematical-operations-for-glm-4.7" id="tool-call-for-mathematical-operations-for-glm-4.7"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FoFkZ20QOSGdzT4iz2SOB%252Fimage.png%3Falt%3Dmedia%26token%3De4ca30b0-dcec-4a26-b019-dd33f0600949&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=10840d2aab6195b21425c738a8668f7e&#x26;sv=3" alt="" height="641" width="2832">

#### Tool Call to execute generated Python code for GLM 4.7 <a href="#tool-call-to-execute-generated-python-code-for-glm-4.7" id="tool-call-to-execute-generated-python-code-for-glm-4.7"></a>

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FhS8sWtZwjwerElezCc2C%252Fimage.png%3Falt%3Dmedia%26token%3D39032ef8-386e-4837-8dd2-c552c80a3ee3&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=ca0dd49ab93e47b6aae6f1075a0197c2&#x26;sv=3" alt="" height="1141" width="2857">

### 📙 Devstral 2 Tool Calling <a href="#devstral-2-tool-calling" id="devstral-2-tool-calling"></a>

We first download [Devstral 2](https://unsloth.ai/docs/models/tutorials/devstral-2) via some Python code, then launch it via llama-server in a separate terminal (like using tmux):

If you ran it successfully, you should see:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FC9M5eNGefCpi3bLe0Kbw%252Fimage.png%3Falt%3Dmedia%26token%3D727c22d5-368f-45ad-b698-ccb84e3bbbbf&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=0c9fdd1fd2c2b7ca0823b09d557c8d81&#x26;sv=3" alt="" height="674" width="2808">

Now launch it via llama-server in a new terminal. Use tmux if you want:

You will see the below if it succeeded:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fo0VjjsMTBQCsfMNXcbYG%252Fimage.png%3Falt%3Dmedia%26token%3D3f0d9c51-1fd7-4d8d-9532-1a190f1b5830&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=cc650858e17daf30bf25a58f3088227a&#x26;sv=3" alt="" height="1206" width="2821">

We then call the model with the following message and with Devstral's suggested parameters of temperature = 0.15 only. Reminder to run [Tool Calling Setup](tool-calling-guide-for-local-llms.md#tool-calling-setup)

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Text-to-Speech Fine-tuning</td><td><a href="text-to-speech-tts-fine-tuning-guide.md">text-to-speech-tts-fine-tuning-guide.md</a></td></tr><tr><td><strong>Next</strong></td><td>Vision Fine-tuning</td><td><a href="vision-fine-tuning.md">vision-fine-tuning.md</a></td></tr></tbody></table>

Last updated 7 months ago
