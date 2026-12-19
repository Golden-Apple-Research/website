# Streaming

Verified : Automated tests passed for: End-to-end run: Every step ran in a fresh test environment and the results were checked.

Stream responses from the LLM to the end user through agentgateway.

Models return a response in two main ways: all at once in a single chunk, or in a stream of chunks.

Click through the following tabs to see the request flows for each.

{% tabs %}
{% tab title="Single response" %}
<figure><img src="../../.gitbook/assets/aig streaming false light.svg" alt="Figure: Response without streaming in a single chunk" width="600"><figcaption><p>Figure: Response without streaming in a single chunk</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/aig streaming false dark.svg" alt="Figure: Response without streaming in a single chunk" width="600"><figcaption><p>Figure: Response without streaming in a single chunk</p></figcaption></figure>

1. The client sends a request without streaming.
2. The gateway receives the request and forwards it to the LLM.
3. The LLM processes the request and generates a response, such as `"Hello world"`.
4. The gateway forwards the response in a single chunk to the client.
{% endtab %}

{% tab title="Streaming" %}
<figure><img src="../../.gitbook/assets/aig streaming true light.svg" alt="Figure: Response in a stream of chunks" width="600"><figcaption><p>Figure: Response in a stream of chunks</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/aig streaming true dark.svg" alt="Figure: Response in a stream of chunks" width="600"><figcaption><p>Figure: Response in a stream of chunks</p></figcaption></figure>

1. The client sends a request with streaming enabled.
2. The gateway receives the request and forwards it to the LLM.
3. The LLM processes the request and generates the first chunk of a response, such as `"Hello"`.
4. The gateway forwards the first chunk to the client.
5. The LLM continues to generate the next chunk of the response, such as `" world"`.
6. The gateway forwards the second chunk to the client.
7. The streaming process repeats until the entire response is generated and returned to the client.
{% endtab %}
{% endtabs %}

### Streaming benefits

Streaming is useful for:

* Large responses that take a long time to generate. This way, you avoid a lag that could impact the user experience or even trigger a timeout that interrupts the response generation process.
* Responses that are better received in smaller chunks, such as logging to troubleshoot or diagnose issues later.
* Interactive, chat-style applications where you want to see the response in real time.

With agentgateway, you can still apply policies to your streaming responses, such as prompt guards, JWT auth, and rate limiting.

{% hint style="warning" %}
Guardrails do not run on streamed responses until you set `promptGuard.streaming` to `Enabled`, and the `Mask` action never applies to a streamed response. Review [Streaming guardrails](guardrails/about-guardrails.md#streaming) before you rely on a response guard to protect streamed traffic.
{% endhint %}

## Provider differences

The streaming process differs for each LLM provider.

### Request parameter for OpenAI, Azure, and Anthropic

OpenAI, Azure, and Anthropic support streaming responses through Server-Sent Events (SSE). Note that Anthropic allows for more granular events such as `message_start` and `content_block_start`.

In the body of your request to the LLM, include the `stream` parameter, such as in the following example:

```json
'{
      "stream": true,
      "model": "gpt-5.4-nano",
      "messages": [
        {
          "role": "system",
          "content": "You are a skilled developer who is good at explaining basic programming concepts to beginners."
        },
        {
          "role": "user",
          "content": "In a couple words, tell me what I should call my first GitHub repo."
        }
      ]
    }'
```

For more information, see the LLM provider docs:

* <a href="https://platform.openai.com/docs/guides/streaming-responses?api-mode=chat#enable-streaming" target="_blank">OpenAI</a>
* <a href="https://platform.claude.com/docs/en/build-with-claude/streaming" target="_blank">Anthropic</a>

### Native streaming for Gemini, Vertex

Google uses an HTTP stream protocol that requires special handling. agentgateway handles this automatically: when a request to a Gemini or Vertex AI provider sets `"stream": true`, agentgateway sends the request to the provider’s native `streamGenerateContent` endpoint and translates the response back into the OpenAI-compatible stream format that your client expects. No extra policy configuration is required.

For more information, see the LLM provider docs:

* <a href="https://aistudio.google.com/docs/text-generation#streaming-responses" target="_blank">Gemini</a>
* <a href="https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest" target="_blank">Vertex</a>

## Streaming example

The following steps show how to stream a response from OpenAI.

### Before you begin

1. [Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

### Stream a response from OpenAI

1. Send a request to the OpenAI provider that includes the streaming parameter `"stream": "true"`. For other providers, see [Provider differences](streaming.md#provider-differences).
2.  In the output, verify that the request succeeds and that you get back a streamed response from the chat completion API.

    ```console
    data: {"id":"chatcmpl-BKq9o...","object":"chat.completion.chunk","created":1744306752,"model":"gpt-5.4-nano-2026-03-17","choices":[{"index":0,"delta":{"role":"assistant","content":"","refusal":null},"logprobs":null,"finish_reason":null}]}

    data: {"id":"chatcmpl-BKq9o...","object":"chat.completion.chunk","created":1744306752,"model":"gpt-5.4-nano-2026-03-17","choices":[{"index":0,"delta":{"content":"You"},"logprobs":null,"finish_reason":null}]}

    data: {"id":"chatcmpl-BKq9o...","object":"chat.completion.chunk","created":1744306752,"model":"gpt-5.4-nano-2026-03-17","choices":[{"index":0,"delta":{"content":" can"},"logprobs":null,"finish_reason":null}]}

    data: {"id":"chatcmpl-BKq9o...","object":"chat.completion.chunk","created":1744306752,"model":"gpt-5.4-nano-2026-03-17","choices":[{"index":0,"delta":{"content":" call"},"logprobs":null,"finish_reason":null}]}
    ...
    data: {"id":"chatcmpl-BKq9o...","object":"chat.completion.chunk","created":1744306752,"model":"gpt-5.4-nano-2026-03-17","choices":[{"index":0,"delta":{},"logprobs":null,"finish_reason":"stop"}]}

    data: [DONE]
    ```

    If you string together the `{"content":...}` chunks, you get the complete response. The `[DONE]` message indicates that the streaming process is complete.

[Content-based routing](content-based-routing.md)[OpenAI Realtime](openai-realtime.md)
