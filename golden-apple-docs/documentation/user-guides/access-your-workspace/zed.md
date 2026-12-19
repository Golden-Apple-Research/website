# Zed

<details open>

<summary>On this page</summary>



</details>

<a href="https://zed.dev/" target="_blank">Zed</a> is an <a href="https://github.com/zed-industries/zed" target="_blank">open-source</a> multiplayer code editor from the creators of Atom and Tree-sitter.

## Use Zed to connect to Coder via SSH <a href="#use-zed-to-connect-to-coder-via-ssh" id="use-zed-to-connect-to-coder-via-ssh"></a>

Use the Coder CLI to log in and configure SSH, then connect to your workspace with Zed:

1. <a href="https://zed.dev/docs/" target="_blank">Install Zed</a>
2.  Install Coder CLI:

    For more ways to install the CLI, refer to [Install the CLI](./#install-the-cli).
3.  Log in to your Coder deployment and authenticate when prompted:

    ```
    coder login coder.example.com
    ```
4.  Configure Coder SSH:

    ```
    coder config-ssh
    ```
5.  Connect to the workspace via SSH:

    ```
    zed ssh://coder.workspace-name
    ```

    Or use Zed's <a href="https://zed.dev/docs/remote-development#setup" target="_blank">Remote Development</a> to connect to the workspace:

    <img src="https://coder.com/docs/images/zed/zed-ssh-open-remote.png" alt="Zed open remote project" height="672" width="976">

{% hint style="info" %}
If you have any suggestions or experience any issues, <a href="https://github.com/coder/coder/issues" target="_blank">create a GitHub issue</a> or share in <a href="https://discord.gg/coder" target="_blank">our Discord channel</a>.
{% endhint %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-access/zed.md" target="_blank">Edit on GitHub</a>
