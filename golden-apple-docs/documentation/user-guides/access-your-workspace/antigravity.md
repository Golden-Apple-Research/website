# Antigravity

<details open>

<summary>On this page</summary>



</details>

<a href="https://antigravity.google/" target="_blank">Antigravity</a> is Google's desktop IDE.

Follow this guide to use Antigravity to access your Coder workspaces.

If your team uses Antigravity regularly, ask your Coder administrator to add Antigravity as a workspace application in your template. You can also use the <a href="https://registry.coder.com/modules/coder/antigravity" target="_blank">Antigravity module</a> to easily add Antigravity to your Coder templates.

## Install Antigravity <a href="#install-antigravity" id="install-antigravity"></a>

Antigravity connects to your Coder workspaces using the Coder extension:

1. <a href="https://antigravity.google/" target="_blank">Install Antigravity</a> on your local machine.
2. Open Antigravity and sign in with your Google account.

## Install the Coder extension <a href="#install-the-coder-extension" id="install-the-coder-extension"></a>

1. You can install the Coder extension through the Marketplace built in to Antigravity or manually.

## Open a workspace in Antigravity <a href="#open-a-workspace-in-antigravity" id="open-a-workspace-in-antigravity"></a>

1. From the Antigravity Command Palette (<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> or <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>), enter `coder` and select **Coder: Login**.
2.  Follow the prompts to login and copy your session token.

    Paste the session token in the **Coder API Key** dialogue in Antigravity.
3. Antigravity prompts you to open a workspace, or you can use the Command Palette to run **Coder: Open Workspace**.

## Template configuration <a href="#template-configuration" id="template-configuration"></a>

Your Coder administrator can add Antigravity as a one-click workspace app using the <a href="https://registry.coder.com/modules/coder/antigravity" target="_blank">Antigravity module</a> from the Coder registry:

```
module "antigravity" {
  count    = data.coder_workspace.me.start_count
  source   = "registry.coder.com/coder/antigravity/coder"
  version  = "1.0.0"
  agent_id = coder_agent.example.id
  folder   = "/home/coder/project"
}
```

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-access/antigravity.md" target="_blank">Edit on GitHub</a>
