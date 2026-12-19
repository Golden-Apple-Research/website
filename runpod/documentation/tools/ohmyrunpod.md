---
description: >-
  Community solution for easy (SFTP) setup on Runpod. Review installation,
  configuration, and usage guidance for this community solution on Runpod.
---

# OhMyRunpod

## What is OhMyRunpod? <a href="#what-is-ohmyrunpod" id="what-is-ohmyrunpod"></a>

OhMyRunpod is a Python package that solves one of the most common Runpod user challenges: **easily transferring files to and from your Pod**. While OhMyRunpod includes various features, **the SFTP setup functionality** is the one we want to highlight to help get you started with file transfer software such as FileZilla or similar tools.

{% hint style="info" %}
Check the repository for additional features, updates, and documentation: <a href="https://github.com/kodxana/OhMyRunpod-python" target="_blank">github.com/kodxana/OhMyRunpod-python</a>
{% endhint %}

## Key features <a href="#key-features" id="key-features"></a>

## Easy File Transfer <a href="#r_4mimndq6lkn4t9" id="r_4mimndq6lkn4t9"></a>

Simplified file transfer between your local machine and Runpod instances using SFTP or Croc

## Automatic SSH Setup <a href="#r_8mimndq6lkn4t9" id="r_8mimndq6lkn4t9"></a>

Automatically configures SSH access with secure key generation and password management

## Requirements <a href="#requirements" id="requirements"></a>

Before getting started with OhMyRunpod, make sure you have:

* An active Runpod account with a running Pod.
* Python 3.6 or higher installed on your local machine.
* Port 22 exposed in your Pod’s TCP ports configuration (for SFTP transfers).

## Installation <a href="#installation" id="installation"></a>

Install OhMyRunpod using pip:

```
pip install OhMyRunpod
```

## Quick start: file transfer <a href="#quick-start-file-transfer" id="quick-start-file-transfer"></a>

The most common use case for OhMyRunpod is transferring files between your local machine and Runpod instances. 1

Ensure Port 22 is Exposed

Before starting, make sure port 22 is exposed in your Pod. This is required for SFTP transfers.To expose port 22:

1. Go to your Pod in the Runpod console
2. Click **Edit Pod**
3. Under the **TCP Ports** section, add port `22`
4. Save the changes

{% hint style="warning" %}
**Data loss warning**: Changing TCP ports will restart your pod and **erase all data outside of `/workspace`**. Ensure all important files are in `/workspace` (the default persistent directory) before making port changes.
{% endhint %}

2

Run the file transfer command

Execute the file transfer command:

```
OhMyRunpod --file-transfer
```

3

Choose a transfer method

You’ll be presented with transfer options:

* **Croc**: Easy peer-to-peer file transfer (recommended for quick transfers)
* **SFTP**: Traditional file transfer via SSH/SFTP clients (recommended for persistent connections)

Use arrow keys to navigate and Enter to select.4

SFTP setup complete

If you choose SFTP, OhMyRunpod will automatically:

* Install and configure SSH server
* Set up SSH keys
* Generate a secure password
* Create connection scripts for your operating system

The tool provides:

* Complete connection information (server address, port, username, password)
* Platform-specific connection instructions for FileZilla, WinSCP, Command Line, and VS Code
* Password saved to `/workspace/root_password.txt` for reference

## What can you do after setup? <a href="#what-can-you-do-after-setup" id="what-can-you-do-after-setup"></a>

Once SFTP is configured, you can:

* **Upload datasets**: Transfer training data directly to `/workspace/`
* **Download models**: Pull trained checkpoints back to your local machine
* **Sync code**: Use VS Code Remote-SSH for live editing
* **Backup files**: Regular backups of important work
* **Use any SFTP client**: FileZilla, WinSCP, or command line tools

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

<details>

<summary>Connection refused on port 22</summary>

**Problem:** Cannot connect via SFTP, getting “Connection refused” error**Solution:**

1. Ensure port 22 is exposed in your Pod (Pod > Edit Pod > TCP Ports > Add 22)
2. Restart your Pod after adding the port
3. Re-run `OhMyRunpod --file-transfer` to reconfigure SSH

</details>

<details>

<summary>Permission denied when connecting</summary>

**Problem:** Getting “Permission denied” when trying to connect via SFTP**Solution:**

1. Check that you’re using the correct password from `/workspace/root_password.txt`
2. Ensure you’re using username `root`
3. Verify the port number matches what’s shown in the connection details

</details>

<details>

<summary>SFTP client can't find host</summary>

**Problem:** SFTP client cannot resolve the host address**Solution:**

1. Verify your Pod is running and not stopped
2. Check that you’re using the correct IP address and port from the connection details
3. Ensure your network allows outbound connections to the Runpod IP range

</details>

## Tips <a href="#tips" id="tips"></a>

* The password is automatically saved to `/workspace/root_password.txt` for your reference.
* For large file transfers, use a dedicated SFTP client like FileZilla or WinSCP instead of the command line.

## More community solutions <a href="#more-community-solutions" id="more-community-solutions"></a>

Have a tool that solves common Runpod problems? Community contributions are welcome! Share your solutions in the <a href="https://discord.com/invite/runpod" target="_blank">Runpod Discord</a> community.

## Related Runpod documentation <a href="#related-runpod-documentation" id="related-runpod-documentation"></a>

* [SSH Configuration Guide](https://docs.runpod.io/pods/configuration/use-ssh)
* [Managing Pods](https://docs.runpod.io/pods/manage-pods)
* [Connecting to Pods](https://docs.runpod.io/pods/connect-to-a-pod)

Last modified on July 27, 2026<a href="https://github.com/runpod/docs/edit/main/community-solutions/ohmyrunpod/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/community-solutions/ohmyrunpod/overview" target="_blank">Raise issue</a>
