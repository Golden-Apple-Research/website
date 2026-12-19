# AI SDK

[`@opencode/ai-sdk-provider`](https://www.npmjs.com/package/@opencode/ai-sdk-provider) calls OpenCode models from the [AI SDK](https://ai-sdk.dev/). It sends each model’s requests in that model’s own API and returns what the request cost.

{% code title="Terminal" %}
```bash
npm install @opencode/ai-sdk-provider ai
```
{% endcode %}

{% code title="TypeScript" %}
```ts
import { opencode } from "@opencode/ai-sdk-provider"
import { generateText } from "ai"

const { text } = await generateText({
  model: opencode("kimi-k3"),
  prompt: "Say hi",
})
```
{% endcode %}

## Authentication <a href="#authentication" id="authentication"></a>

The provider reads a [personal API key](api-overview.md#personal-api-keys) or a [service account key](api-overview.md#service-accounts) from `OPENCODE_API_KEY`. To pass one yourself, create a provider with `createOpenCode`.

{% code title="TypeScript" %}
```ts
import { createOpenCode } from "@opencode/ai-sdk-provider"

const opencode = createOpenCode({ apiKey: process.env.MY_OPENCODE_KEY })
```
{% endcode %}

## Models <a href="#models" id="models"></a>

`opencode(model)` takes any model ID from the [model list](model-list-api.md). The package calls Claude models through Messages, GPT models through Responses, Gemini models through `generateContent`, and other models through Chat Completions, the same [endpoints](inference-api.md#endpoints) you’d call yourself.

{% code title="TypeScript" %}
```ts
opencode("glm-5.3")
opencode("deepseek-v4.1-flash")
opencode("claude-sonnet-5-5")
```
{% endcode %}

Embedding, image and decision models have their own methods.

{% code title="TypeScript" %}
```ts
opencode.embeddingModel("qwen3-embedding-8b")
opencode.imageModel("gemini-nano-banana-2.1")
opencode.decisionModel("jev-1.14")
```
{% endcode %}

## Go <a href="#go" id="go"></a>

`opencode.go(model)` calls [Go](../go.md) models and charges them to your Go subscription. Go requires a session ID for each conversation: pass it as `sessionId`.

{% code title="TypeScript" %}
```ts
await generateText({
  model: opencode.go("glm-5.3"),
  prompt: "Say hi",
  providerOptions: { opencode: { sessionId: conversationID } },
})
```
{% endcode %}

To use one session ID for every request, pass it to `createOpenCode({ sessionId })`.

## Connected providers <a href="#connected-providers" id="connected-providers"></a>

`opencode.connection(id)` calls the models of a provider you [connected](../console-providers.md), with that provider’s key. The connection ID (`conn_...`) is on the provider’s page in the Console.

{% code title="TypeScript" %}
```ts
const openrouter = opencode.connection("conn_...")

await generateText({ model: openrouter("moonshotai/kimi-k3"), prompt: "Say hi" })
```
{% endcode %}

## Usage <a href="#usage" id="usage"></a>

Every response carries what the request cost at `providerMetadata.opencode.usage`, with the same fields as the [Inference API’s cost](inference-api.md#cost) in camelCase. A stream reports it when it finishes.

{% code title="TypeScript" %}
```ts
const { providerMetadata } = await generateText({ model: opencode("kimi-k3"), prompt: "Say hi" })

providerMetadata?.opencode?.usage
// { cost: 0.00041, listCost: 0.00041, billingSource: "balance", tokens: { input: 12, output: 24, ... } }
```
{% endcode %}

`providerMetadata.opencode.requestId` is the ID OpenCode logged the request under. Include it when you contact support.
