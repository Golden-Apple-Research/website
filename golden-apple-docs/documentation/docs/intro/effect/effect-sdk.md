# Effect SDK

`@opencode/sdk/effect` is the Effect-native embedded SDK. Operations return typed Effects and Streams, and closing the owning Scope releases the router, Location services, fibers, and plugin registrations.

{% code title="Terminal" %}
```sh
bun add @opencode/sdk effect@4.0.1
```
{% endcode %}

## Create a host <a href="#create-a-host" id="create-a-host"></a>

Create the host inside `Effect.scoped`, then use its generated API groups or the `sessions` alias.

{% code title="TypeScript" %}
```ts
import { AbsolutePath, Location, OpenCode } from "@opencode/sdk/effect"
import { Effect } from "effect"

const program = Effect.scoped(
  Effect.gen(function* () {
    const opencode = yield* OpenCode.create()
    const session = yield* opencode.sessions.create({
      location: Location.Ref.make({ directory: AbsolutePath.make("/workspace") }),
    })
    yield* opencode.sessions.prompt({
      sessionID: session.id,
      text: "Review the current changes",
    })
    return session
  }),
)

const session = await Effect.runPromise(program)
```
{% endcode %}

The embedded host uses the same schema values, declared errors, request options, and Streams as `@opencode/client/effect`.

{% code title="TypeScript" %}
```ts
const info = yield* opencode.server.info()
const sessions = yield* opencode.sessions.list()
```
{% endcode %}

## Stream events <a href="#stream-events" id="stream-events"></a>

Streaming endpoints return Effect `Stream` values. Fork consumers in the host Scope when they should run in the background.

{% code title="TypeScript" %}
```ts
import { Effect, Stream } from "effect"

yield* opencode.events.subscribe().pipe(
  Stream.runForEach((event) => Effect.logInfo("OpenCode event", { type: event.type })),
  Effect.forkScoped,
)
```
{% endcode %}

## Customize <a href="#customize" id="customize"></a>

Customize your OpenCode instance by registering Effect plugins. Use the embedded host to customize agents, models, tools, and other behavior:

{% code title="TypeScript" %}
```ts
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

const plugin = Plugin.define({
  id: "customize-agent",
  effect: (ctx) =>
    Effect.gen(function* () {
      const agent = ctx.agent
      yield* agent.transform((agents) => {
        agents.update("build", (agent) => {
          agent.description = "Builds features and fixes bugs for our team"
        })
      })
    }),
})

yield* opencode.plugin(plugin)
```
{% endcode %}

See the [full Effect plugins documentation](effect-plugins/) for plugin hooks, transforms, tools, and the complete plugin context.

## Layer <a href="#layer" id="layer"></a>

Use `OpenCode.layer()` when the embedded host should be an application service.

{% code title="TypeScript" %}
```ts
import { OpenCode } from "@opencode/sdk/effect"
import { Effect } from "effect"

const program = Effect.gen(function* () {
  const opencode = yield* OpenCode.Service
  return yield* opencode.server.info()
})

const health = await Effect.runPromise(program.pipe(Effect.provide(OpenCode.layer())))
```
{% endcode %}
