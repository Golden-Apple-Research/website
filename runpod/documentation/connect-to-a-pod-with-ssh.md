---
description: >-
  Manage Pods from your local machine using SSH. Review setup, configuration,
  storage, networking, and operations guidance for Runpod Pods.
---

# Connect to a Pod with SSH

SSH provides secure, reliable access to your Pod for long-running processes and full shell capabilities.

## Connection methods <a href="#connection-methods" id="connection-methods"></a>

| Method                                                                                                  | SCP/SFTP support | Setup               | Best for                          |
| ------------------------------------------------------------------------------------------------------- | ---------------- | ------------------- | --------------------------------- |
| [**Basic SSH**](connect-to-a-pod-with-ssh.md#basic-ssh-with-key-authentication)                         | No               | SSH key             | Quick access, most Pods           |
| [**Full SSH (public IP)**](connect-to-a-pod-with-ssh.md#full-ssh-via-public-ip-with-key-authentication) | Yes              | SSH key + public IP | File transfers, full SSH features |
| [**Password-based**](connect-to-a-pod-with-ssh.md#password-based-ssh)                                   | Yes              | Script + public IP  | Quick setup, temporary access     |

SSH key authentication is recommended for security and convenience.

## Set up SSH access <a href="#set-up-ssh-access" id="set-up-ssh-access"></a>

Before connecting, [add your SSH public key to the Credentials page](https://docs.runpod.io/get-started/credentials#ssh-public-keys).

### Override your public key for a specific Pod <a href="#override-your-public-key-for-a-specific-pod" id="override-your-public-key-for-a-specific-pod"></a>

Runpod will attempt to automatically inject the public SSH keys added in your account settings for authentication when connecting using the [basic terminal method](connect-to-a-pod-with-ssh.md#basic-ssh-with-key-authentication). If you prefer to use a different public key for a specific Pod, you can override the default by setting the `SSH_PUBLIC_KEY` [environment variable](environment-variables.md) for that Pod.

{% hint style="warning" %}
**Org Pods only:** SSH keys on org Pods are managed exclusively through <a href="https://console.runpod.io/user/credentials" target="_blank">account settings</a>. Runpod removes the `SSH_PUBLIC_KEY` environment variable, keys added manually to `authorized_keys`, and keys built into the image. Keys saved in account settings sync to running Pods within a minute.
{% endhint %}

## Basic SSH with key authentication <a href="#basic-ssh-with-key-authentication" id="basic-ssh-with-key-authentication"></a>

All Pods provide a basic SSH connection that is proxied through Runpod’s systems. This method does not support commands like SCP (Secure Copy Protocol) or SFTP (SSH File Transfer Protocol). 1

Generate an SSH key pair

Ensure you have an [SSH public key added to your account](https://docs.runpod.io/get-started/credentials#ssh-public-keys).2

Open your Pod's connect tab

Navigate to the <a href="https://console.runpod.io/pods" target="_blank">Pods page</a> in the Runpod console. Select the Pod you want to connect to from the list to open its connection options.3

Copy the SSH command

In the Pod’s **Connect** tab, copy the command listed under **SSH**. It should look something like this:

```
ssh 8y5rumuyb50m78-6441103b@ssh.runpod.io -i ~/.ssh/id_ed25519
```

{% hint style="warning" %}
If you saved your key to a custom location, use that specific path after the `-i` flag instead.
{% endhint %}

4

Run the SSH command

Run the copied command in your local terminal to connect to your Pod.

## Full SSH via public IP with key authentication <a href="#full-ssh-via-public-ip-with-key-authentication" id="full-ssh-via-public-ip-with-key-authentication"></a>

For full SSH capabilities, including SCP and SFTP for file transfers, you need to rent an instance that supports a public IP address and ensure an SSH daemon is running within your Pod. If you’re using a Runpod official template such as Runpod PyTorch or Stable Diffusion, full SSH access is already configured for you, so no additional setup is required. However, if you’re using a custom template, ensure that TCP port 22 is exposed and that the SSH daemon is running inside your Pod. If it isn’t, add the Docker command below to your template. Or, if you already have a custom start command, replace `sleep infinity` at the end of your command with this one:

```
bash -c 'apt update; \
DEBIAN_FRONTEND=noninteractive apt-get install openssh-server -y; \
mkdir -p ~/.ssh; \
cd ~/.ssh; \
chmod 700 ~/.ssh; \
echo "$PUBLIC_KEY" >> authorized_keys; \
chmod 600 authorized_keys; \
service ssh start; \
sleep infinity'
```

{% hint style="info" %}
**Org Pods only:** Runpod does not inject `$PUBLIC_KEY` and removes keys written directly to `authorized_keys`. Add your SSH key to <a href="https://console.runpod.io/user/credentials" target="_blank">account settings</a> instead. Keys sync to running Pods within a minute.
{% endhint %}

Once you’re sure that the SSH daemon is running, you can connect to your Pod by following these steps: 1

Generate an SSH key pair

Ensure you have an [SSH public key added to your account](https://docs.runpod.io/get-started/credentials#ssh-public-keys).2

Verify SSH daemon is running

An SSH daemon must be started in your Pod. Runpod official templates, such as “Runpod PyTorch”, often have this pre-configured. If you’re using a custom template, ensure TCP port 22 is exposed and the SSH daemon is started. Refer to the [Use SSH guide](connect-to-a-pod-with-ssh.md) for commands to include in your custom Docker template.3

Open your Pod's connect tab

Navigate to the <a href="https://console.runpod.io/pods" target="_blank">Pods page</a> in the Runpod console. Select the Pod you want to connect to from the list to open its connection options.4

Copy the SSH command

In the Pod’s **Connect** tab, copy the command listed under **SSH over exposed TCP**. It should look something like this:

```
ssh root@213.173.108.12 -p 17445 -i ~/.ssh/id_ed25519
```

{% hint style="warning" %}
If you saved your key to a custom location, use that specific path after the `-i` flag instead.
{% endhint %}

5

Run the SSH command

Run the copied command in your local terminal to connect to your Pod. The SSH command above has the following structure:

```
ssh root@[POD_IP_ADDRESS] -p [SSH_PORT] -i [PATH_TO_SSH_KEY]
```

Where:

* `root`: Your assigned username for the Pod (typically `root`).
* `[POD_IP_ADDRESS]`: The public IP address of your Pod.
* `[SSH_PORT]`: The designated public SSH port for your Pod.
* `[PATH_TO_SSH_KEY]`: The local file path to your private SSH key.

## Troubleshooting SSH key authentication <a href="#troubleshooting-ssh-key-authentication" id="troubleshooting-ssh-key-authentication"></a>

If you’re asked for a password when connecting to your Pod via SSH, this means something is not set up correctly. Runpod does not require a password for SSH connections, as authentication is handled entirely through your SSH key pair.

{% hint style="success" %}
If your Pod is unreachable or stuck, run `runpodctl ssh info <pod-id>` to see the specific reason. See [Get SSH connection info](https://docs.runpod.io/runpodctl/reference/runpodctl-ssh#get-ssh-connection-info).
{% endhint %}

Here are some common reasons why this might happen:

* If you copy and paste the key _fingerprint_ (which starts with `SHA256:`) into your Runpod user settings instead of the actual public key (the contents of your `id_ed25519.pub` file), authentication will fail.
* If you omit the encryption type at the beginning of your public key when pasting it into your Runpod user settings (for example, leaving out `ssh-ed25519`), the key will not be recognized.
* If you add multiple public keys to your Runpod user settings but do not separate them with a newline, only the first key will work. Each key must be on its own line.
* If you specify the wrong file path to your private key when connecting, SSH will not be able to find the correct key (`No such file or directory` error).
* If your private key file is accessible by other users on your machine, SSH may refuse to use it for security reasons (`bad permissions` error).
* If your SSH configuration file (`~/.ssh/config`) points to the wrong private key, you will also be prompted for a password. Make sure the `IdentityFile` entry in your config file matches the private key that corresponds to the public key you added to your Runpod account.

## Password-based SSH <a href="#password-based-ssh" id="password-based-ssh"></a>

To use this method, your Pod must have a public IP address and expose TCP port 22. SSH will be accessible through a mapped external port. To quickly set up password-based SSH, run this command to download and execute a <a href="https://github.com/runpod/pod-ssh-password/blob/main/passwordrunpod.sh" target="_blank">helper script</a> for password setup:

```
wget https://raw.githubusercontent.com/runpod/pod-ssh-password/main/passwordrunpod.sh && chmod +x passwordrunpod.sh && ./passwordrunpod.sh
```

{% hint style="warning" %}
While SSH operates on port 22 within your Pod, Runpod assigns a different external port for access. The setup script below automatically detects and uses the correct external port by referencing the `RUNPOD_TCP_PORT_22` environment variable.If you see the message `Environment variables RUNPOD_PUBLIC_IP or RUNPOD_TCP_PORT_22 are missing` when running the script, it means one or more of the required environment variables are not set. Please ensure you have met all the necessary requirements described above.
{% endhint %}

After running the script and entering a password, you’ll see example commands for SSH or SCP which you can use to connect to your Pod and transfer files from your local machine:

```
========================================
SSH CONNECTION
========================================
Connect using: ssh root@38.80.152.73 -p 32061
Password: helloworld

========================================
FILE TRANSFER EXAMPLES (SCP)
========================================
Copy file TO pod:
scp -P 32061 yourfile.txt root@38.80.152.73:/workspace/

Copy file FROM pod:
scp -P 32061 root@38.80.152.73:/workspace/yourfile.txt .

Copy entire folder TO pod:
scp -P 32061 -r yourfolder root@38.80.152.73:/workspace/
```

## Video tutorial (Windows) <a href="#video-tutorial-windows" id="video-tutorial-windows"></a>

Last modified on December 2, 2026<a href="https://github.com/runpod/docs/edit/main/pods/configuration/use-ssh.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/configuration/use-ssh" target="_blank">Raise issue</a>
