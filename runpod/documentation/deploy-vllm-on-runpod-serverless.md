---
description: >-
  Create a Serverless endpoint to serve LLM inference via API request. Review
  configuration and operations guidance for Runpod Serverless.
---

# Deploy vLLM on Runpod Serverless

## Requirements <a href="#requirements" id="requirements"></a>

* [Runpod account](https://docs.runpod.io/accounts-billing/manage-accounts).
* [Runpod API key](https://docs.runpod.io/get-started/credentials).
* (For gated models) <a href="https://huggingface.co/docs/hub/en/security-tokens" target="_blank">Hugging Face access token</a>.

## Step 1: Choose a model <a href="#step-1-choose-a-model" id="step-1-choose-a-model"></a>

First, decide which LLM you want to deploy. The vLLM worker supports most models available on Hugging Face, including:

* Llama 3 (e.g., `meta-llama/Llama-3.2-3B-Instruct`).
* Mistral (e.g., `mistralai/Ministral-8B-Instruct-2410`).
* Qwen3 (e.g., `Qwen/Qwen3-8B`).
* OpenChat (e.g., `openchat/openchat-3.5-0106`).
* Gemma (e.g., `google/gemma-3-1b-it`).
* DeepSeek-R1 (e.g., `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`).
* Phi-4 (e.g., `microsoft/Phi-4-mini-instruct`).

For this tutorial, we’ll use `openchat/openchat-3.5-0106`, but you can substitute this with <a href="https://docs.vllm.ai/en/latest/models/supported_models.html" target="_blank">any compatible model</a>.

{% hint style="warning" %}
Depending on the model you choose, you may need to [configure your endpoint](configure-vllm-to-work-with-your-model.md) with additional environment variables.
{% endhint %}

{% hint style="success" %}
When you create a new endpoint in the console with **Deploy LLM API** and choose a supported model marked **Overdrive**, Runpod applies tuned serving settings automatically for faster token streaming. See [Overdrive](overdrive.md).
{% endhint %}

## Step 2: Deploy using the Runpod UI <a href="#step-2-deploy-using-the-runpod-ui" id="step-2-deploy-using-the-runpod-ui"></a>

The easiest way to deploy a vLLM worker is through Runpod’s ready-to-deploy repos:

1. Find the <a href="https://console.runpod.io/hub/listing/runpod-workers/worker-vllm" target="_blank">vLLM repo</a> in the Runpod Hub.
2. Click **Deploy**, using the latest vLLM worker version.
3. In the **Model** field, enter the model name: `openchat/openchat-3.5-0106`.
4. Click **Advanced** to expand the vLLM settings.
5. Set **Max Model Length** to `8192` (or an appropriate context length for your model).
6. Leave other settings at their defaults unless you have specific requirements, then click **Next**.
7. Click **Create Endpoint**

Your endpoint will now begin initializing. This may take several minutes while Runpod provisions resources and downloads the selected model. The **Model** field caches the model for your endpoint, so later cold starts skip the download. For details, see [Cached models](cached-models.md).

{% hint style="success" %}
For more details on how to optimize your endpoint, see [Endpoint configurations](endpoint-settings.md).
{% endhint %}

## Step 3: Find your endpoint ID <a href="#step-3-find-your-endpoint-id" id="step-3-find-your-endpoint-id"></a>

Once deployment is complete, make a note of your **Endpoint ID**, as you’ll need this to make API requests.&#x20;

## Step 4: Send a test request using the UI <a href="#step-4-send-a-test-request-using-the-ui" id="step-4-send-a-test-request-using-the-ui"></a>

To test your worker, click the **Requests** tab in the endpoint detail page:  On the left you should see the default test request:

```
{
    "input": {
        "prompt": "Hello World"
    }
}
```

Leave the default input as is and click **Run**. The system will take a few minutes to initialize your workers. When the workers finish processing your request, you should see output on the right side of the page similar to this:

```
{
  "delayTime": 638,
  "executionTime": 3344,
  "id": "f0706ead-c5ec-4689-937c-e21d5fbbca47-u1",
  "output": [
    {
      "choices": [
        {
          "tokens": ["CHAT_RESPONSE"]
        }
      ],
      "usage": {
        "input": 3,
        "output": 100
      }
    }
  ],
  "status": "COMPLETED",
  "workerId": "0e7o8fgmm9xgty"
}
```

## Step 5: Send a test request using the API <a href="#step-5-send-a-test-request-using-the-api" id="step-5-send-a-test-request-using-the-api"></a>

To send a test request using the API, use the following command, replacing `YOUR_ENDPOINT_ID` and `YOUR_API_KEY` with your actual endpoint ID and API key:

```
curl -X POST "https://api.runpod.ai/v2/YOUR_ENDPOINT_ID/runsync" \
     -H "Authorization: Bearer YOUR_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"input": {"prompt": "Hello World"}}'
```

{% hint style="success" %}
Congratulations! You’ve successfully deployed a vLLM worker on Runpod Serverless. You now have a powerful, scalable LLM inference API that’s compatible with both the OpenAI client and Runpod’s native API.
{% endhint %}

## Customize your deployment with environment variables (optional) <a href="#customize-your-deployment-with-environment-variables-optional" id="customize-your-deployment-with-environment-variables-optional"></a>

If you need to customize your model deployment, you can edit your endpoint settings to add environment variables. Here are some useful environment variables you might want to set:

* `MAX_MODEL_LEN`: Maximum context length (e.g., `16384`).
* `DTYPE`: Data type for model weights (`float16`, `bfloat16`, or `float32`).
* `GPU_MEMORY_UTILIZATION`: Controls VRAM usage (e.g., `0.95` for 95%).
* `CUSTOM_CHAT_TEMPLATE`: For models that need a custom chat template.
* `OPENAI_SERVED_MODEL_NAME_OVERRIDE`: Change the model name to use in OpenAI requests.

To add or modify environment variables:

1. Go to your endpoint details page.
2. Select **Manage**, then select **Edit Endpoint**.
3. Expand the **Public Environment Variables** section.
4. Add or edit your desired variables.
5. Click **Save Endpoint**.

For a complete list of available environment variables, see the [vLLM environment variables reference](vllm-environment-variables.md). You may also wish to adjust the input parameters for your request. For example, use the `max_tokens` parameter to increase the maximum number of tokens generated per response. To learn more, see [Send vLLM requests](send-requests-to-vllm-workers.md).

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

If you encounter issues with your deployment:

* **Worker fails to initialize**: Check that your model is compatible with vLLM and your GPU has enough VRAM.
* **Slow response times**: Consider using a more powerful GPU or optimizing your request parameters.
* **Out of memory errors**: Try increasing GPU size or reducing `MAX_MODEL_LEN`.
* **API errors**: Verify your endpoint ID and API key are correct.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Send requests using the Runpod API](send-requests-to-vllm-workers.md).
* [Learn about vLLM’s OpenAI API compatibility](openai-api-compatibility.md).
* [Customize your vLLM worker’s handler function](overview-5.md).
* [Build a custom worker for more specialized workloads](quickstart.md).

Last modified on December 15, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/vllm/get-started.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/vllm/get-started" target="_blank">Raise issue</a>
