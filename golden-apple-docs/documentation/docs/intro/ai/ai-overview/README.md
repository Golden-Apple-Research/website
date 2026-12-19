# AI overview

`@opencode/ai` calls text, image, speech, and video models from 38 providers through one TypeScript API. It is the library OpenCode uses for its own model calls.

For Effect programs, see the [Effect guide](../../effect/effect-ai.md). For Rust, see the [Rust crate](../rust.md).

Install the package:

{% code title="Terminal" %}
```sh
bun add @opencode/ai
```
{% endcode %}

## Generate text <a href="#generate-text" id="generate-text"></a>

Each provider reads its API key from the environment, such as `OPENAI_API_KEY`. Create a model from a provider and pass it to `ai.text`:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const model = openai().model("gpt-4.1-mini")

const answer = await ai.text({
  model,
  prompt: "Name the largest planet in one word.",
})
console.log(answer)
```
{% endcode %}

## Stream text <a href="#stream-text" id="stream-text"></a>

`ai.stream` returns the response as events. Text arrives in `text-delta` events:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const stream = ai.stream({
  model: openai().model("gpt-4.1-mini"),
  prompt: "Count from 1 to 5.",
})

for await (const event of stream) {
  if (event.type === "text-delta") {
    process.stdout.write(event.text)
  }
}
```
{% endcode %}

## Call tools <a href="#call-tools" id="call-tools"></a>

`ai.loop` runs the model’s tool calls and calls the model again until it answers. A tool’s input is an Effect Schema, a Standard Schema such as Zod, or a JSON Schema object:

{% code title="TypeScript" %}
```ts
import { Schema } from "effect"
import { ai, Message, tool } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const weather = tool({
  name: "weather",
  description: "Get the current temperature for a city.",
  input: Schema.Struct({ city: Schema.String }),
  execute: async ({ city }) => ({
    celsius: city === "Paris" ? 18 : 25,
  }),
})

const result = await ai.collect(
  ai.loop({
    model: openai().model("gpt-4.1-mini"),
    prompt: "How warm is Paris?",
    tools: [weather],
  }),
)
console.log(Message.text(result.message))
```
{% endcode %}

## Generate images <a href="#generate-images" id="generate-images"></a>

Media models have their own calls. `ai.image.generate` returns the images, and `ai.write` saves one to a file:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const { images } = await ai.image.generate({
  model: openai().image("gpt-image-2"),
  prompt: "A red lighthouse on a rock, flat illustration",
  aspect: "1:1",
})
await ai.write(images[0], "lighthouse.png")
```
{% endcode %}

## Generate video <a href="#generate-video" id="generate-video"></a>

`ai.video.generate` submits the job and polls until the video is ready:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { xai } from "@opencode/ai/providers"

const { videos } = await ai.video.generate(
  {
    model: xai().video("grok-imagine-video-1.5"),
    prompt: "A red balloon drifting up against a blue sky.",
    aspect: "16:9",
    duration: 2,
  },
  { poll: { interval: 5_000, timeout: 10 * 60_000 } },
)
await ai.write(videos[0], "balloon.mp4")
```
{% endcode %}

## Generate speech <a href="#generate-speech" id="generate-speech"></a>

`ai.speech.generate` turns text into audio:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const { audio } = await ai.speech.generate({
  model: openai().speech("gpt-4o-mini-tts"),
  text: "Hello from OpenCode.",
  voice: "coral",
  format: "mp3",
})
await ai.write(audio, "hello.mp3")
```
{% endcode %}

## Transcribe audio <a href="#transcribe-audio" id="transcribe-audio"></a>

`ai.file` loads a file, and `ai.transcription.generate` returns its text:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const audio = await ai.file("./hello.mp3")
const { text } = await ai.transcription.generate({
  model: openai().transcription("gpt-4o-mini-transcribe"),
  audio,
  language: "en",
})
console.log(text)
```
{% endcode %}

## Create embeddings <a href="#create-embeddings" id="create-embeddings"></a>

`ai.embedding.generate` returns one vector for each value:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const { embeddings } = await ai.embedding.generate({
  model: openai().embedding("text-embedding-3-small"),
  values: ["I was charged twice.", "Reset my password"],
  dimensions: 256,
})
console.log(embeddings.map((v) => v.length))
```
{% endcode %}

## Make decisions <a href="#make-decisions" id="make-decisions"></a>

`ai.decision.generate` answers typed questions about an input. A `predicate` is a yes or no question:

{% code title="TypeScript" %}
```ts
import { ai } from "@opencode/ai"
import { openai } from "@opencode/ai/providers"

const { answers } = await ai.decision.generate({
  model: openai().decision("gpt-6-luna"),
  input: [{ type: "text", text: "I was charged twice." }],
  questions: [
    {
      name: "refund",
      type: "predicate",
      instructions: "Is the customer asking for a refund?",
    },
  ],
})
console.log(answers[0])
```
{% endcode %}

See the [package README](https://github.com/anomalyco/opencode/blob/dev/packages/ai/README.md) for every provider, error handling, and the full API.
