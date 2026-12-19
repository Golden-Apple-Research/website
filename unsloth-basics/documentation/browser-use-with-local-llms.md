---
description: >-
  Use local models to navigate websites and complete tasks in the built-in
  browser.
---

# Browser Use with Local LLMs

Browser use lets local LLMs navigate websites and complete tasks for you, in a browser you can watch beside your chat. In the open-source [Unsloth Desktop](https://unsloth.ai/docs/desktop) app for macOS, Windows and Linux, any tool-calling model can open pages, click buttons, fill out forms and read documents like PDFs, while vision models can also inspect screenshots.

This guide shows how to set up browser use with local models and give them web tasks.

Unsloth asks for your approval before sign-ins, form submissions, purchases or downloads, and you can set permissions for each website. You can also connect it to any cloud or API model.

Qwen3.8-27B completing 4 different browser tasks

### ⚡ Quickstart <a href="#quickstart" id="quickstart"></a>

Install Unsloth Desktop to run a local model and let it browse websites beside your chat.

1

#### Download Unsloth <a href="#download-unsloth" id="download-unsloth"></a>

The easiest way to get started is by installing the Unsloth Desktop app. It supports [MacOS](https://unsloth.ai/docs/get-started/install/mac), Linux, [Windows](https://unsloth.ai/docs/get-started/install/windows-installation), [NVIDIA](https://unsloth.ai/docs/get-started/install/pip-install), [AMD](https://unsloth.ai/docs/get-started/install/amd), Intel and CPU setups.

<a href="https://unsloth.ai/download" class="button primary">Download Unsloth</a>

* <a href="https://unsloth.ai/download/mac" target="_blank">Download for macOS</a>
* <a href="https://unsloth.ai/download/windows" target="_blank">Download for Windows</a>
* <a href="https://unsloth.ai/download/linux" target="_blank">Download for Linux</a>

Or, if you prefer manual installation:

{% tabs %}
{% tab title="Native install" %}
**MacOS, Linux, WSL:**

```
curl -fsSL https://unsloth.ai/install.sh | sh
```

**Windows:**

```
irm https://unsloth.ai/install.ps1 | iex
```
{% endtab %}

{% tab title="Docker" %}
The <a href="https://hub.docker.com/r/unsloth/unsloth" target="_blank">Unsloth Docker image</a> `unsloth/unsloth` is available on Docker. [Read guide.](https://unsloth.ai/docs/get-started/install/docker)
{% endtab %}

{% tab title="Homebrew" %}
Install Unsloth Desktop:

```
brew install --cask unsloth
```

Update Unsloth Desktop:

```
brew upgrade --cask unsloth
```
{% endtab %}

{% tab title="WinGet" %}
Install Unsloth Desktop:

```
winget install --id UnslothAI.Unsloth -e
```

Update Unsloth Desktop:

```
winget upgrade --id UnslothAI.Unsloth -e
```
{% endtab %}
{% endtabs %}

2

#### Install <a href="#install" id="install"></a>

1. Open the Unsloth installer (`.dmg`, `.exe` files)
2. Drag Unsloth to Applications for Mac or complete setup for Windows.
3. Launch the app and wait for installation to complete

3

#### Choose a model <a href="#choose-a-model" id="choose-a-model"></a>

Open Model Hub or the Select model dropdown. Choose a model that supports tool calling and a quantization that fits your device, then download and load it.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FNCEVgKLJI0goPqjgcg9B%252Fmodel%2520hub%2520models.png%3Falt%3Dmedia%26token%3D533b5e3c-a901-4b33-963e-4a703cc9d5a6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=566b6b8f42c0fe1e356e98495f9c1991&#x26;sv=3" alt="" height="1080" width="1920">

4

#### Start browsing <a href="#start-browsing" id="start-browsing"></a>

Open the **+** menu beside the chat input and enable **Browser use**. Try this prompt:

```
Open https://kenney.nl/assets and find three asset packs
for a small pirate-island game: environments, characters
and UI.

Open each pack’s page. Share its name, link and a short
explanation of how we could use it. Check the listed
license. Don’t download anything.
```

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FQXmNUrzvl9pRbNBbbEWI%252FUI%2520pack%2520adventure.gif%3Falt%3Dmedia%26token%3D76426c04-5aeb-4c4b-a158-bdccc26fc5b3&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=fb4d1c4c54581ac7d5ac477cc420310f&#x26;sv=3" alt="" height="720" width="1280">

### Browse with your model <a href="#browse-with-your-model" id="browse-with-your-model"></a>

Give your model a website and a task. It can read pages, follow links and interact with buttons, forms and other controls. For clearer navigation, refer to visible labels: “Open Pricing, then select Annual billing.”

**Annotations** allow you to ask about specific parts of a page. Select **Request edits**, highlight the content and add a question or instruction. The selection is sent to the model in chat.

#### Continue your task <a href="#continue-your-task" id="continue-your-task"></a>

You can ask follow-up questions in the same chat. After finding the asset packs, try:

```
Which of these packs would work best for a top-down game?
Compare their styles and suggest what else we might need.
```

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fj0521NE4P44p74DzHTGJ%252Fimage.png%3Falt%3Dmedia%26token%3D2f58f4e8-5e9b-4f11-a988-01f6ad913470&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4e6ed1e354b0e56ebab53b698c56c53e&#x26;sv=3" alt="" height="994" width="1622">

It helps to be specific about what you’d like checked. You can ask the model to compare options, check details on another page or explain how it reached its answer.

#### Work with visual content <a href="#work-with-visual-content" id="work-with-visual-content"></a>

Models with vision support can inspect screenshots of images, charts and other content that page text doesn’t capture. Models without vision can still use page text, links and controls, but cannot inspect the images themselves.

Ask the model to open or enlarge the content you want it to inspect. For example:

The model can navigate to the pack’s page, open its preview and take a screenshot. Expand the `browser_screenshot` tool call to see the exact image it captured.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FA2D4w7KXmfWBzHzqCneJ%252Fimage.png%3Falt%3Dmedia%26token%3Dc3e9f395-7d9b-41f6-ab8a-e0b6fd868ea9&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=53c406f6dcc71c5459f5d9f0ffc6b778&#x26;sv=3" alt="" height="1220" width="1404">

You can then ask follow-up questions about the image or request a closer look at a specific area.

### Control the browser <a href="#control-the-browser" id="control-the-browser"></a>

Watch the model work beside your chat. If you need to handle a step yourself, select **Stop**, complete it in the browser and ask the model to continue.

To disable browser use, click the **Browser** indicator beside the chat input.

#### Approve actions <a href="#approve-actions" id="approve-actions"></a>

When approval is needed, the browser shows a request with **Allow** and **Deny** buttons.

By default, Unsloth asks before submitting forms, signing in or taking actions such as sending, buying or deleting. It may also ask before opening a new website.

Enter passwords and payment details yourself. The standard browser tools cannot fill these fields or upload files.

#### Set website permissions <a href="#set-website-permissions" id="set-website-permissions"></a>

Open Settings and select **Browser**. Under **Agent permissions**, choose defaults or add exceptions for individual websites.

SettingWhat it controls

Browsing

Which websites the model can visit.

Actions

Approval for sign-ins, form submissions and actions such as sending or buying.

Downloads

Whether downloads are allowed, need approval or are blocked.

Unlabelled clicks

Clicks and drags on areas without a named control, such as a canvas.

#### History and Select a passagescripts <a href="#history-and-select-a-passagescripts" id="history-and-select-a-passagescripts"></a>

You can choose whether the model can read your Unsloth browsing history. Set it to ask first, always allow or never allow.

Scripts need approval each time. You’ll see the script before it runs. To disable them, set **Run scripts** to **Never**.

Full access skips several approval prompts, including history requests unless history access is set to **Never**. Blocked sites and downloads remain blocked, and scripts still need approval.

### Work with files beside your chat <a href="#work-with-files-beside-your-chat" id="work-with-files-beside-your-chat"></a>

You can also use the browser panel to edit and browse PDFs, Office documents, HTML and text files.

Open Settings, select **Browser** and enable **Open files in the browser**. Click a supported attachment to open it beside your conversation.

To ask about a specific passage or suggest a change, select **Request edits**, highlight the passage and tell your model what you’d like it to do. Your request goes to the model in chat.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FkjknhKM8DGLjafiEwfHS%252Fimage.png%3Falt%3Dmedia%26token%3Df6fd67d0-490e-46e8-b52a-3503b395c90a&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=a0f06051ada2916889ac2b8287917233&#x26;sv=3" alt="" height="584" width="1626">

As you read, ask your model to summarize the file, explain a section or find a detail. To ask about a specific passage or suggest an edit, select **Request edits** and highlight the text you mean.

The compatible file types are as follows:

File typeExtension

PDF

`.pdf`

Word documents

`.docx`

Spreadsheets

`.xlsx`

Presentations

`.pptx`

Markdown

`.md`

HTML

`.html`

Plain text

`.txt`

**Troubleshooting**

<details>

<summary>Browser use is unavailable</summary>

Choose a model that supports tool calling and open the regular chat view. Browser use isn’t available in mobile or comparison layouts. Enable **Browser use** from the **+** menu beside the chat input.

</details>

<details>

<summary>The model describes actions without taking them</summary>

Check that **Browser use** is enabled. Try asking for one concrete action, such as “Open this URL and read the page title.” Tool-calling reliability can vary between models.

</details>

<details>

<summary>A website or part of a page doesn’t work</summary>

Some websites and embedded content may not work with the browser tools. If the model cannot find a control, describe its visible label or location. For visual content, try a vision-capable model.

You can also select **Stop**, complete the step manually if possible, then ask the model to continue.

</details>

<details>

<summary>An action is waiting for approval</summary>

Check the browser panel for an approval request and select **Allow** or **Deny**. If the request has timed out, ask the model to try again when you’re ready to review it.

</details>

<details>

<summary>A local page won’t open</summary>

Browser use supports public HTTP and HTTPS websites. Localhost, private-network addresses and `file://` URLs aren’t supported as navigation targets. To view a supported attachment, enable **Open files in the browser** under **Settings → Browser**, then click the attachment.

</details>

<details>

<summary>The model cannot access another browser tab</summary>

The model works in its own Unsloth browser tab. It cannot control tabs in Chrome, Firefox or other browsers. Copy the page’s URL into the chat and ask the model to open it in Unsloth.

</details>

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Serve Models over LAN</td><td><a href="how-to-serve-local-ai-models-from-any-device-on-your-network-with-unsloth-lan-access.md">how-to-serve-local-ai-models-from-any-device-on-your-network-with-unsloth-lan-access.md</a></td></tr><tr><td><strong>Next</strong></td><td>Computer Use</td><td><a href="computer-use-with-local-llms.md">computer-use-with-local-llms.md</a></td></tr></tbody></table>

Last updated 1 month ago
