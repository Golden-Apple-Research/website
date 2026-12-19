---
description: >-
  Web-based GUI for easy file browsing, uploading, downloading, and media
  viewing on Runpod. Review setup and usage guidance for this Runpod community
  solution.
---

# CopyParty file manager

## Set up CopyParty on Runpod <a href="#set-up-copyparty-on-runpod" id="set-up-copyparty-on-runpod"></a>

CopyParty provides a webbased GUI that makes file management simple on Runpod instances. With its intuitive interface, you can browse directories, upload/download files, preview images and videos, and manage your Pod’s filesystem without complex command-line operations.

## About CopyParty <a href="#about-copyparty" id="about-copyparty"></a>

CopyParty is an open-source project created that provides a portable file server with a web UI. It’s perfect for managing files on cloud GPU instances where traditional file transfer methods might be cumbersome. For a video demonstration, you can watch the <a href="https://www.youtube.com/watch?v=15_-hgsX2V0" target="_blank">creator’s YouTube tutorial</a>.

{% hint style="info" %}
Check the repository for additional features, updates, and documentation: <a href="https://github.com/9001/copyparty" target="_blank">github.com/9001/copyparty</a>
{% endhint %}

## Requirements <a href="#requirements" id="requirements"></a>

To use CopyParty on Runpod, you need:

* **Terminal access to your Pod** - Either through web terminal or Jupyter Labs terminal.
* An available HTTP port on your Pod.
* A supported OS in the Docker base image.

{% hint style="info" %}
CopyParty has been tested on Ubuntu-based Docker images and Runpod Official templates. When using custom templates or alternative Docker bases (like Python Slim) you may encounter file system dependency errors. Refer to the <a href="https://github.com/9001/copyparty" target="_blank">GitHub repository</a> for details on OS support.
{% endhint %}

### Verifying terminal access <a href="#verifying-terminal-access" id="verifying-terminal-access"></a>

You can access the terminal in two ways:

#### Option 1: Web terminal <a href="#option-1-web-terminal" id="option-1-web-terminal"></a>

If you see this option when clicking “Connect” on your Pod page, you have web terminal access:&#x20;

#### Option 2: JupyterLab terminal <a href="#option-2-jupyterlab-terminal" id="option-2-jupyterlab-terminal"></a>

If you have JupyterLab installed on your Pod, you can access the terminal there:&#x20;

## Installation steps <a href="#installation-steps" id="installation-steps"></a>

### Step 1: Access your Pod settings <a href="#step-1-access-your-pod-settings" id="step-1-access-your-pod-settings"></a>

Navigate to your Pod page and locate the settings:&#x20;

### Step 2: Add an HTTP port <a href="#step-2-add-an-http-port" id="step-2-add-an-http-port"></a>

{% hint style="warning" %}
**Adding a new port will restart your Pod and erase any data not stored in `/workspace`**&#x42;efore proceeding, ensure all important files are saved in `/workspace` or backed up elsewhere. Any installed libraries or files outside of `/workspace` will be lost.
{% endhint %}

Add a dedicated HTTP port for the CopyParty interface. If port 8888 is already in use (common for Jupyter), try port 8000 or another available port.&#x20;

### Step 3: Install and run CopyParty <a href="#step-3-install-and-run-copyparty" id="step-3-install-and-run-copyparty"></a>

Open your terminal (web terminal or Jupyter terminal) and run one of the following commands:

#### Option 1: Standard installation <a href="#option-1-standard-installation" id="option-1-standard-installation"></a>

Run CopyParty directly (the session will end if you close the terminal):

```
curl -LsSf https://astral.sh/uv/install.sh | sh && source $HOME/.local/bin/env && uv tool run copyparty -p 8000 --allow-csrf
```

Replace `-p 8000` with your chosen port number if different.

#### Option 2: Background installation with tmux <a href="#option-2-background-installation-with-tmux" id="option-2-background-installation-with-tmux"></a>

To keep CopyParty running even after closing the terminal, use `tmux`:

```
apt-get update && apt-get install tmux -y && tmux new-session -d -s copyparty 'curl -LsSf https://astral.sh/uv/install.sh | sh && source $HOME/.local/bin/env && uv tool run copyparty -p 8000 --allow-csrf' && tmux attach -t copyparty
```

{% hint style="info" %}
**What is tmux?**`tmux` (terminal multiplexer) is a tool that lets you run terminal sessions in the background. Think of it as a way to keep programs running even after you close your terminal window, like minimizing an app instead of closing it. This is particularly useful on Runpod where you want CopyParty to keep running even if you disconnect.For a more in-depth tmux tutorial, check out this <a href="https://www.youtube.com/watch?v=nTqu6w2wc68" target="_blank">comprehensive video guide</a>.
{% endhint %}

This command:

1. Installs tmux (a terminal multiplexer)
2. Creates a new tmux session named “copyparty”
3. Runs CopyParty in the background
4. Attaches you to the session to see the output

{% hint style="success" %}
**Quick tmux Commands**

* To detach from tmux and leave CopyParty running: Press `Ctrl+B` then `D`
* To reattach to the session later: `tmux attach -t copyparty`
* To stop CopyParty: Reattach and press `Ctrl+C`
{% endhint %}

### Step 4: Access the CopyParty interface <a href="#step-4-access-the-copyparty-interface" id="step-4-access-the-copyparty-interface"></a>

Once CopyParty is running, click on the port number in your Runpod dashboard:&#x20;

## Using CopyParty <a href="#using-copyparty" id="using-copyparty"></a>

### File navigation <a href="#file-navigation" id="file-navigation"></a>

The interface displays your file system on the left side:&#x20;

### Uploading files <a href="#uploading-files" id="uploading-files"></a>

Simply drag and drop files into the interface to upload them:&#x20;

### Downloading files <a href="#downloading-files" id="downloading-files"></a>

To download files:

1. Click on files to select them (they’ll be highlighted in pink)
2. Use the buttons in the bottom right:
   * **“dl”** - Download individual files
   * **“zip”** - Download multiple files as a zip archive



## Tips and best practices <a href="#tips-and-best-practices" id="tips-and-best-practices"></a>

1. **Data Persistence**: Always store important files in `/workspace` to survive pod restarts
2. **Port Selection**: Choose a port that doesn’t conflict with other services (avoid 8888 if using Jupyter)
3. **Large Files**: CopyParty handles large file transfers well, making it ideal for model weights and datasets

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Session ends when terminal closes <a href="#session-ends-when-terminal-closes" id="session-ends-when-terminal-closes"></a>

Use the tmux option (Option 2) to keep CopyParty running in the background

## Alternative file transfer methods <a href="#alternative-file-transfer-methods" id="alternative-file-transfer-methods"></a>

While CopyParty provides an excellent web-based solution, Runpod also supports:

* Direct SSH/SCP transfers (if SSH is enabled)
* JupyterLab file browser
* [Runpod CLI](https://docs.runpod.io/runpodctl/overview) tool
* [Cloud storage integration](https://docs.runpod.io/pods/storage/cloud-sync) (S3, Google Drive, etc.)

Choose the method that best fits your workflow and security requirements.Last modified on September 2, 2026<a href="https://github.com/runpod/docs/edit/main/community-solutions/copyparty-file-manager/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/community-solutions/copyparty-file-manager/overview" target="_blank">Raise issue</a>
