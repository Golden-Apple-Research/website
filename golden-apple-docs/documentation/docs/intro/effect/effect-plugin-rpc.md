# Effect plugin RPC

Effect plugins can expose methods and events that return typed Effects and Streams.

## Define <a href="#define" id="define"></a>

Use `Rpc.define` with Effect Schema to define the RPC.

{% code title="src/rpc.ts" %}
```ts
import { Rpc } from "@opencode/plugin/rpc"
import { Schema } from "effect"

export const Acme = Rpc.define({
  id: "acme",
  methods: {
    search: {
      input: Schema.Struct({ query: Schema.String }),
      output: Schema.Struct({ text: Schema.String }),
      errors: {
        not_found: Schema.Struct({ query: Schema.String }),
      },
    },
  },
  events: {
    updated: {
      schema: Schema.Struct({ itemID: Schema.String, text: Schema.String }),
    },
  },
})
```
{% endcode %}

### Validation <a href="#validation" id="validation"></a>

Effect Schema validates values and infers their TypeScript types.

{% code title="TypeScript" %}
```ts
input: Schema.Struct({ query: Schema.String })
```
{% endcode %}

JSON Schema and Standard Schema are also supported.

### Input and output <a href="#input-and-output" id="input-and-output"></a>

Use `input` for the method argument and `output` for its return value. Both are required. When a method takes or returns nothing, use `Schema.Struct({})`, call it with `{}` and return `{}`.

{% code title="TypeScript" %}
```ts
search: {
  input: Schema.Struct({ query: Schema.String }),
  output: Schema.Struct({ text: Schema.String }),
}
```
{% endcode %}

### Errors <a href="#errors" id="errors"></a>

Add expected failures to `errors`. Each key becomes the error’s `type`.

{% code title="TypeScript" %}
```ts
errors: {
  not_found: Schema.Struct({ query: Schema.String }),
}
```
{% endcode %}

### Events <a href="#events" id="events"></a>

Add events to the top-level `events` map. Event data must be an object. The map is required; use `events: {}` when the RPC has no events.

{% code title="TypeScript" %}
```ts
events: {
  updated: {
    schema: Schema.Struct({ itemID: Schema.String, text: Schema.String }),
  },
}
```
{% endcode %}

## Implement <a href="#implement" id="implement"></a>

Register the implementation from the plugin Effect:

{% code title="src/index.ts" %}
```ts
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"
import { Acme } from "./rpc.js"

export default Plugin.define({
  id: "acme-effect-plugin",
  effect: (ctx) =>
    Effect.gen(function* () {
      const registration = yield* ctx.rpc.register(Acme, {
        search: ({ query }, context) =>
          findText(query).pipe(
            Effect.flatMap((text) =>
              text
                ? Effect.succeed({ text })
                : Effect.fail(context.error("not_found", "Result not found", { query })),
            ),
          ),
      })

      const acme = ctx.rpc(Acme)
      const result = yield* acme.search({ query: "hello" })

      yield* registration.events.emit("updated", { itemID: "item-1", text: result.text })
    }).pipe(Effect.orDie),
})
```
{% endcode %}

The error map becomes the error type of each method Effect. Use `context.error(...)` to create a declared error.

## Call <a href="#call" id="call"></a>

Once the RPC is registered, it can be called over HTTP or from another plugin.

### HTTP <a href="#http" id="http"></a>

Create the Effect client, then create the RPC subclient:

{% code title="TypeScript" %}
```ts
import { OpenCode } from "@opencode/client/effect"
import { Effect } from "effect"
import { FetchHttpClient } from "effect/http"
import { Acme } from "opencode-acme-plugin/rpc"

const program = Effect.gen(function* () {
  const client = yield* OpenCode.make({ baseUrl: "http://localhost:4096" })
  const acme = client.rpc(Acme)
  return yield* acme.search({ query: "hello" })
})

const result = await Effect.runPromise(program.pipe(Effect.provide(FetchHttpClient.layer)))
```
{% endcode %}

### Plugin <a href="#plugin" id="plugin"></a>

Another Effect plugin can create a local subclient from its context:

{% code title="TypeScript" %}
```ts
import { Effect } from "effect"

effect: (ctx) =>
  Effect.gen(function* () {
    const acme = ctx.rpc(Acme)
    const result = yield* acme.search({ query: "hello" })
    yield* Effect.logInfo(result.text)
  }).pipe(Effect.orDie)
```
{% endcode %}

### Subscribe <a href="#subscribe" id="subscribe"></a>

RPC events are Streams. Subscribe by event name and run the Stream in a scoped fiber:

{% code title="TypeScript" %}
```ts
import { Effect, Stream } from "effect"

const acme = ctx.rpc(Acme)

yield* acme.events.subscribe("updated").pipe(
  Stream.runForEach((event) => Effect.logInfo(event.data.text)),
  Effect.forkScoped,
)
```
{% endcode %}

Subscriptions are live only and close when Stream consumption stops.
