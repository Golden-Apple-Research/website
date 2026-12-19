---
description: >-
  Use Runpod’s native API to send requests to vLLM workers. Review setup,
  configuration, deployment, and operations guidance for Runpod Serverless.
---

# Send requests to vLLM workers

vLLM workers use the same `/run` and `/runsync` operations as other Runpod Serverless endpoints. The difference is the input format: vLLM expects prompts, messages, and sampling parameters for text generation.

## Input formats <a href="#input-formats" id="input-formats"></a>

### Messages (chat models) <a href="#messages-chat-models" id="messages-chat-models"></a>

Use for instruction-tuned models. The worker automatically applies the model’s chat template.

```
{
  "input": {
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "What is the capital of France?"}
    ],
    "sampling_params": {
      "temperature": 0.7,
      "max_tokens": 100
    }
  }
}
```

### Prompt (text completion) <a href="#prompt-text-completion" id="prompt-text-completion"></a>

Use for base models or when providing raw text without a chat template.

```
{
  "input": {
    "prompt": "The capital of France is",
    "sampling_params": {
      "temperature": 0.7,
      "max_tokens": 50
    }
  }
}
```

The worker sends the prompt as-is to the `/v1/completions` route and doesn’t apply the model’s chat template. To use the chat template, send `messages` instead.

## Send requests <a href="#send-requests" id="send-requests"></a>

{% tabs %}
{% tab title="Async (/run)" %}
Submit a job that processes in the background. Poll `/status/{job_id}` for results.

```
import requests

response = requests.post(
    "https://api.runpod.ai/v2/ENDPOINT_ID/run",
    headers={
        "Authorization": "Bearer RUNPOD_API_KEY",
        "Content-Type": "application/json"
    },
    json={
        "input": {
            "messages": [{"role": "user", "content": "Explain quantum computing."}],
            "sampling_params": {"temperature": 0.7, "max_tokens": 200}
        }
    }
)

job_id = response.json()["id"]
print(f"Job ID: {job_id}")

# Poll for results
status = requests.get(
    f"https://api.runpod.ai/v2/ENDPOINT_ID/status/{job_id}",
    headers={"Authorization": "Bearer RUNPOD_API_KEY"}
)
print(status.json())
```
{% endtab %}

{% tab title="Sync (/runsync)" %}
Wait for the complete response in a single request.

```
import requests

response = requests.post(
    "https://api.runpod.ai/v2/ENDPOINT_ID/runsync",
    headers={
        "Authorization": "Bearer RUNPOD_API_KEY",
        "Content-Type": "application/json"
    },
    json={
        "input": {
            "messages": [{"role": "user", "content": "Explain quantum computing."}],
            "sampling_params": {"temperature": 0.7, "max_tokens": 200}
        }
    }
)

print(response.json())
```
{% endtab %}
{% endtabs %}

For more on request operations, see [Send requests to Serverless endpoints](send-api-requests.md).

## Streaming <a href="#streaming" id="streaming"></a>

Receive tokens as they’re generated instead of waiting for the complete response.

```
import requests
import json

# Submit with streaming enabled
response = requests.post(
    "https://api.runpod.ai/v2/ENDPOINT_ID/run",
    headers={
        "Authorization": "Bearer RUNPOD_API_KEY",
        "Content-Type": "application/json"
    },
    json={
        "input": {
            "prompt": "Write a short story about a robot.",
            "sampling_params": {"temperature": 0.8, "max_tokens": 500},
            "stream": True
        }
    }
)

job_id = response.json()["id"]

# Stream results
stream_url = f"https://api.runpod.ai/v2/ENDPOINT_ID/stream/{job_id}"
with requests.get(stream_url, headers={"Authorization": "Bearer RUNPOD_API_KEY"}, stream=True) as r:
    for line in r.iter_lines():
        if line:
            print(json.loads(line))
```

See [streaming documentation](send-api-requests.md#stream) for more details.

## Sampling parameters <a href="#sampling-parameters" id="sampling-parameters"></a>

Add parameters to control how the model generates text. Include these in the `sampling_params` object in your request.

<details>

<summary>Common parameters</summary>

| Parameter           | Type               | Default | Description                                         |
| ------------------- | ------------------ | ------- | --------------------------------------------------- |
| `max_tokens`        | `int`              | `16`    | Maximum tokens to generate.                         |
| `temperature`       | `float`            | `1.0`   | Randomness of sampling. Lower = more deterministic. |
| `top_p`             | `float`            | `1.0`   | Cumulative probability of top tokens to consider.   |
| `top_k`             | `int`              | `-1`    | Number of top tokens to consider. -1 = all.         |
| `stop`              | `string` or `list` | `None`  | Stop generation when these strings are produced.    |
| `presence_penalty`  | `float`            | `0.0`   | Penalize tokens based on presence in output.        |
| `frequency_penalty` | `float`            | `0.0`   | Penalize tokens based on frequency in output.       |

</details>

<details>

<summary>Advanced parameters</summary>

| Parameter                       | Type        | Default | Description                                                 |
| ------------------------------- | ----------- | ------- | ----------------------------------------------------------- |
| `n`                             | `int`       | `1`     | Number of output sequences to generate.                     |
| `best_of`                       | `int`       | `n`     | Generate this many sequences, return top `n`.               |
| `repetition_penalty`            | `float`     | `1.0`   | Penalize repeated tokens. Values > 1 discourage repetition. |
| `min_p`                         | `float`     | `0.0`   | Minimum probability threshold relative to top token.        |
| `min_tokens`                    | `int`       | `0`     | Minimum tokens before allowing EOS.                         |
| `use_beam_search`               | `bool`      | `false` | Use beam search instead of sampling.                        |
| `length_penalty`                | `float`     | `1.0`   | Length penalty for beam search.                             |
| `early_stopping`                | `bool`      | `false` | Stop beam search early.                                     |
| `stop_token_ids`                | `list[int]` | `None`  | Token IDs that stop generation.                             |
| `ignore_eos`                    | `bool`      | `false` | Continue generating after EOS token.                        |
| `skip_special_tokens`           | `bool`      | `true`  | Omit special tokens from output.                            |
| `spaces_between_special_tokens` | `bool`      | `true`  | Add spaces between special tokens.                          |
| `truncate_prompt_tokens`        | `int`       | `None`  | Truncate prompt to this many tokens.                        |

</details>

<details>

<summary>Streaming parameters</summary>

| Parameter                  | Type   | Default     | Description                     |
| -------------------------- | ------ | ----------- | ------------------------------- |
| `stream`                   | `bool` | `false`     | Enable streaming output.        |
| `max_batch_size`           | `int`  | env default | Max tokens per streaming chunk. |
| `min_batch_size`           | `int`  | env default | Min tokens per streaming chunk. |
| `batch_size_growth_factor` | `int`  | env default | Growth factor for batch size.   |

</details>

## Error handling <a href="#error-handling" id="error-handling"></a>

Implement retry logic with exponential backoff and jitter to handle network issues, rate limits, and cold starts. Retrying a request after a timeout or server error can run the same job twice, so cap your retries. For more guidance, see [Handle rate limits in your client](send-api-requests.md#handle-rate-limits-in-your-client).

```
import random
import requests
import time

def send_request(url, headers, payload, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=300)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429 or e.response.status_code >= 500:  # Rate limit or server error
                time.sleep(2 ** attempt + random.uniform(0, 1))
            else:
                raise
        except requests.exceptions.RequestException:
            time.sleep(2 ** attempt + random.uniform(0, 1))
    raise Exception("Max retries exceeded")
```

Last modified on December 1, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/vllm/vllm-requests.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/vllm/vllm-requests" target="_blank">Raise issue</a>
