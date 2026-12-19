---
description: >-
  Attach a global volume to a GPU Pod for elastic, region-independent storage
  that persists across sessions.
---

# Global volumes for Pods

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Global volumes for Pods

> Attach a global volume to a GPU Pod for elastic, region-independent storage that persists across sessions.

Attaching a global volume to a Pod gives it access to elastic, region-independent storage without being locked to a specific data center. The volume persists when the Pod is stopped or deleted, so your data is available the next time you deploy.

If you don't have a global volume yet, [create one first](overview-10.md#create-a-global-volume).

### Attach a global volume to a Pod

You can attach a global volume when deploying a new Pod using either of the following methods.

* **From Storage:** Click your global volume, then click **Configure Pod with volume**. This opens the Pod deployment page with the volume already attached.
* **During Pod deployment:**
  1. Go to **Pods** and click **+ Deploy**.
  2. Select a template and GPU. You must select a GPU before you can attach storage.
  3. Scroll to the **Storage** section.
  4. Under **Persistent storage**, click **+ Add volume**.
  5. Select your volume from the list. Global volumes appear first with a **Global** badge, followed by network volumes labeled with their data center. To create a new global volume here instead, click **+ Create volume**.
  6. Click **Deploy Pod**.

A Pod supports up to four network volumes, all in the Pod's data center, and one global volume at a time. Once a global volume is attached, other global volumes no longer appear in the list.

### Mount paths

The mount path is set at deploy time and does not change while the Pod is running.

A global volume defaults to `/workspace`. If you add a network volume during deployment without changing the global volume's mount path, the deploy flow automatically shifts the global volume to `/workspace-global` so both volumes can be mounted without conflict. The network volume then mounts at `/workspace`.

If you edit the global volume's mount path field during deployment (rather than leaving the default), the network volume is assigned `/workspace-2` instead.

You can verify the volume is mounted by running `ls` on the mount path from the Pod's **Console** tab. For example, if your global volume is at `/workspace-global`:

```bash
ls /workspace-global
```

### Limitations

* **One global volume per Pod:** Each Pod supports a maximum of one global volume at a time, alongside up to four network volumes.

For more limitations that apply to Pods, see [Global volumes: limitations](overview-10.md#limitations).

### Next steps

* [Migrate data from a network volume](overview-10.md#migrate-data-from-a-network-volume)
  * [Deploy a Pod](https://docs.runpod.io/pods/manage-pods)
