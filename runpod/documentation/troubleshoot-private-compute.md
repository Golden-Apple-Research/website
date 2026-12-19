---
description: >-
  Fix common Runpod Hybrid Cloud problems, including failed verification checks,
  compute stuck in a status, and missing GPUs in the picker.
---

# Troubleshoot private compute

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Troubleshoot private compute

> Fix common Runpod Hybrid Cloud problems, including failed verification checks, compute stuck in a status, and missing GPUs in the picker.

This page covers the most common problems when you connect and use private compute, and what to do about each.

### Verification failed

When your compute's status is **Verification failed**, one or more automated checks found a problem with the machine or its configuration. Running verification again without changing anything gives the same result. Fix the underlying issue first, then run verification again.

To see which checks failed, open your compute on the **Hybrid Cloud** page and go to the **Verifications** tab. Checks are grouped by area: GPU, Storage, Network, OS & kernel, Docker, and Runpod agent. After you fix the problem, click **Re-run verification** on the same tab.

#### Runpod configuration file present and valid

The file `/etc/runpod/config.json` is missing or invalid. The networking command from the onboarding window creates this file.

To fix this:

1. Run the networking command from the onboarding window again.
2.  Check that the file exists and that `publicIp` shows your machine's public IP address:

    ```bash
    cat /etc/runpod/config.json
    ```
3. Reboot the machine, then run verification again.

#### Docker storage mount uses a stable disk identifier

The Docker disk is mounted in `/etc/fstab` by its device name, such as `/dev/sdb` or `/dev/md0`, instead of by its UUID. Device names can change when the machine reboots, which can stop the Docker disk from mounting.

To fix this:

1.  Find the UUID of the Docker disk:

    ```bash
    sudo blkid
    ```
2.  In `/etc/fstab`, replace the device name on the `/var/lib/docker` line with the UUID. For example:

    ```
    UUID=DISK_UUID  /var/lib/docker  xfs  defaults  0  0
    ```
3.  Check that the disk mounts correctly, then run verification again:

    ```bash
    sudo mount -a
    ```

#### GPU driver uses the supported package variant

The machine has the wrong variant of the NVIDIA driver installed, usually the server variant packages. Runpod requires the open kernel module variant, and the Runpod installer installs the driver for you.

To fix this, remove any NVIDIA driver packages you installed before onboarding, reboot the machine, and run verification again. To see which NVIDIA packages are installed, run:

```bash
dpkg -l | grep nvidia
```

#### Swap absent from fstab or Swap disabled

Swap is turned on, or `/etc/fstab` still has a swap entry. Runpod requires swap to be off.

To fix this:

1.  Turn off swap:

    ```bash
    sudo swapoff -a
    ```
2. In `/etc/fstab`, delete or comment out any line with `swap` in it, so swap stays off after a reboot.
3. Run verification again.

### Verification timed out

**Verification timed out** means Runpod couldn't connect to your machine to run the checks. To fix this:

1. Make sure `sshd` is listening on all network interfaces, not only on localhost.
2. Check that your firewall, and your cloud provider's firewall if you use one, allows the traffic listed in [Network requirements](set-up-private-compute.md#network-requirements).
3. Run verification again.

### Compute stuck in pending install

**Pending install** means Runpod hasn't heard from the host controller yet. To fix this:

1. Make sure the install command finished without errors. If you aren't sure, run it again.
2. Check that the machine can make outbound connections to the internet.
3. Confirm that you ran the networking command and rebooted the machine.

### Compute stuck in verification in progress

Verification usually takes about 10 minutes. If your compute stays in **Verification in progress** for longer than 30 minutes, [contact Runpod support](troubleshoot-private-compute.md#get-help) with the compute name, and they'll help you complete verification.

### Compute is offline

**Offline** means your compute is verified but isn't available for workloads. [Contact Runpod support](troubleshoot-private-compute.md#get-help) with the compute ID shown on the compute's **Details** tab.

### Compute doesn't appear in the GPU picker

If you can't find your compute's GPU when you deploy a Pod:

* Check that your compute's status is **Online** on the **Hybrid Cloud** page. Compute in any other status can't accept Pods.
* Make sure you've selected the organization that owns the compute in the console.
* Check whether every GPU on your compute is already in use. The **Hybrid Cloud** page shows current usage.

### Get help

Runpod Hybrid Cloud is in alpha, and each customer works with the Runpod team during onboarding. If these steps don't fix the problem, contact Runpod support and include the compute name, compute ID, and current status.

### Next steps

* [Set up private compute](set-up-private-compute.md).
* [Deploy Pods on your private compute](deploy-pods-on-your-private-compute.md).
