---
description: >-
  Move files between your local machine and Pods with a variety of secure
  transfer methods. See setup and usage details for Runpod Pods.
---

# Transfer files

## Choose your transfer method <a href="#choose-your-transfer-method" id="choose-your-transfer-method"></a>

Runpod supports four different file transfer methods, each optimized for specific use cases:

| Method         | Best for                          | Setup required           | File size limit       |
| -------------- | --------------------------------- | ------------------------ | --------------------- |
| **runpodctl**  | Quick, occasional transfers       | Preinstalled on Pods     | Small to medium files |
| **SCP**        | Standard file operations          | SSH configuration        | Any size              |
| **rsync**      | Large datasets, syncing           | SSH + rsync installation | Any size              |
| **Cloud sync** | Backup, multi-environment sharing | Cloud provider setup     | Provider dependent    |

### runpodctl <a href="#runpodctl" id="runpodctl"></a>

The simplest option for occasional transfers. Uses secure one-time codes and requires no setup since it’s pre-installed on all Pods. Perfect for quick file exchanges. To install `runpodctl` on your local machine, see the [installation guide](https://docs.runpod.io/runpodctl/overview).

### SCP <a href="#scp" id="scp"></a>

A reliable, standard method that works over SSH. Ideal for users comfortable with command-line tools who need to transfer both individual files and directories. To configure your Pod for SSH access, see the ([SSH setup guide](connect-to-a-pod-with-ssh.md)).

### rsync <a href="#rsync" id="rsync"></a>

The most powerful option, featuring incremental transfers, compression, and detailed progress reporting. Essential for large datasets, regular synchronization, and preserving file attributes. To set up `rsync`:

* Configure SSH access (same as for SCP).
* Install rsync on both machines: `apt install rsync`
* Ensure your local machine is running a Linux or WSL environment.

### Cloud sync <a href="#cloud-sync" id="cloud-sync"></a>

Direct synchronization with cloud storage providers like AWS S3, Google Cloud Storage, or Dropbox. Best for creating backups or sharing files across multiple environments. To learn more, see the [cloud sync configuration guide](sync-pod-data-with-cloud-storage-providers.md).

## Transfer with runpodctl <a href="#transfer-with-runpodctl" id="transfer-with-runpodctl"></a>

The [Runpod CLI](https://docs.runpod.io/runpodctl/overview) offers the most straightforward approach to file transfer using secure one-time codes. This method works great for occasional transfers but consider other options for large files.

### Send a file <a href="#send-a-file" id="send-a-file"></a>

From the source machine (your local computer or a Pod), run:

```
runpodctl send YOUR_FILE
```

You’ll see output like this:

```
Sending 'YOUR_FILE' (5 B)
Code is: 8338-galileo-collect-fidel
On the other computer run

runpodctl receive 8338-galileo-collect-fidel
```

The code `8338-galileo-collect-fidel` is your unique, one-time transfer code.

### Receive a file <a href="#receive-a-file" id="receive-a-file"></a>

On the destination machine, use the code provided by the send command:

```
runpodctl receive 8338-galileo-collect-fidel
```

You’ll see confirmation of the transfer:

```
Receiving 'YOUR_FILE' (5 B)

Receiving (<-149.36.0.243:8692)
data.txt 100% |████████████████████| ( 5/ 5B, 0.040 kB/s)
```

## Transfer with SCP <a href="#transfer-with-scp" id="transfer-with-scp"></a>

SCP provides reliable file transfer over SSH connections. Use this method when you need standard command-line file operations.

### Basic syntax <a href="#basic-syntax" id="basic-syntax"></a>

The general format for SCP commands (replace `43201` and `194.26.196.6` with your Pod’s port and IP):

```
scp -P 43201 -i ~/.ssh/id_ed25519 /local/file/path root@194.26.196.6:/destination/file/path
```

{% hint style="success" %}
If your private key is stored elsewhere or you’re using Windows Command Prompt, update the key path accordingly. For quick one-time setups, consider [password-based SSH](connect-to-a-pod-with-ssh.md#password-based-ssh).
{% endhint %}

### Send files to your Pod <a href="#send-files-to-your-pod" id="send-files-to-your-pod"></a>

Transfer a single file:

```
scp -P 43201 -i ~/.ssh/id_ed25519 ~/documents/example.txt root@194.26.196.6:/root/example.txt
```

Transfer a directory (use `-r` for recursive copying):

```
scp -r -P 43201 -i ~/.ssh/id_ed25519 ~/documents/example_dir root@194.26.196.6:/root/example_dir
```

### Download files from your Pod <a href="#download-files-from-your-pod" id="download-files-from-your-pod"></a>

Simply reverse the source and destination:

```
scp -P 43201 -i ~/.ssh/id_ed25519 root@194.26.196.6:/root/example.txt ~/documents/example.txt
```

## Transfer with rsync <a href="#transfer-with-rsync" id="transfer-with-rsync"></a>

`rsync` offers advanced synchronization features and is the best choice for large datasets or regular backup operations.

{% hint style="warning" %}
`rsync` requires a Linux environment or WSL on Windows.
{% endhint %}

### Basic syntax <a href="#basic-syntax-2" id="basic-syntax-2"></a>

```
rsync -e "ssh -p 43201" /source/file/path root@194.26.196.6:/destination/file/path
```

### Essential flags <a href="#essential-flags" id="essential-flags"></a>

* `-a` (archive) - Preserves permissions, timestamps, and attributes (essential for directories)
* `-v` (verbose) - Shows detailed transfer information
* `-z` (compress) - Compresses data during transfer (saves bandwidth, uses more CPU)
* `-p` (progress) - Displays transfer progress
* `-d` (delete) - Removes files from destination that don’t exist in source

### Send files to your Pod <a href="#send-files-to-your-pod-2" id="send-files-to-your-pod-2"></a>

Transfer with progress and compression:

```
rsync -avz -e "ssh -p 43201" ~/documents/example.txt root@194.26.196.6:/root/example.txt
```

### Download from your Pod <a href="#download-from-your-pod" id="download-from-your-pod"></a>

```
rsync -avz -e "ssh -p 43201" root@194.26.196.6:/root/example.txt ~/documents/example.txt
```

### Directory synchronization <a href="#directory-synchronization" id="directory-synchronization"></a>

Transfer directory contents only (note the trailing slash):

```
rsync -avz -e "ssh -p 43201" ~/documents/example_dir/ root@194.26.196.6:/root/example_dir/
```

Transfer the directory itself (no trailing slash):

```
rsync -avz -e "ssh -p 43201" ~/documents/example_dir root@194.26.196.6:/root/
```

### Incremental transfers <a href="#incremental-transfers" id="incremental-transfers"></a>

rsync’s key advantage is intelligent synchronization. Files that already exist at the destination aren’t transferred again: First transfer (full copy):

```
rsync -avz -e "ssh -p 43201" ~/documents/example.txt root@194.26.196.6:/root/example.txt
sending incremental file list
example.txt
             119 100%    0.00kB/s    0:00:00 (xfr#1, to-chk=0/1)

sent 243 bytes  received 35 bytes  185.33 bytes/sec
total size is 119  speedup is 0.43
```

Second transfer (minimal data):

```
rsync -avz -e "ssh -p 43201" ~/documents/example.txt root@194.26.196.6:/root/example.txt
sending incremental file list

sent 120 bytes  received 12 bytes  88.00 bytes/sec
total size is 119  speedup is 0.90
```

## Sync with cloud storage <a href="#sync-with-cloud-storage" id="sync-with-cloud-storage"></a>

Connect your Pod storage directly to cloud providers for seamless backup and synchronization. To set up cloud sync:

1. Navigate to your **My Pods** page
2. Click the **Cloud Sync** option for your Pod
3. Follow the provider-specific configuration steps

For detailed setup instructions with AWS S3, Google Cloud Storage, Azure, Backblaze, and Dropbox, see the [cloud sync configuration guide](sync-pod-data-with-cloud-storage-providers.md).

## Transfer with Google Drive <a href="#transfer-with-google-drive" id="transfer-with-google-drive"></a>

You can also use these Colab notebooks to transfer files between Pods and Google Drive:

* <a href="https://colab.research.google.com/drive/1UaODD9iGswnKF7SZfsvwHDGWWwLziOsr#scrollTo=2nlcIAY3gGLt" target="_blank">Send files</a>
* <a href="https://colab.research.google.com/drive/1ot8pODgystx1D6_zvsALDSvjACBF1cj6#scrollTo=RF1bMqhBOpSZ" target="_blank">Receive files</a>

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

Here are some common issues and possible fixes: **Connection refused errors:**

* Verify SSH is properly configured on your Pod.
* Check that the correct port and IP address are being used.
* Ensure port 22 is exposed in your Pod configuration.

**Permission denied:**

* Confirm your SSH key is correctly specified with `-i`
* Verify the key has appropriate permissions (`chmod 600 ~/.ssh/id_ed25519`)
* Try password-based authentication for quick tests.

**Large file transfers timing out:**

* Use `rsync` instead of SCP for better reliability.
* Add the `-z` flag to compress data during transfer.
* Consider splitting very large files before transfer.

Last modified on July 20, 2026<a href="https://github.com/runpod/docs/edit/main/pods/storage/transfer-files.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/storage/transfer-files" target="_blank">Raise issue</a>
