---
description: >-
  Accelerate worker cold starts and reduce costs by using cached models. Review
  configuration and operations guidance for Runpod Serverless.
---

# Cached models

{% hint style="success" %}
To learn how to use cached models with the Hugging Face Transformers library, see [Use Hugging Face models](use-hugging-face-models.md#use-cached-models). For a complete end-to-end deployment walkthrough, see the [cached model tutorial](https://docs.runpod.io/tutorials/serverless/model-caching-text).
{% endhint %}

Enabling cached models on your endpoints can reduce times and dramatically reduce the cost for loading large models.

## Why use cached models? <a href="#why-use-cached-models" id="why-use-cached-models"></a>

* **Faster cold starts:** Using cached models can reduce cold start times to just a few seconds, even for large models.
* **Reduced costs:** You aren’t billed for worker time while your model is being downloaded. This is especially impactful for large models that can take several minutes to load.
* **Accelerated deployment:** You can deploy cached models instantly without waiting for external downloads or transfers.
* **Smaller container images:** By decoupling models from your container image, you can create smaller, more focused images that contain only your application logic.
* **Shared across workers:** Multiple workers running on the same host machine can reference the same cached model, eliminating redundant downloads and saving disk space.

## Cached model compatibility <a href="#cached-model-compatibility" id="cached-model-compatibility"></a>

Cached models work with any model hosted on Hugging Face, including:

* **Public models:** Any publicly available model on Hugging Face.
* **Gated models:** Models that require you to accept terms (provide a Hugging Face access token).
* **Private models:** Private models your Hugging Face token has access to.

{% hint style="success" %}
Cached models aren’t suitable if your model is private and not hosted on Hugging Face. In that case, [bake it into your Docker image](deploy-workers-from-docker-hub.md#including-models-and-external-files) instead.
{% endhint %}

## How it works <a href="#how-it-works" id="how-it-works"></a>

When you select a cached model for your endpoint, Runpod automatically tries to start your workers on hosts that already contain the selected model. If no cached host are available, the system delays starting your workers until the model is downloaded onto the machine where your workers will run, ensuring you still won’t be charged for the download time.

## Enable cached models <a href="#enable-cached-models" id="enable-cached-models"></a>

Follow these steps to select and add a cached model to your endpoint: 1

Create a new endpoint

Navigate to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a> of the console and click **New Endpoint**. Choose your deployment type (Hugging Face, Docker, GitHub, or Hub).If you select **Hugging Face**, the model field is the primary input—model caching is pre-configured automatically.2

Configure the model

In the **Endpoint Configuration** step, scroll down to **Model** and add the link or path for the model you want to use.For example, `Qwen/qwen3-32b-awq`.The console displays the model size and estimated GPU requirements to help you choose the right GPU configuration.3

Add an access token (if needed)

If you’re using a gated model, you’ll need to enter a <a href="https://huggingface.co/docs/hub/en/security-tokens" target="_blank">Hugging Face access token</a>.4

Deploy the endpoint

Complete your endpoint configuration and click **Deploy Endpoint** . You can add a cached model to an existing endpoint by selecting **Manage → Edit Endpoint** in the endpoint details page and updating the **Model** field. Once it’s deployed, your workers will all have access to the cached model for .

## Using cached models in your workers <a href="#using-cached-models-in-your-workers" id="using-cached-models-in-your-workers"></a>

When using [vLLM workers](overview-8.md) or other official Runpod worker images, you can usually just set the **Model** field as shown above, and your workers will automatically use the cached model for inference. Setting the `MODEL_NAME` environment variable alone does not enable caching. If you created a vLLM endpoint with only `MODEL_NAME`, set the **Model** field under **Manage → Edit Endpoint** to switch it to the cached model. The cached model is pinned to the Hugging Face revision that is current when you set the **Model** field. When you add a model to an endpoint, the first workers can wait while the model is prepared in each data center. To use cached models with [custom workers](quickstart.md), you’ll need to manually locate the cached model path and integrate it into your worker code.

### Where cached models are stored <a href="#where-cached-models-are-stored" id="where-cached-models-are-stored"></a>

Cached models are available to your workers at `/runpod-volume/huggingface-cache/hub/` following Hugging Face cache conventions. The directory structure replaces forward slashes (`/`) from the original model name with double dashes (`--`), and includes a version hash subdirectory.

{% hint style="info" %}
While cached models use the same mount path as network volumes (`/runpod-volume/`), the model loaded from the cache will load significantly faster than the same model loaded from a network volume.
{% endhint %}

For example, here is how the model `gensyn/qwen2.5-0.5b-instruct` would be stored: runpod-volumehuggingface-cachehubmodels--gensyn--qwen2.5-0.5b-instructrefsmainsnapshotsabcdef1234567890...

### Locate cached models in your handler <a href="#locate-cached-models-in-your-handler" id="locate-cached-models-in-your-handler"></a>

To use a cached model in your , you need to resolve the local path to the model files. The path follows a predictable pattern based on the model identifier:

```
/runpod-volume/huggingface-cache/hub/models--{org}--{name}/snapshots/{hash}/
```

For example, `Qwen/Qwen2.5-0.5B-Instruct` would be stored at:

```
/runpod-volume/huggingface-cache/hub/models--Qwen--Qwen2.5-0.5B-Instruct/snapshots/abc123.../
```

For complete implementation details including a helper function to resolve these paths dynamically, see [Use Hugging Face models](use-hugging-face-models.md#use-cached-models).

### Examples and resources <a href="#examples-and-resources" id="examples-and-resources"></a>

## Hugging Face integration <a href="#r_c6imndq6lkn4t9" id="r_c6imndq6lkn4t9"></a>

Learn how to adapt your Transformers code to use cached models

## Cached model tutorial <a href="#r_k6imndq6lkn4t9" id="r_k6imndq6lkn4t9"></a>

End-to-end walkthrough deploying Phi-3 with model caching

## Example repository <a href="#r_s6imndq6lkn4t9" id="r_s6imndq6lkn4t9"></a>

Sample worker using cached models for LLM inference

## vLLM workers <a href="#r_146imndq6lkn4t9" id="r_146imndq6lkn4t9"></a>

Pre-built workers with automatic cached model support

## Current limitations <a href="#current-limitations" id="current-limitations"></a>

* Each endpoint is currently limited to one cached model at a time.
* If a Hugging Face repository contains multiple quantization versions of a model (for example, 4-bit AWQ and 8-bit GPTQ versions), the system currently downloads all quantization versions. The ability to select specific quantizations will be available in a future update.

Last modified on December 15, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/endpoints/model-caching.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/endpoints/model-caching" target="_blank">Raise issue</a>
