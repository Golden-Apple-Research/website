---
description: >-
  Let local models see your screen and use the mouse and keyboard in any app
  with Unsloth
---

# Computer Use with Local LLMs

Computer use lets a model see this computer's screen and control its mouse and keyboard in any app, the same way [Browser Use](browser-use-with-local-llms.md) drives the browser panel. It works in [Unsloth Desktop](https://unsloth.ai/docs/desktop) on macOS, Windows and Linux, with local vision models (GGUF, safetensors, MLX) and with connected API providers.

In the example to the right, a local Qwen3.8-27B reads six receipt photos, builds a spreadsheet with a total, turns a company template into a three-slide summary, and flags a receipt photographed twice and one with no date.

Unsloth asks before a chat's first action, before each new app, and before anything risky. You can stop the model at any time by pressing **Stop** or moving the pointer into a corner of the screen.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FDeBGLGVVRgw3Z3UDQazL%252Freplace-2.webp%3Falt%3Dmedia%26token%3D3d10e866-def5-4dbd-b22e-47485a6606bc&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=8c958b1af8b8003e4153c43ea6bbcfc7&#x26;sv=3" alt="Unsloth Computer Use turning receipt photos into an expense spreadsheet and presentation" height="540" width="960">

### Quickstart <a href="#quickstart" id="quickstart"></a>

1

#### Download Unsloth <a href="#download-unsloth" id="download-unsloth"></a>

Install the Unsloth Desktop app for macOS, Windows or Linux.

<a href="https://unsloth.ai/download" class="button primary">Download Unsloth</a>

Or install Unsloth natively:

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

Install it directly on the computer you want the model to use. The Docker image and Unsloth inside WSL cannot see or control your desktop: Docker has no access to it, and WSL only sees its own Linux windows, not Windows.

2

#### Turn on computer use <a href="#turn-on-computer-use" id="turn-on-computer-use"></a>

Open Settings and select **Computer use**. Switch on **Computer use** and confirm. On macOS, allow **Screen & System Audio Recording** and **Accessibility** with the buttons on the same page, then restart Unsloth.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FNcaSDMWLVQcvRfCXYuu3%252Fcomputer-use-settings-lossless.webp%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=16914a9def1009e510fb22127a8a0016&#x26;sv=3" alt="" height="956" width="1442">

Computer use is only offered when Unsloth serves the computer it runs on: a local launch, not a network bind, a Cloudflare link, Remote Access or a hosted notebook.

3

#### Choose a vision model <a href="#choose-a-vision-model" id="choose-a-vision-model"></a>

Computer use needs a model that can see images and call tools. These are the ones we ran on real desktop tasks:

ModelNotes

<a href="https://huggingface.co/unsloth/Qwen3.8-27B-GGUF" target="_blank">Qwen3.8-27B-GGUF</a> (UD-Q4\_K\_XL)

Best in our tests: finished the receipts and GIMP tasks on its own. About 19 GB with its vision file

<a href="https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF" target="_blank">gemma-4-26B-A4B-it-GGUF</a>

Fast, and clicked the right button in every pointing test, but in both receipts runs it kept reopening the photos and never reached the spreadsheet

<a href="https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF" target="_blank">Qwen3.6-35B-A3B-GGUF</a>

Fast mixture of experts; lost track of the receipts task in our tests

Small models such as gemma-4-E4B could not point at buttons at all.

Unsloth knows how each model points: Qwen3-VL, Qwen3.5 and later, Gemma 4, UI-TARS and Gemini answer on a 0 to 1000 grid, others in screenshot pixels. If clicks land in the wrong place with another model, change **How the model points** in Settings > Computer use.

4

#### Allow long tasks <a href="#allow-long-tasks" id="allow-long-tasks"></a>

A real task takes 100 to 200 actions, and a chat stops after 25 tool calls by default. In the chat settings panel, drag **Max Tool Calls Per Message** to **Max**.

5

#### Start a task <a href="#start-a-task" id="start-a-task"></a>

Open the **+** menu beside the chat input and enable **Computer use**. A **Computer** pill appears in the composer. Then describe the task, as in the example below.

### Approvals and safety <a href="#approvals-and-safety" id="approvals-and-safety"></a>

Controlling the desktop is outside every sandbox, so computer use asks first:

* **The first action in each chat** asks, in every permission mode except Full access. The go-ahead lapses after 30 idle minutes.
* **Each new app** asks the first time a chat clicks or types in it. **Allow** covers that app for the chat; **Always allow \<app>** adds it to the list in Settings.
* **Risky steps** always ask, even in Approve for me: terminals, password managers, system tools, opening one of them, and shortcuts that close or delete.
* **Blocked apps** (Settings > Computer use > Blocked apps) are never clicked, typed into or opened, in any chat or permission mode.
* **Never done:** keys that lock the screen or end the session, input into an operating system security prompt, and input into Unsloth's own window.

From the receipts run: the file manager had not been used in this chat yet, so Unsloth asked first

To take back control, press **Stop** in the chat, switch computer use off, or move the pointer into any corner of the screen. A corner stop holds until you answer the chat's next question or select **Allow again** in Settings.

Each tool card shows the steps the model asked for and the screenshot it got back, so you can see exactly what it saw.

### Example: an expense report from receipt photos <a href="#example-an-expense-report-from-receipt-photos" id="example-an-expense-report-from-receipt-photos"></a>

Six receipt photos are in `~/Documents/receipts`, and a company slide template is in `~/Documents`. One receipt was photographed twice and one has no date. No API reads a photo of a receipt, so this is work for computer use: the model looks at each picture, then fills in LibreOffice Calc and LibreOffice Impress.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FDeBGLGVVRgw3Z3UDQazL%252Freplace-2.webp%3Falt%3Dmedia%26token%3D3d10e866-def5-4dbd-b22e-47485a6606bc&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=8c958b1af8b8003e4153c43ea6bbcfc7&#x26;sv=3" alt="Unsloth Computer Use turning receipt photos into an expense spreadsheet and presentation" height="540" width="960">

Qwen3.8-27B read every receipt correctly, including the missing date, and flagged both problems on its own:

The model's answer at the end of the run

It built the spreadsheet with a SUM total and a chart of the totals:

The sheet and chart it made in LibreOffice Calc

and turned the company template into three slides, flagging the duplicate and the missing date:

The exported deck

We ran this task six times with Qwen3.8-27B on one A100, at about 130 tokens a second. Two runs got everything right, in 22 and 30 minutes; one of them even noted that the duplicate overstates the total by $585.08. Two misread one amount, one stopped before making the deck, and one charted the Date column. That last one used an earlier prompt: in the three runs with the prompt above, which names the columns, the chart was always right.

Check the result yourself, as you would a colleague's: a misread amount or text clipped at the edge of a slide is easy to miss.

### Example: a captioned image in GIMP <a href="#example-a-captioned-image-in-gimp" id="example-a-captioned-image-in-gimp"></a>

A shorter task in an app with its own menus, dialogs and tools. With GIMP already open, the model scales a photo, adds a caption and exports it:

Qwen3.8-27B (UD-Q4\_K\_XL) in GIMP: open, scale, set the text color, type the caption and export, 7 minutes shown 8x fasterThe finished image in GIMP, scaled to 1024 by 576 with the caption on its own text layer

Qwen3.8-27B did this right in both of our runs, in 7 and 11 minutes on one RTX PRO 6000: each exported a 1024 by 576 PNG with the white caption at the bottom left.

#### Tips for good results <a href="#tips-for-good-results" id="tips-for-good-results"></a>

* **Name the apps:** "open them in Image Viewer" is much more reliable than letting the model find an app.
* **Name exact columns, files and places:** "select the Merchant and Total columns", "save it as \~/Desktop/expenses.ods".
* **Say what done looks like:** the files to save, and what to tell you at the end.
* **Ask it to check:** "check each slide for text that overflows" or "take a screenshot at the end".
* **Give it room:** set **Max Tool Calls Per Message** to **Max**. A task like this takes 10 to 25 minutes on one GPU.
* **Prepare the screen:** open the files or folder yourself and close what the task does not need. Use a modest resolution on very large displays.
* **Watch the first minutes:** if the model heads for a terminal or the browser's developer tools to script its way around the screen, stop it and say "use only the app's own menus and buttons".

### Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

<details>

<summary>Computer use is unavailable</summary>

Check Settings > Computer use for the reason. It needs a vision model that can call tools, the regular chat view, and Unsloth serving the machine it runs on. Only the installation owner can use it, and not through an API key. On Linux it needs an X11 session; Wayland sessions are not supported yet.

</details>

<details>

<summary>Clicks land in the wrong place</summary>

Change **How the model points** in Settings > Computer use between **Screenshot pixels** and **0 to 1000 grid**. With several displays, the model works on the main one unless it asks for a screenshot of another display by number.

</details>

<details>

<summary>The model stops after 25 steps</summary>

That is the default tool call limit for one reply. Drag **Max Tool Calls Per Message** to **Max** in the chat settings panel, then say "continue".

</details>

<details>

<summary>The model cannot open an app</summary>

Ask for the app by the name the launcher shows, such as "Image Viewer" or "LibreOffice Calc". On Linux, program names such as `eog` work too.

</details>

<details>

<summary>macOS says Unsloth cannot see the screen or use the keyboard</summary>

Open System Settings > Privacy & Security and allow Unsloth under **Screen & System Audio Recording** and **Accessibility**, then restart Unsloth. The buttons in Settings > Computer use open the right pages.

</details>

<details>

<summary>The model stopped and will not continue</summary>

If you moved the pointer into a corner, computer use stays stopped for that chat. Answer the chat's next approval, or select **Allow again** in Settings > Computer use.

</details>

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Browser Use</td><td><a href="browser-use-with-local-llms.md">browser-use-with-local-llms.md</a></td></tr><tr><td><strong>Next</strong></td><td>Inference &#x26; Deployment</td><td><a href="inference-and-deployment/">inference-and-deployment</a></td></tr></tbody></table>

Last updated 1 month ago
