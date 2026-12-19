---
description: >-
  Opt in to experimental Runpod console features before they’re generally
  available. Review setup steps and core concepts for building on Runpod.
---

# Early access features

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Early access features

> Opt in to experimental Runpod console features before they're generally available. Review setup steps and core concepts for building on Runpod.

Early access lets you opt in to experimental Runpod console features before they're generally available. These features are still in active development, so they may change, behave unexpectedly, or be removed before a full release. Enabling them is a good way to try new workflows early and help shape them with your feedback.

Early access settings apply only to your console experience. Turning a feature on or off doesn't affect your running Pods, endpoints, or other resources.

### What is Early access

Early access is a section of the Runpod console where you can enable and disable in-development features one at a time. Each feature is opt-in: it stays off until you turn it on, and you can turn it off again at any time. Because these features are experimental, the available set changes over time as features graduate to general availability or are retired.

### Enable or disable a feature

To manage your Early access features:

1. In the Runpod console, open your account menu and select **Early access**.
2. Find the feature you want to try in the list of available experiments.
3. Toggle the feature on to enable it, or off to disable it.

Your choice takes effect immediately, and you can change it as often as you like.

### Submit feedback

Early access features include an in-page feedback form so you can tell the Runpod team what's working and what isn't. Use it to report bugs, suggest improvements, or share your overall impressions. Your feedback directly informs how each feature evolves and whether it moves toward general availability.
