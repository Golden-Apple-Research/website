---
description: >-
  Learn how to set up vLLM endpoints to work with your chosen model. Review
  configuration and operations guidance for Runpod Serverless.
---

# Configure vLLM to work with your model

Most LLMs need specific configuration to run properly on vLLM. Default settings work for some models, but many require custom tokenization, attention mechanisms, or feature flags. Without the right settings, workers may fail to load or produce incorrect outputs. When deploying a model, check its Hugging Face README and the <a href="https://docs.vllm.ai/en/latest/usage/" target="_blank">vLLM documentation</a> for required settings.

## Environment variables <a href="#environment-variables" id="environment-variables"></a>

vLLM is configured using <a href="https://docs.vllm.ai/en/latest/configuration/engine_args/" target="_blank">command-line flags</a>. On Runpod, set these as [environment variables](vllm-environment-variables.md) instead. Convert flag names to uppercase with underscores. For example:

```
--tokenizer_mode mistral
```

Becomes:

```
TOKENIZER_MODE=mistral
```

### Example: Deploying Mistral <a href="#example-deploying-mistral" id="example-deploying-mistral"></a>

CLI command:

```
vllm serve mistralai/Ministral-8B-Instruct-2410 \
  --tokenizer_mode mistral \
  --config_format mistral \
  --load_format mistral \
  --enable-auto-tool-choice \
  --tool-call-parser mistral
```

Equivalent Runpod environment variables:

| Variable                  | Value                                  |
| ------------------------- | -------------------------------------- |
| `MODEL_NAME`              | `mistralai/Ministral-8B-Instruct-2410` |
| `TOKENIZER_MODE`          | `mistral`                              |
| `CONFIG_FORMAT`           | `mistral`                              |
| `LOAD_FORMAT`             | `mistral`                              |
| `ENABLE_AUTO_TOOL_CHOICE` | `true`                                 |
| `TOOL_CALL_PARSER`        | `mistral`                              |

## Model-specific configurations <a href="#model-specific-configurations" id="model-specific-configurations"></a>

Recommended environment variables for popular model families. Check your model’s documentation for exact requirements.

| Model family | Example model                             | Key environment variables                                                                                                        | Notes                                                                          |
| ------------ | ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Qwen3        | `Qwen/Qwen3-8B`                           | `ENABLE_AUTO_TOOL_CHOICE=true` `TOOL_CALL_PARSER=hermes`                                                                         | For AWQ/GPTQ versions, set `QUANTIZATION` accordingly.                         |
| OpenChat     | `openchat/openchat-3.5-0106`              | None required                                                                                                                    | Use `CUSTOM_CHAT_TEMPLATE` if default templates produce poor results.          |
| Gemma        | `google/gemma-3-1b-it`                    | None required                                                                                                                    | Requires `HF_TOKEN`. Set `DTYPE=bfloat16` for best results.                    |
| DeepSeek-R1  | `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` | `REASONING_PARSER=deepseek_r1`                                                                                                   | Enables reasoning mode for chain-of-thought outputs.                           |
| Phi-4        | `microsoft/Phi-4-mini-instruct`           | None required                                                                                                                    | `ENFORCE_EAGER=true` can resolve initialization issues on older CUDA versions. |
| Llama 3      | `meta-llama/Llama-3.2-3B-Instruct`        | `TOOL_CALL_PARSER=llama3_json` `ENABLE_AUTO_TOOL_CHOICE=true`                                                                    | Use `MAX_MODEL_LEN` to prevent KV cache from exceeding GPU VRAM.               |
| Mistral      | `mistralai/Ministral-8B-Instruct-2410`    | `TOKENIZER_MODE=mistral` `CONFIG_FORMAT=mistral` `LOAD_FORMAT=mistral` `TOOL_CALL_PARSER=mistral` `ENABLE_AUTO_TOOL_CHOICE=true` | Mistral models require specialized tokenizers.                                 |

## GPU selection <a href="#gpu-selection" id="gpu-selection"></a>

vLLM pre-allocates memory for its KV cache, so you need more VRAM than the minimum to load the model.

### VRAM estimation <a href="#vram-estimation" id="vram-estimation"></a>

* **FP16/BF16**: 2 bytes per parameter.
* **INT8**: 1 byte per parameter.
* **INT4 (AWQ/GPTQ)**: 0.5 bytes per parameter.
* **KV cache**: vLLM reserves 10-30% of remaining VRAM for concurrent requests.

| Model size           | Recommended GPUs    | VRAM      |
| -------------------- | ------------------- | --------- |
| **Small (<10B)**     | RTX 4090, A6000, L4 | 16-24 GB  |
| **Medium (10B-30B)** | A6000, L40S         | 32-48 GB  |
| **Large (30B-70B)**  | A100, H100, B200    | 80-180 GB |

### Troubleshooting memory issues <a href="#troubleshooting-memory-issues" id="troubleshooting-memory-issues"></a>

* **OOM errors**: Lower `GPU_MEMORY_UTILIZATION` from 0.90 to 0.85, or reduce `MAX_MODEL_LEN`.
* **Context window limits**: More context means more KV cache. A 7B model that OOMs at 32k context often runs fine at 16k.
* **Limited VRAM**: Use quantized models (AWQ/GPTQ) to reduce memory by 50-75%.

{% hint style="success" %}
For production workloads, select multiple GPU types in your [endpoint configuration](endpoint-settings.md) for hardware fallback.
{% endhint %}

## Additional resources <a href="#additional-resources" id="additional-resources"></a>

* <a href="https://docs.vllm.ai/projects/recipes/en/latest/index.html" target="_blank">vLLM recipes</a>: Step-by-step deployment guides.
* <a href="https://docs.mistral.ai/inference/deployment/local-deployment/vllm" target="_blank">Mistral + vLLM guide</a>.
* <a href="https://qwen.readthedocs.io/en/latest/deployment/vllm.html" target="_blank">Qwen + vLLM guide</a>.

Last modified on October 9, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/vllm/configuration.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/vllm/configuration" target="_blank">Raise issue</a>
