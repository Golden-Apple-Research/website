# Providers API

Every [provider](../console-providers.md) connected to your workspace is served through the Console gateway at its own URL. OpenCode uses it automatically after `/connect`; call it directly to use the same providers from your own tools. Console adds the provider credential before forwarding, so the provider secret never leaves the workspace.

{% code title="Terminal" %}
```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```
{% endcode %}

## Provider URL <a href="#provider-url" id="provider-url"></a>

Open **API › BYOK**, select the provider, and copy its **API URL**.

```
https://opencode.ai/inference/custom/<connection_id>
```

## Authentication <a href="#authentication" id="authentication"></a>

Replace `<token>` with a [service account key](api-overview.md#service-accounts) created in Console. Console swaps it for the connection’s credential before forwarding.

```
Authorization: Bearer <token>
```

Console also reads the key from `x-api-key`, `api-key`, or `x-goog-api-key`, so provider SDKs work when pointed at the connection URL.

## Endpoints <a href="#endpoints" id="endpoints"></a>

Append the provider’s API path to the connection URL. Console forwards the request to the connection’s base URL and returns the provider response unchanged.

| Format               | Path                              |
| -------------------- | --------------------------------- |
| Chat Completions     | `/chat/completions`               |
| Responses API        | `/responses`                      |
| Anthropic Compatible | `/messages`                       |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings           | `/embeddings`                     |

Send the model ID as it appears on the provider page. When a model has a different API ID upstream, Console rewrites it. Requests for models that are not enabled on the connection are rejected.

### Chat Completions <a href="#chat-completions" id="chat-completions"></a>

{% code title="Terminal" %}
```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```
{% endcode %}

### Responses API <a href="#responses-api" id="responses-api"></a>

{% code title="Terminal" %}
```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../responses" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "input": "Say hi"
  }'
```
{% endcode %}

### Anthropic Compatible <a href="#anthropic-compatible" id="anthropic-compatible"></a>

`max_tokens` is required.

{% code title="Terminal" %}
```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../messages" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```
{% endcode %}

### Google Generative AI <a href="#google-generative-ai" id="google-generative-ai"></a>

The model and method are part of the path. Replace `:generateContent` with `:streamGenerateContent` to stream the response.

{% code title="Terminal" %}
```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```
{% endcode %}

## Usage <a href="#usage" id="usage"></a>

Requests count toward [budgets](../workspace/budgets.md) using the pricing set on each model. The provider bills you for the tokens.
