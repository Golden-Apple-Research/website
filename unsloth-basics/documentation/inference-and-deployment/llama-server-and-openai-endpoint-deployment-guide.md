---
description: Deploying via llama-server with an OpenAI compatible endpoint
---

# llama-server & OpenAI endpoint Deployment Guide

We are going to deploy Devstral-2 - see [Devstral 2](https://unsloth.ai/docs/models/tutorials/devstral-2) for more details on the model.

Obtain the latest `llama.cpp` on <a href="https://github.com/ggml-org/llama.cpp" target="_blank">GitHub here</a>. You can follow the build instructions below as well. Change `-DGGML_CUDA=ON` to `-DGGML_CUDA=OFF` if you don't have a GPU or just want CPU inference. **For Apple Mac / Metal devices**, set `-DGGML_CUDA=OFF` then continue as usual - Metal support is on by default.

```
apt-get update
apt-get install pciutils build-essential cmake curl libcurl4-openssl-dev -y
git clone https://github.com/ggml-org/llama.cpp
cmake llama.cpp -B llama.cpp/build \
    -DBUILD_SHARED_LIBS=OFF -DGGML_CUDA=ON -DLLAMA_CURL=ON
cmake --build llama.cpp/build --config Release -j --clean-first --target llama-cli llama-mtmd-cli llama-server llama-gguf-split
cp llama.cpp/build/bin/llama-* llama.cpp
```

{% hint style="info" %}
When using `--jinja` llama-server appends the following system message if tools are supported: `Respond in JSON format, either with tool_call (a request to call tools) or with response reply to the user's request` . This sometimes causes issues with fine-tunes! See the <a href="https://github.com/ggml-org/llama.cpp/blob/12ee1763a6f6130ce820a366d220bbadff54b818/common/chat.cpp#L849" target="_blank">llama.cpp repo</a> for more details.
{% endhint %}

First download Devstral 2:

```
# !pip install huggingface_hub hf_transfer
import os
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"
from huggingface_hub import snapshot_download
snapshot_download(
    repo_id = "unsloth/Devstral-2-123B-Instruct-2512-GGUF",
    local_dir = "Devstral-2-123B-Instruct-2512-GGUF",
    allow_patterns = ["*UD-Q2_K_XL*", "*mmproj-F16*"],
)
```

To deploy Devstral 2 for production, we use `llama-server` In a new terminal say via tmux, deploy the model via:

When you run the above, you will get:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FJSTkWDCcHk5DI6otb72X%252Fimage.png%3Falt%3Dmedia%26token%3Db685008e-e9ad-4dea-8f1d-af3fdade8e3b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=dcf1c260f251d314bd183c5014cd1c15&#x26;sv=3" alt="" height="628" width="2827">

Then in a new terminal, after doing `pip install openai`, do:

Which will simply print 4. You can go back to the llama-server screen and you might see some statistics which might be interesting:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F6msFgOWJEWXEEgXvLRnr%252Fimage.png%3Falt%3Dmedia%26token%3D25fa1784-f671-4e0d-9bad-a4534525afb6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=3d269d4450d74b816a3280cba00e6874&#x26;sv=3" alt="" height="1183" width="2807">

For arguments like using speculative decoding, see <a href="https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md" target="_blank">https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md</a>

## ❔Llama-server quirks <a href="#llama-server-quirks" id="llama-server-quirks"></a>

*   When using `--jinja` llama-server appends the following system message if tools are supported: `Respond in JSON format, either with tool_call (a request to call tools) or with response reply to the user's request` . This sometimes causes issues with fine-tunes! See the <a href="https://github.com/ggml-org/llama.cpp/blob/12ee1763a6f6130ce820a366d220bbadff54b818/common/chat.cpp#L849" target="_blank">llama.cpp repo</a> for more details. You can stop this by using `--no-jinja` but then `tools` becomes unsupported. For example FunctionGemma by default uses:

    But because of llama-server appending an extra message, we get:

    We reported the issue to <a href="https://github.com/ggml-org/llama.cpp/issues/18323" target="_blank">https://github.com/ggml-org/llama.cpp/issues/18323</a> and llama.cpp developers are working on a fix! In the meantime, for all fine-tunes, please add the prompt specifically for tool calling!

## 🧰Tool Calling with llama-server <a href="#tool-calling-with-llama-server" id="tool-calling-with-llama-server"></a>

See [Tool Calling Guide](../tool-calling-guide-for-local-llms.md) on how to do tool calling!

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>SGLang</td><td><a href="sglang-deployment-and-inference-guide.md">sglang-deployment-and-inference-guide.md</a></td></tr><tr><td><strong>Next</strong></td><td>Run LLMs on your Phone</td><td><a href="how-to-run-and-deploy-llms-on-your-ios-or-android-phone.md">how-to-run-and-deploy-llms-on-your-ios-or-android-phone.md</a></td></tr></tbody></table>

Last updated 7 months ago
