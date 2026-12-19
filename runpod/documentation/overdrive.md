---
description: >-
  Overdrive is on by default for supported models on Runpod Serverless, with up
  to 3.5x faster LLM token streaming.
---

# Overdrive

Overdrive is Runpod’s inference optimization engine for open-weight LLMs. It tunes how a model is served, so the same GPUs generate tokens faster. When you create a Serverless endpoint from a supported model, Overdrive applies the tuned settings for you, with nothing to configure and no code changes. For a limited time, Overdrive has no extra charge. Your endpoint is billed at normal [Serverless pricing](pricing-2.md).

## Supported models <a href="#supported-models" id="supported-models"></a>

Overdrive is on by default for the following models:

* Llama 3.1 8B Instruct.
* Qwen3-8B.
* Gemma 4 31B IT.
* gpt-oss-120b.

{% hint style="info" %}
Llama 3.1 8B Instruct is a gated model on Hugging Face. To deploy it, you need a Hugging Face account with approved access to the model and a Hugging Face access token.
{% endhint %}

Fine-tuned models, private models, and larger models aren’t covered by the default settings. See [Custom tuning](overdrive.md#custom-tuning).

## What Overdrive changes <a href="#what-overdrive-changes" id="what-overdrive-changes"></a>

Overdrive changes how the model is served, not the model weights you chose. It tunes the following:

* **Speculative decoding:** An EAGLE-3 draft head trained for each supported model proposes several tokens at once, and the main model verifies every one. Because the main model checks each drafted token, speculative decoding doesn’t change the output. It reaches the same result in fewer steps.
* **Prefix caching, memory allocation, and batching limits:** These are set for the model’s size and typical traffic, so the endpoint handles repeated prompts and concurrent requests without stalling.

The settings are saved on the endpoint, so they stay in place when workers scale up and down. Your endpoint stays pay-per-use and autoscaling like any other Serverless endpoint, and the endpoint API is unchanged. You can change these settings at any time. On a live endpoint, edit the [vLLM environment variables](vllm-environment-variables.md). Updating them relaunches the vLLM server with the new configuration.

## Use Overdrive <a href="#use-overdrive" id="use-overdrive"></a>

Overdrive applies when you create a new endpoint from a supported model using **Deploy LLM API** (Hugging Face) in the console. 1

Create a Serverless endpoint

Open the <a href="https://console.runpod.io/serverless/new-endpoint" target="_blank">new endpoint page</a> in the Runpod console and select **Deploy LLM API**.2

Choose a model marked Overdrive

Select one of the supported models marked **Overdrive**.3

Deploy the endpoint

Deploy as usual. Tuned settings apply automatically, for up to 3.5x faster token streaming on the same hardware, and you don’t need to change your code. Endpoints also accept [OpenAI-compatible requests](openai-api-compatibility.md), so existing OpenAI client code works by changing the base URL.

{% hint style="info" %}
Overdrive applies to new endpoints only. Existing endpoints keep their current settings. Overdrive settings are applied only when you launch an endpoint from **Deploy LLM API**. Endpoints created another way, such as from the Hub, don’t get them.
{% endhint %}

## Performance <a href="#performance" id="performance"></a>

Runpod benchmarked each supported model against stock vLLM settings on H100 SXM 80GB GPUs. The tests used four traffic patterns (chatbot, RAG, code generation, and long-form generation) with 300 requests each. The table shows the best result per model.

| Model                 | Token streaming    | Throughput         | End-to-end latency |
| --------------------- | ------------------ | ------------------ | ------------------ |
| Llama 3.1 8B Instruct | Up to 3.5x faster  | Up to 2.15x higher | Up to 2.26x faster |
| Qwen3-8B              | Up to 3.33x faster | Up to 2.45x higher | Up to 2.36x faster |
| Gemma 4 31B IT        | Up to 1.88x faster | Up to 1.63x higher | Up to 1.67x faster |
| gpt-oss-120b          | Up to 2.33x faster | Up to 1.72x higher | Up to 1.66x faster |

Across the tests, Overdrive delivered a median 36% lower cost per million output tokens, and MMLU scores stayed within 1% of baseline on average. For the full methodology, see the <a href="https://www.runpod.io/blog/overdrive-benchmarks" target="_blank">Overdrive benchmarks post</a>.

### Limitations <a href="#limitations" id="limitations"></a>

* Time to first token (TTFT) depends on the workload. It was up to 3.28x faster on gpt-oss-120b with prefill-heavy traffic, and 278 ms slower on Llama 3.1 8B code generation, where the full response still finished 4.4 seconds sooner.
* Speculative decoding helps most at low to moderate load. When batches are full, more of the gain comes from memory sizing, so expect smaller improvements on a fully saturated endpoint.
* The default settings are tuned for each model on common traffic patterns, not for your specific traffic.

## Custom tuning <a href="#custom-tuning" id="custom-tuning"></a>

Supported models are tuned for you automatically. If you run a fine-tuned or private model, a large model such as Kimi K3 or GLM, or a multi-node cluster, the Runpod team can benchmark your workload and tune Overdrive for it. <a href="https://ecykq.share.hsforms.com/2GviEnlrWQjyTzIsOteYJ_A" target="_blank">Talk to the team about custom tuning</a>.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Deploy a vLLM worker](deploy-vllm-on-runpod-serverless.md).
* [Send OpenAI-compatible requests to your endpoint](openai-api-compatibility.md).

Last modified on December 17, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/overdrive.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/overdrive" target="_blank">Raise issue</a>
