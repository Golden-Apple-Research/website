# SDK overview

`@opencode/sdk` hosts OpenCode directly inside your application. Unlike the [network client](../../client/javascript/), it assembles the OpenCode server and routes API calls through its HTTP router in memory. It opens no HTTP listener and adds no network hop between the client and server.

For Cloudflare Durable Objects, see the [Cloudflare guide](../cloudflare.md).

Install the SDK:

{% code title="Terminal" %}
```sh
bun add @opencode/sdk
```
{% endcode %}

## Create a host <a href="#create-a-host" id="create-a-host"></a>

`OpenCode.create()` returns an explicitly owned host. Use `await using` to release its router, Location services, fibers, and scoped plugin registrations:

{% code title="TypeScript" %}
```ts
import { OpenCode } from "@opencode/sdk"

await using opencode = await OpenCode.create()
const session = await opencode.sessions.create({
  location: { directory: "/workspace" },
})

await opencode.sessions.prompt({
  sessionID: session.id,
  text: "Review the current changes",
})
```
{% endcode %}

Call `await opencode.close()` explicitly when explicit resource management is not available.

The embedded host uses the same Promise values, declared errors, request options, and `AsyncIterable` streams as `@opencode/client`. It exposes the full generated client and adds the convenience aliases `sessions` and `events` for the session and event groups.

## Worktrees <a href="#worktrees" id="worktrees"></a>

Worktree operations require a `projectID`. Create and refresh load configuration and plugins from the project’s saved canonical checkout. List reads saved inventory only; remove activates canonical plugins and uses the recorded strategy, failing if that strategy is unavailable.

{% code title="TypeScript" %}
```ts
const projectID = session.projectID
const worktree = await opencode.worktree.create({ projectID, name: "task" })
await opencode.worktree.refresh({ projectID })
await opencode.worktree.remove({ projectID, directory: worktree.directory, force: false })
```
{% endcode %}

Refresh discovers worktrees across known checkout roots using all available strategies. Register a custom strategy through a [plugin’s worktree transform](../../plugins/server.md#worktrees).

## Stream events <a href="#stream-events" id="stream-events"></a>

{% code title="TypeScript" %}
```ts
for await (const event of opencode.events.subscribe()) {
  console.log(event.type)
}
```
{% endcode %}

Pass an `AbortSignal` through the generated request options, or leave an iteration to cancel its response body.

## Customize <a href="#customize" id="customize"></a>

Customize your OpenCode instance by registering plugins. Pass plugins to `OpenCode.create()` to customize agents, models, tools, and other behavior when the embedded host starts:

{% code title="TypeScript" %}
```ts
import { Plugin } from "@opencode/plugin"
import { OpenCode } from "@opencode/sdk"

const plugin = Plugin.define({
  id: "customize-agent",
  async setup(ctx) {
    await ctx.agent.transform((agents) => {
      agents.update("build", (agent) => {
        agent.description = "Builds features and fixes bugs for our team"
      })
    })
  },
})

await using opencode = await OpenCode.create({ plugins: [plugin] })
```
{% endcode %}

Call `await opencode.plugin(plugin)` to register another plugin after startup.

See the [full plugins documentation](../../plugins/server.md) for plugin hooks, transforms, tools, and the complete plugin context.
