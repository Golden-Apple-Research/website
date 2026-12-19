---
description: >-
  Learn what the runpod-sdk-runtime package does, where its source lives, and
  when you need to think about it separately from the runpod Python SDK.
---

# Runpod SDK runtime

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Runpod SDK runtime

> Learn what the runpod-sdk-runtime package does, where its source lives, and when you need to think about it separately from the runpod Python SDK.

When you run an app built with the Runpod SDK, two pieces of code are involved:

* **The SDK** (`runpod`) runs on your machine. It defines your app, talks to the Runpod API, and powers the `rp` CLI.
* **The runtime** (`runpod-sdk-runtime`) runs on each worker. It loads your code, binds storage and other resources, and executes your functions when requests arrive.

The runtime used to ship inside the SDK. It now lives in its own repository, [runpod-workers/sdk-runtime](https://github.com/runpod-workers/sdk-runtime), and is released as a separate package. This lets Runpod ship runtime fixes and update worker images without requiring you to upgrade the SDK, and the reverse.

### How the runtime gets onto workers

You don't install the runtime yourself. Runpod handles it in one of two ways, depending on how your resource is configured:

* **Default images.** Runpod's worker images come with the runtime already installed and cached on Runpod machines, so workers start without an extra install step.
* **Custom images.** If you set `image=` on a resource, the worker installs `runpod-sdk-runtime` when it starts. Your image needs Python and `pip`, and the worker needs network access to the package index.

### When you need the runtime separately

Most users never interact with the runtime directly. You might need to think about it in these cases:

* **You use a custom container image.** The image must be able to install `runpod-sdk-runtime` at startup. If the install fails, the worker can't start and requests time out.
* **You need a specific runtime version.** For example, to pick up a fix before it reaches the default images, or to pin a known-good version.
* **You're debugging worker startup.** Worker logs that mention the runtime or its bootstrap step come from this package, not from your code or the SDK.
* **You want to read or contribute to the worker-side code.** It lives in the [runpod-workers/sdk-runtime](https://github.com/runpod-workers/sdk-runtime) repository, not in runpod-python.

### Serverless workers you build yourself

The runtime is only used by apps defined with `runpod.App`. If you build your own worker container with a handler function and `runpod.serverless.start`, you don't need the runtime. Keep installing the `runpod` package in your image as before. See [Handler functions](https://docs.runpod.io/serverless/workers/handler-functions).

### Next steps

* [Read the SDK overview](runpod-python-sdk.md).
* [Migrate from Flash](migrate-from-flash-to-the-runpod-sdk.md) if you have an existing Flash project.
