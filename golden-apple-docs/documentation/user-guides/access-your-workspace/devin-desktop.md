# Devin Desktop

Access your Coder workspace with Devin Desktop (formerly Windsurf), the AI-powered code editor, over SSH.

<details open>

<summary>On this page</summary>



</details>

<a href="https://devin.ai/desktop" target="_blank">Devin Desktop</a> is Cognition's AI-powered code editor designed for AI-assisted development. Cognition, the maker of the Devin autonomous coding agent, rebranded the Windsurf Editor (formerly Codeium) as Devin Desktop on June 2, 2026. If you installed Windsurf before that date, it updated to Devin Desktop automatically, and your plan, extensions, and settings were carried over.

Follow this guide to use Devin Desktop to access your Coder workspaces.

If your team uses Devin Desktop regularly, ask your Coder administrator to add Devin Desktop as a workspace application in your template. You can also use the <a href="https://registry.coder.com/modules/coder/devin-desktop" target="_blank">devin-desktop module</a> to easily add Devin Desktop to your Coder templates.

## Install Devin Desktop <a href="#install-devin-desktop" id="install-devin-desktop"></a>

Devin Desktop can connect to your Coder workspaces via SSH:

1. <a href="https://docs.devin.ai/desktop/install" target="_blank">Install Devin Desktop</a> on your local machine.
2.  Open Devin Desktop and select **Get started**.

    Import your settings from another IDE, or select **Start fresh**.
3. Complete the setup flow and <a href="https://app.devin.ai/auth/login" target="_blank">log in to Devin</a> or <a href="https://app.devin.ai/auth/signup" target="_blank">create a Devin account</a> if you don't have one already.

## Install the Coder extension <a href="#install-the-coder-extension" id="install-the-coder-extension"></a>

<img src="../../.gitbook/assets/windsurf coder extension.png" alt="Coder extension in Devin Desktop" height="321" width="613">

1. You can install the Coder extension through the Marketplace built in to Devin Desktop or manually.

## Open a workspace in Devin Desktop <a href="#open-a-workspace-in-devin-desktop" id="open-a-workspace-in-devin-desktop"></a>

1. From the Devin Desktop Command Palette (<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> or <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>), enter `coder` and select **Coder: Login**.
2.  Follow the prompts to login and copy your session token.

    Paste the session token in the **Coder API Key** dialogue in Devin Desktop.
3. Devin Desktop prompts you to open a workspace, or you can use the Command Palette to run **Coder: Open Workspace**.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-access/devin-desktop.md" target="_blank">Edit on GitHub</a>
