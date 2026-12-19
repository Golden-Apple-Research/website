---
description: >-
  Run AI workloads on the GPUs you own and on Runpod cloud from one console. Use
  your own hardware first, and Runpod cloud can handle overflow.
---

# Runpod Hybrid Cloud

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Runpod Hybrid Cloud

> Run AI workloads on the GPUs you own and on Runpod cloud from one console. Use your own hardware first, and Runpod cloud can handle overflow.

Runpod Hybrid Cloud lets you bring hardware you already own under the same console, CLI, and APIs your team uses on Runpod. Use your own compute first, and Runpod cloud can handle overflow when you need more capacity.

### Requirements

Runpod Hybrid Cloud is available to organizations only. The Runpod team must enable Hybrid Cloud for your organization before it appears in your console. [Contact us](https://www.runpod.io/hybrid-cloud) to get set up.

### How it works

**1. Add your compute**

In the console, select **Hybrid cloud** in the left sidebar and click **Add compute**. Give your compute a name and click **Next**.

**2. Install the host controller**

Copy the install command that appears and paste it into an SSH session on your machine. This installs the Runpod host controller, a small program that connects your machine to Runpod over an encrypted connection. Open the required firewall ports, then reboot. For full instructions, see [Set up private compute](set-up-private-compute.md).

**3. Wait for verification**

Runpod runs automated hardware checks in the background. Verification usually takes about 10 minutes, and you don't need to do anything. When verification is complete, your compute's status changes to **Online** and its GPU type appears in the console.

**4. Deploy from the same console**

Your team deploys Pods exactly as they would for any Runpod machine. In the GPU picker, the **Private compute** tab shows your available hardware. The deploy experience is identical to standard Runpod Pods. See [Deploy Pods on your private compute](deploy-pods-on-your-private-compute.md). The **Hybrid Cloud** page shows how many GPUs on your private compute are in use at any time.

### What you get

**One control plane across owned and cloud compute**

Manage the hardware you own and Runpod cloud as a single estate. No scheduling scripts, access tickets, or per-silo tooling.

**Consistent developer experience**

Your team gets the same Runpod console, CLI, and APIs on the hardware you own. SSH still works.

**Your hardware, your data, your boundary**

You own the hardware and the data on it. Runpod orchestrates it without taking ownership. Everything you onboard is visible only to your organization.

**No lock-in**

The host controller uninstalls cleanly. Your workloads are standard containers.

### Who it's for

Runpod Hybrid Cloud is built for teams that own GPU infrastructure and want to put it to work without replatforming.

* **Research institutions and universities**: Give researchers self-service access to the institution's GPUs, with Runpod cloud absorbing overflow when the queue is full.
* **Enterprise teams**: Unify on-prem clusters, hyperscaler reservations, and Runpod cloud under one control plane with org-scoped governance.
* **AI-native startups**: Focus on your core product instead of building your own abstraction across compute providers. Runpod gives you a provider-agnostic API layer out of the box, so you can run on your own hardware first and burst to Runpod cloud when demand spikes, without changing how your team deploys.

### Security

The host controller connects your machine to Runpod over an encrypted overlay network. Everything you onboard is scoped to your organization and isn't visible to other customers. For network requirements, see [Set up private compute](set-up-private-compute.md#requirements). For security reviews, you get a direct line to Runpod engineers to walk the architecture.

### Get started

Runpod Hybrid Cloud is in alpha and available to select customers, and the Runpod team works with you directly to set up your machines. [Request a demo](https://www.runpod.io/hybrid-cloud) to get started.

### Next steps

* [Set up private compute](set-up-private-compute.md).
* [Deploy Pods on your private compute](deploy-pods-on-your-private-compute.md).
* [Troubleshoot private compute](troubleshoot-private-compute.md).
