# Effect AI

`@opencode/ai/effect` is the Effect-native API of `@opencode/ai`. Calls return typed Effects and Streams, and `AI.layerFetch` provides the HTTP client.

{% code title="Terminal" %}
```sh
bun add @opencode/ai effect@4.1.0
```
{% endcode %}

## Generate text <a href="#generate-text" id="generate-text"></a>

`ai.text` returns an Effect. Provide `AI.layerFetch` when you run it.

{% code title="TypeScript" %}
```ts
import { Effect } from "effect"
import { AI, ai } from "@opencode/ai/effect"
import { openai } from "@opencode/ai/providers"

const model = openai().model("gpt-4.1-mini")
const program = ai.text({
  model,
  prompt: "Name the largest planet in one word.",
})

const answer = await Effect.runPromise(
  program.pipe(Effect.provide(AI.layerFetch)),
)
console.log(answer)
```
{% endcode %}

## Stream text <a href="#stream-text" id="stream-text"></a>

`ai.stream` returns an Effect `Stream` of events.

{% code title="TypeScript" %}
```ts
import { Effect, Stream } from "effect"
import { AI, ai } from "@opencode/ai/effect"
import { openai } from "@opencode/ai/providers"

const stream = ai
  .stream({
    model: openai().model("gpt-4.1-mini"),
    prompt: "Count from 1 to 5.",
  })
  .pipe(
    Stream.filter((event) => event.type === "text-delta"),
    Stream.map((event) => event.text),
    Stream.mkString,
  )

const text = await Effect.runPromise(
  stream.pipe(Effect.provide(AI.layerFetch)),
)
console.log(text)
```
{% endcode %}

## Call tools <a href="#call-tools" id="call-tools"></a>

A tool’s `execute` returns an Effect, and `ai.collect` folds the loop into its final message.

{% code title="TypeScript" %}
```ts
import { Effect, Schema } from "effect"
import { AI, ai, Message, tool } from "@opencode/ai/effect"
import { openai } from "@opencode/ai/providers"

const weather = tool({
  name: "weather",
  description: "Get the current temperature for a city.",
  input: Schema.Struct({ city: Schema.String }),
  execute: ({ city }) =>
    Effect.succeed({ celsius: city === "Paris" ? 18 : 25 }),
})

const program = ai
  .collect(
    ai.loop({
      model: openai().model("gpt-4.1-mini"),
      prompt: "How warm is Paris?",
      tools: [weather],
    }),
  )
  .pipe(Effect.map((result) => Message.text(result.message)))

const answer = await Effect.runPromise(
  program.pipe(Effect.provide(AI.layerFetch)),
)
console.log(answer)
```
{% endcode %}
