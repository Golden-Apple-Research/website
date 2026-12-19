# Plugin RPC

Plugins can expose custom methods and events that run on the server and can be called by other plugins or clients.

## Define <a href="#define" id="define"></a>

Use `Rpc.define` to list the RPC’s methods, errors, and events.

{% code title="src/rpc.ts" %}
```ts
import { Rpc } from "@opencode/plugin/rpc"

export const Acme = Rpc.define({
  id: "acme",
  methods: {
    search: {
      input: {
        type: "object",
        properties: { query: { type: "string" } },
        required: ["query"],
        additionalProperties: false,
      },
      output: {
        type: "object",
        properties: { text: { type: "string" } },
        required: ["text"],
        additionalProperties: false,
      },
      errors: {
        not_found: {
          type: "object",
          properties: { query: { type: "string" } },
          required: ["query"],
          additionalProperties: false,
        },
      },
    },
  },
  events: {
    updated: {
      schema: {
        type: "object",
        properties: {
          itemID: { type: "string" },
          text: { type: "string" },
        },
        required: ["itemID", "text"],
        additionalProperties: false,
      },
    },
  },
})
```
{% endcode %}

### Validation <a href="#validation" id="validation"></a>

An RPC definition describes the shapes of input and output of methods, events and errors. It supports two schema formats:

* JSON Schema, simple and requires no dependencies.
* Any Standard Schema compliant validator
  * Zod
  * Valibot
  * ArkType

### Input and output <a href="#input-and-output" id="input-and-output"></a>

Each method needs an `input` schema for its argument and an `output` schema for its return value. When a method takes or returns nothing, use an empty object schema, call it with `{}` and return `{}`:

{% code title="TypeScript" %}
```ts
refresh: {
  input: { type: "object", additionalProperties: false },
  output: { type: "object", additionalProperties: false },
}
```
{% endcode %}

A method that returns `undefined` fails with `rpc.invalid_output`.

{% code title="TypeScript" %}
```ts
search: {
  input: {
    type: "object",
    properties: { query: { type: "string" } },
    required: ["query"],
  },
  output: {
    type: "object",
    properties: { text: { type: "string" } },
    required: ["text"],
  },
}
```
{% endcode %}

JSON Schema values are `unknown` in TypeScript, so narrow them before use. Standard Schema infers the input and output types.

### Errors <a href="#errors" id="errors"></a>

Add an `errors` map to a method for expected failures. Each key becomes the error’s `type`, and its schema defines the error’s `data`.

{% code title="TypeScript" %}
```ts
errors: {
  not_found: {
    type: "object",
    properties: { query: { type: "string" } },
    required: ["query"],
    additionalProperties: false,
  },
}
```
{% endcode %}

Error names beginning with `rpc.` are reserved by OpenCode.

### Events <a href="#events" id="events"></a>

Add events to the top-level `events` map. Each event has a schema for the data sent to subscribers. The map is required; use `events: {}` when the RPC has no events.

Event data must be an object. Use an empty object schema when there is no data:

{% code title="TypeScript" %}
```ts
events: {
  refreshed: {
    schema: { type: "object", additionalProperties: false },
  },
}
```
{% endcode %}

Scalars, arrays, `null`, and `undefined` are not valid event data.

## Implement <a href="#implement" id="implement"></a>

Register the implementation inside `setup`:

{% code title="src/index.ts" %}
```ts
import { Plugin } from "@opencode/plugin"
import { Acme } from "./rpc.js"

export default Plugin.define({
  id: "acme-plugin",
  async setup(ctx) {
    const registration = await ctx.rpc.register(Acme, {
      search: async (input, context) => {
        const { query } = input as { query: string }
        const text = await findText(query, { signal: context.signal })
        if (!text) return context.error("not_found", "Result not found", { query })
        return { text }
      },
    })

    const acme = ctx.rpc(Acme)
    const result = await acme.search({ query: "hello" })

    await registration.events.emit("updated", { itemID: "item-1", text: "ready" })
  },
})
```
{% endcode %}

After registering the RPC, the same plugin can call it through `ctx.rpc(Acme)`.

The second argument includes `signal` for cancellation and `context.error(...)` for declared errors. You can return or throw the error.

One plugin can register more than one RPC. Disposing the registration removes it.

## Call <a href="#call" id="call"></a>

Once the RPC is registered, it can be called over HTTP or from another plugin.

### HTTP <a href="#http" id="http"></a>

Create an OpenCode client, then use `client.rpc` to create a subclient for the RPC:

{% code title="TypeScript" %}
```ts
import { OpenCode } from "@opencode/client"
import { Acme } from "opencode-acme-plugin/rpc"

const client = OpenCode.make({
  baseUrl: "http://localhost:4096",
})

const acme = client.rpc(Acme)
const result = await acme.search({ query: "hello" })
```
{% endcode %}

### Plugin <a href="#plugin" id="plugin"></a>

Plugins already have an OpenCode client. For example, a TUI plugin can create the same RPC subclient from `context.client`:

{% code title="src/tui.ts" %}
```ts
import { Plugin } from "@opencode/plugin/tui"
import { Acme } from "opencode-acme-plugin/rpc"

export default Plugin.define({
  id: "acme-tui",
  async setup(context) {
    const acme = context.client.rpc(Acme)
    const result = await acme.search({ query: "hello" })
    console.log(result)
  },
})
```
{% endcode %}

A [GUI plugin](gui.md) calls the RPC by its id through the `Server` service. The call needs the `server-rpc` capability, or `server-write` which includes it.

{% code title="gui/init.js" %}
```js
const plugin = require("@opencode/plugin")

module.exports = plugin.defineWindow((ctx) => {
  const Server = ctx.GetService("Server")

  ctx.AddCommand({
    id: "search",
    title: "Search Acme",
    run: async () => {
      const res = await Server.RpcAsync("acme", "search", { query: "hello" })
      if (res.ok) console.log(res.json)
    },
  })
})
```
{% endcode %}

### Subscribe <a href="#subscribe" id="subscribe"></a>

Use `events.on` for a callback and unsubscribe when the listener is no longer needed:

{% code title="TypeScript" %}
```ts
const unsubscribe = acme.events.on("updated", (event) => {
  console.log(event.type, event.location.directory, event.data.text)
})

unsubscribe()
```
{% endcode %}

For an async iterable, use `events.subscribe("updated")`:

{% code title="TypeScript" %}
```ts
for await (const event of acme.events.subscribe("updated")) {
  console.log(event.data.text)
}
```
{% endcode %}

Event subscriptions are live only, so disconnected subscribers miss events.

* Subscribe with the local name, such as `updated`.
* The received type is prefixed, such as `rpc.acme.updated`.
* Each event includes `data` and `location`.
* Plugin unload closes its subscriptions.

External clients receive events from every location, so check `event.location` when needed. The server plugin still needs to be configured and running.
