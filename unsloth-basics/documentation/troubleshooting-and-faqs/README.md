---
description: Tips to solve issues, and frequently asked questions.
---

# ⚠️Troubleshooting & FAQs

If you're still encountering any issues with versions or dependencies, please use our [Docker image](https://unsloth.ai/docs/get-started/install/docker) which will have everything pre-installed.

{% hint style="success" %}
**Try always to update Unsloth if you find any issues.**

`pip install --upgrade --force-reinstall --no-cache-dir --no-deps unsloth unsloth_zoo`
{% endhint %}

### Fine-tuning a new model not supported by Unsloth? <a href="#fine-tuning-a-new-model-not-supported-by-unsloth" id="fine-tuning-a-new-model-not-supported-by-unsloth"></a>

Unsloth works with any model supported by `transformers`. If a model isn’t in our uploads or doesn’t run out of the box, it’s usually still supported, some newer models may just need a small manual tweak due to our optimizations.

In most cases, you can enable compatibility by setting `trust_remote_code=True` in your fine-tuning script. Here’s an example using [DeepSeek-OCR](https://unsloth.ai/docs/models/tutorials/deepseek-ocr-how-to-run-and-fine-tune):

### Running in Unsloth works well, but after exporting & running on other platforms, the results are poor <a href="#running-in-unsloth-works-well-but-after-exporting-and-running-on-other-platforms-the-results-are-poo" id="running-in-unsloth-works-well-but-after-exporting-and-running-on-other-platforms-the-results-are-poo"></a>

You might sometimes encounter an issue where your model runs and produces good results on Unsloth, but when you use it on another platform like Ollama or vLLM, the results are poor or you might get gibberish, endless/infinite generations _or_ repeated output&#x73;**.**

* The most common cause of this error is using an **incorrect chat template.** It’s essential to use the SAME chat template that was used when training the model in Unsloth and later when you run it in another framework, such as llama.cpp or Ollama. When inferencing from a saved model, it's crucial to apply the correct template.
* It might also be because your inference engine adds an unnecessary "start of sequence" token (or the lack of thereof on the contrary) so ensure you check both hypotheses!
* **Use our conversational notebooks to force the chat template - this will fix most issues.**
  * Qwen-3 14B Conversational notebook <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(14B)-Reasoning-Conversational.ipynb" target="_blank">**Open in Colab**</a>
  * Gemma-3 4B Conversational notebook <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma3_(4B).ipynb" target="_blank">**Open in Colab**</a>
  * Llama-3.2 3B Conversational notebook <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Llama3.2_(1B_and_3B)-Conversational.ipynb" target="_blank">**Open in Colab**</a>
  * Phi-4 14B Conversational notebook <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Phi_4-Conversational.ipynb" target="_blank">**Open in Colab**</a>
  * Mistral v0.3 7B Conversational notebook <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Mistral_v0.3_(7B)-Conversational.ipynb" target="_blank">**Open in Colab**</a>
  * **More notebooks in our** [**notebooks docs**](https://unsloth.ai/docs/get-started/unsloth-notebooks)

### Saving to GGUF / vLLM 16bit crashes <a href="#saving-to-gguf-vllm-16bit-crashes" id="saving-to-gguf-vllm-16bit-crashes"></a>

You can try reducing the maximum GPU usage during saving by changing `maximum_memory_usage`.

The default is `model.save_pretrained(..., maximum_memory_usage = 0.75)`. Reduce it to say 0.5 to use 50% of GPU peak memory or lower. This can reduce OOM crashes during saving.

### How do I manually save to GGUF? <a href="#how-do-i-manually-save-to-gguf" id="how-do-i-manually-save-to-gguf"></a>

First save your model to 16bit via:

Compile llama.cpp from source like below:

Then, save the model to F16:

### Why is Q8\_K\_XL slower than Q8\_0 GGUF? <a href="#why-is-q8_k_xl-slower-than-q8_0-gguf" id="why-is-q8_k_xl-slower-than-q8_0-gguf"></a>

On Mac devices, it seems like that BF16 might be slower than F16. Q8\_K\_XL upcasts some layers to BF16, so hence the slowdown, We are actively changing our conversion process to make F16 the default choice for Q8\_K\_XL to reduce performance hits.

### How to do Evaluation <a href="#how-to-do-evaluation" id="how-to-do-evaluation"></a>

To set up evaluation in your training run, you first have to split your dataset into a training and test split. You should **always shuffle the selection of the dataset**, otherwise your evaluation is wrong!

Then, we can set the training arguments to enable evaluation. Reminder evaluation can be very very slow especially if you set `eval_steps = 1` which means you are evaluating every single step. If you are, try reducing the eval\_dataset size to say 100 rows or something.

### Evaluation Loop - Out of Memory or crashing. <a href="#evaluation-loop-out-of-memory-or-crashing" id="evaluation-loop-out-of-memory-or-crashing"></a>

A common issue when you OOM is because you set your batch size too high. Set it lower than 2 to use less VRAM. Also use `fp16_full_eval=True` to use float16 for evaluation which cuts memory by 1/2.

First split your training dataset into a train and test split. Set the trainer settings for evaluation to:

This will cause no OOMs and make it somewhat faster. You can also use `bf16_full_eval=True` for bf16 machines. By default Unsloth should have set these flags on by default as of June 2025.

### How do I do Early Stopping? <a href="#how-do-i-do-early-stopping" id="how-do-i-do-early-stopping"></a>

If you want to stop the finetuning / training run since the evaluation loss is not decreasing, then you can use early stopping which stops the training process. Use `EarlyStoppingCallback`.

As usual, set up your trainer and your evaluation dataset. The below is used to stop the training run if the `eval_loss` (the evaluation loss) is not decreasing after 3 steps or so.

We then add the callback which can also be customized:

Then train the model as usual via `trainer.train() .`

### Downloading gets stuck at 90 to 95% <a href="#downloading-gets-stuck-at-90-to-95" id="downloading-gets-stuck-at-90-to-95"></a>

If your model gets stuck at 90, 95% for a long time before you can disable some fast downloading processes to force downloads to be synchronous and to print out more error messages.

Simply use `UNSLOTH_STABLE_DOWNLOADS=1` before any Unsloth import.

### RuntimeError: CUDA error: device-side assert triggered <a href="#runtimeerror-cuda-error-device-side-assert-triggered" id="runtimeerror-cuda-error-device-side-assert-triggered"></a>

Restart and run all, but place this at the start before any Unsloth import. Also please file a bug report asap thank you!

### All labels in your dataset are -100. Training losses will be all 0. <a href="#all-labels-in-your-dataset-are-100.-training-losses-will-be-all-0" id="all-labels-in-your-dataset-are-100.-training-losses-will-be-all-0"></a>

This means that your usage of `train_on_responses_only` is incorrect for that particular model. train\_on\_responses\_only allows you to mask the user question, and train your model to output the assistant response with higher weighting. This is known to increase accuracy by 1% or more. See our [**LoRA Hyperparameters Guide**](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide) for more details.

For Llama 3.1, 3.2, 3.3 type models, please use the below:

For Gemma 2, 3. 3n models, use the below:

### Unsloth is slower than expected? <a href="#unsloth-is-slower-than-expected" id="unsloth-is-slower-than-expected"></a>

If your speed seems slower at first, it’s likely because `torch.compile` typically takes \~5 minutes (or longer) to warm up and finish compiling. Make sure you measure throughput **after** it’s fully loaded as over longer runs, Unsloth should be much faster.

To disable use:

### Some weights of Gemma3nForConditionalGeneration were not initialized from the model checkpoint <a href="#some-weights-of-gemma3nforconditionalgeneration-were-not-initialized-from-the-model-checkpoint" id="some-weights-of-gemma3nforconditionalgeneration-were-not-initialized-from-the-model-checkpoint"></a>

This is a critical error, since this means some weights are not parsed correctly, which will cause incorrect outputs. This can normally be fixed by upgrading Unsloth

`pip install --upgrade --force-reinstall --no-cache-dir --no-deps unsloth unsloth_zoo`

Then upgrade transformers and timm:

`pip install --upgrade --force-reinstall --no-cache-dir --no-deps transformers timm`

However if the issue still persists, please file a bug report asap!

### NotImplementedError: A UTF-8 locale is required. Got ANSI <a href="#notimplementederror-a-utf-8-locale-is-required.-got-ansi" id="notimplementederror-a-utf-8-locale-is-required.-got-ansi"></a>

See https://github.com/googlecolab/colabtools/issues/3409

In a new cell, run the below:

### Citing Unsloth <a href="#citing-unsloth" id="citing-unsloth"></a>

If you are citing the usage of our model uploads, use the below Bibtex. This is for Qwen3-30B-A3B-GGUF Q8\_K\_XL:

To cite the usage of our Github package or our work in general:

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Vision Fine-tuning</td><td><a href="../vision-fine-tuning.md">vision-fine-tuning.md</a></td></tr><tr><td><strong>Next</strong></td><td>Hugging Face Hub, XET debugging</td><td><a href="hugging-face-hub-xet-debugging.md">hugging-face-hub-xet-debugging.md</a></td></tr></tbody></table>

Last updated 7 months ago
