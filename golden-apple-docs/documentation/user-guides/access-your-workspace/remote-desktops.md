# Remote desktops

<details open>

<summary>On this page</summary>



</details>

## RDP <a href="#rdp" id="rdp"></a>

The most common way to get a graphical user interface (GUI)-based connection to a Windows workspace is by using Remote Desktop Protocol (RDP).

{% tabs %}
{% tab title="Desktop Client" %}
To use RDP with Coder, you'll need to install an <a href="https://docs.microsoft.com/en-us/windows-server/remote/remote-desktop-services/clients/remote-desktop-clients" target="_blank">RDP client</a> on your local machine, and enable RDP on your workspace.

{% tabs %}
{% tab title="Coder Desktop" %}
[Coder Desktop](../coder-desktop/)'s **Coder Connect** feature creates a connection to your workspaces in the background. Use your favorite RDP client to connect to `<workspace-name>.coder`.

You can use the <a href="https://registry.coder.com/modules/coder/local-windows-rdp" target="_blank">RDP Desktop</a> module to add a single-click button to open an RDP session in the browser.

<img src="https://coder.com/docs/images/user-guides/remote-desktops/rdp-button.gif" alt="RDP Desktop Button" height="1080" width="1920">

You can also use a Uniform Resource Identifier (URI) handler to launch an RDP session directly.

The URI format is:

```
coder://<your Coder server name>/v0/open/ws/<workspace name>/agent/<agent name>/rdp?username=<username>&password=<password>
```

For example:

```
coder://coder.example.com/v0/open/ws/myworkspace/agent/main/rdp?username=Administrator&password=coderRDP!
```

To include a Coder Desktop button on the workspace dashboard page, add a `coder_app` resource to the template:

```
locals {
  server_name = regex("https?:\\/\\/([^\\/]+)", data.coder_workspace.me.access_url)[0]
}

resource "coder_app" "rdp-coder-desktop" {
  agent_id     = resource.coder_agent.main.id
  slug         = "rdp-desktop"
  display_name = "RDP Desktop"
  url          = "coder://${local.server_name}/v0/open/ws/${data.coder_workspace.me.name}/agent/main/rdp?username=Administrator&password=coderRDP!"
  icon         = "/icon/desktop.svg"
  external     = true
}
```
{% endtab %}

{% tab title="CLI" %}
Use the following command to forward the RDP port to your local machine:

```
coder port-forward <workspace-name> --tcp 3399:3389
```

Then, connect to your workspace via RDP at `localhost:3399`.&#x20;
{% endtab %}
{% endtabs %}

{% hint style="info" %}
Some versions of Windows, including Windows Server 2022, do not communicate correctly over User Datagram Protocol (UDP) when using Coder Connect because they do not respect the maximum transmission unit (MTU) of the link. When this happens, the RDP client will appear to connect, but displays a blank screen.

To avoid this error, Coder's <a href="https://registry.coder.com/modules/windows-rdp" target="_blank">Windows RDP</a> module <a href="https://github.com/coder/registry/blob/b58bfebcf3bcdcde4f06a183f92eb3e01842d270/registry/coder/modules/windows-rdp/powershell-installation-script.tftpl#L22" target="_blank">disables RDP over UDP automatically</a>.

To disable RDP over UDP manually, run the following in PowerShell:

```
New-ItemProperty -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services' -Name "SelectTransport" -Value 1 -PropertyType DWORD -Force
Restart-Service -Name "TermService" -Force
```
{% endhint %}
{% endtab %}

{% tab title="Browser" %}
Our <a href="https://registry.coder.com/modules/windows-rdp" target="_blank">RDP Web</a> module in the Coder Registry adds a one-click button to open an RDP session in the browser. This requires just a few lines of Terraform in your template, see the documentation on our registry for setup.

<img src="../../.gitbook/assets/web rdp demo.png" alt="Windows RDP Web" height="1598" width="3818">
{% endtab %}
{% endtabs %}

{% hint style="info" %}
The default username is `Administrator` and the password is `coderRDP!`.
{% endhint %}

## Amazon DCV <a href="#amazon-dcv" id="amazon-dcv"></a>

Our <a href="https://registry.coder.com/modules/amazon-dcv-windows" target="_blank">Amazon DCV Windows</a> installs and configures the Amazon DCV server for seamless remote desktop access. It allows connecting through the both the <a href="https://docs.aws.amazon.com/dcv/latest/userguide/using-connecting.html" target="_blank">Amazon DCV desktop clients</a> and a <a href="https://docs.aws.amazon.com/dcv/latest/userguide/using-connecting-browser-connect.html" target="_blank">web browser</a>.

{% tabs %}
{% tab title="Desktop Client" %}
Connect using the <a href="https://docs.aws.amazon.com/dcv/latest/userguide/using-connecting.html" target="_blank">Amazon DCV Desktop client</a> by forwarding the DCV port to your local machine:

{% tabs %}
{% tab title="Coder Desktop" %}
[Coder Desktop](../coder-desktop/)'s **Coder Connect** feature creates a connection to your workspaces in the background. Use DCV client to connect to `<workspace-name>.coder:8443`.
{% endtab %}

{% tab title="CLI" %}
Use the following command to forward the DCV port to your local machine:

```
coder port-forward <workspace-name> --tcp 8443:8443
```
{% endtab %}
{% endtabs %}
{% endtab %}

{% tab title="Browser" %}
Our <a href="https://registry.coder.com/modules/amazon-dcv-windows" target="_blank">Amazon DCV Windows</a> module adds a one-click button to open an Amazon DCV session in the browser. This requires just a few lines of Terraform in your template, see the documentation on our registry for setup.
{% endtab %}
{% endtabs %}

<img src="../../.gitbook/assets/amazon dcv windows demo.png" alt="Amazon DCV" height="2648" width="5114">

## VNC <a href="#vnc" id="vnc"></a>

The common way to connect to a desktop session of a Linux workspace is to use a Virtual Network Computing (VNC) client. The VNC client can be installed on your local machine or accessed through a web browser. There is an additional requirement to install the VNC server on the workspace.

Installation instructions vary depending on your workspace's operating system, platform, and build system. Refer to the <a href="https://github.com/coder/images/tree/main/images/desktop" target="_blank">enterprise-desktop</a> image for a starting point which can be used to provision a Dockerized workspace with the following software:

* Ubuntu 24.04
* XFCE Desktop
* KasmVNC Server and Web Client

{% tabs %}
{% tab title="Desktop Client" %}
Use a VNC client (for example, <a href="https://tigervnc.org/" target="_blank">TigerVNC</a>) by forwarding the VNC port to your local machine.

{% tabs %}
{% tab title="Coder Desktop" %}
[Coder Desktop](../coder-desktop/)'s **Coder Connect** feature allows you to connect to your workspace's VNC server at `<workspace-name>.coder:5900`.
{% endtab %}

{% tab title="CLI" %}
Use the following command to forward the VNC port to your local machine:

```
coder port-forward <workspace-name> --tcp 5900:5900
```

Now you can connect to your workspace's VNC server using a VNC client at `localhost:5900`.
{% endtab %}
{% endtabs %}
{% endtab %}

{% tab title="Browser" %}
The <a href="https://registry.coder.com/modules/coder/kasmvnc" target="_blank">KasmVNC module</a> allows browser-based access to your workspace by installing and configuring the <a href="https://github.com/kasmtech/KasmVNC" target="_blank">KasmVNC</a> server and web client.
{% endtab %}
{% endtabs %}

<img src="../../.gitbook/assets/vnc desktop.png" alt="VNC Desktop in Coder" height="2024" width="3056">

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-access/remote-desktops.md" target="_blank">Edit on GitHub</a>
