---
description: >-
  Drive Blender, Unity, Unreal Engine, Godot, Figma and more from Unsloth with
  local models
---

# Blender, Unreal Engine, Unity, Godot, Roblox with Local Models

You can now drive **Blender**, **Unity**, **Unreal Engine**, **Godot**, **Figma** and **Roblox Studio** from Unsloth with local models. In this guide, Unreal Engine, Godot and Blender are all driven by [Qwen3.8-27B](https://unsloth.ai/docs/models/qwen3.8), [Inkling 2 Mini](https://unsloth.ai/docs/models/inkling-2-mini), or [Qwen3.8-Flash-Next](https://unsloth.ai/docs/models/qwen3.8-next) Unsloth quants:

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FwV4LtawnaQShpaBeZdhw%252Freplace-3.webp%3Falt%3Dmedia%26token%3Dde69617d-668a-47fe-9f95-d0f8224a0258&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=39b1368ccb366404731e366338f52ecc&#x26;sv=3" alt="A turntable render of the low-poly island created in Blender" height="405" width="720">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F5zX7CyoLMVp3Cl811T5u%252Freplace-0.webp%3Falt%3Dmedia%26token%3De0026647-232b-4ebb-b0fd-6f0c0422e96d&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=5bdaf03bf8bb27d835629f93d36fde88&#x26;sv=3" alt="The village appearing in Unreal Engine, then a camera orbit" height="326" width="600">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FGQ5cDj5EWbHFyRfsPX1O%252Fmcp-godot-result-lossless.webp%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=5a008427e8132c1e41cdee5fa957c707&#x26;sv=3" alt="" height="405" width="720">

AppWhat you installPort

[Blender 5.1+](blender-unreal-engine-unity-godot-roblox-with-local-models.md#blender)

Official <a href="https://www.blender.org/lab/mcp-server/" target="_blank">Blender MCP add-on</a>

9876

[Unity 2021.3+](blender-unreal-engine-unity-godot-roblox-with-local-models.md#unity)

<a href="https://github.com/CoplayDev/unity-mcp" target="_blank">MCP for Unity</a> package

8080

[Unreal Engine 5.8+](blender-unreal-engine-unity-godot-roblox-with-local-models.md#unreal-engine)

Epic's built-in <a href="https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor" target="_blank">Unreal MCP</a> plugin

8000

[Godot 4](blender-unreal-engine-unity-godot-roblox-with-local-models.md#godot)

<a href="https://github.com/yurineko73/Godot-MCP-Native" target="_blank">Godot MCP Native</a> plugin

9080

[Figma (Windows, macOS)](blender-unreal-engine-unity-godot-roblox-with-local-models.md#figma)

Nothing: the desktop app has an MCP server

3845

[Roblox Studio (Windows, macOS)](blender-unreal-engine-unity-godot-roblox-with-local-models.md#roblox-studio)

Nothing: Studio has an MCP server

none

Keep the app open on the same computer as Unsloth. In the chat's **MCP** menu pick it, tick the permission box, then **Test connection** and **Enable**.

Godot, Figma and Roblox Studio are under **More**. **Not installed** means Unsloth did not find the app: see its install step below.

{% hint style="success" %}
Use a model that is good at tool calling, such as <a href="https://huggingface.co/unsloth/Qwen3.8-27B-GGUF" target="_blank">Qwen3.8-27B</a> (`UD-Q4_K_XL`).
{% endhint %}

{% hint style="info" %}
These tools run code in your app, so only the owner account can use them, and they turn off while [**Remote access** or **LAN access**](./#local-mcp-servers-with-remote-access-or-lan-access) is on. Other port? Change it under **Advanced settings**. Other apps: use [**Add custom MCP** or **Import config**](./#adding-custom-mcp-servers).
{% endhint %}

## Blender <a href="#blender" id="blender"></a>

1

#### Install Blender 5.1+ <a href="#install-blender-5.1" id="install-blender-5.1"></a>

Get it from <a href="https://www.blender.org/download/" target="_blank">blender.org</a>. On Linux, extract the `.tar.xz` with `tar` and run `./blender`. If `blender` is not on your PATH, Unsloth may say **Blender was not found** until **Test connection** reaches the running Blender, which then fills in its path. You can also set **Blender executable** under **Advanced settings**.

2

#### Install the add-on <a href="#install-the-add-on" id="install-the-add-on"></a>

Turn on **Online Access** in **Edit → Preferences → System**. Drag the install button from the <a href="https://www.blender.org/lab/mcp-server/" target="_blank">Blender MCP add-on</a> page into Blender twice: once for the **Blender Lab** repository, once for the add-on.

3

#### Start its bridge <a href="#start-its-bridge" id="start-its-bridge"></a>

The bridge starts with Blender on port 9876 (**Auto Start**). If it is off, open **Edit → Preferences → Add-ons → MCP** and click **Start MCP Bridge Server**.

Look for **Server is running**.4

#### Connect Unsloth <a href="#connect-unsloth" id="connect-unsloth"></a>

Pick **Blender** in the **MCP** menu, tick the permission box, then **Test connection** and **Enable**. The first time, Unsloth downloads Blender's MCP server. **Connected** and **Blender ready** mean Unsloth reached the add-on.

**Enable** also turns MCP on in the chat you are in. Every chat keeps its own MCP setting, so in another chat turn MCP on from the **+** menu first.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FdrB3KURKggcvFz4vgkHx%252Fmcp-blender-setup.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=f67ffc9dbf346628a2e0135511bc87d3&#x26;sv=3" alt="Blender MCP connected in Unsloth" height="371" width="448">

No display? Run `xvfb-run -a ./blender`. The bridge does not start with `blender -b`.

{% hint style="info" %}
If the model looks for Blender or runs `pip install bpy` in its Python sandbox, that chat has no Blender tools. Check that **MCP** is on in the composer (or start a **New chat**), and if the chat is in a project, that Blender is allowed under the project's **MCP servers**. Naming Blender in the prompt also helps, for example _"Use the Blender tools to ..."_.
{% endhint %}

#### Live preview in chat (optional) <a href="#live-preview-in-chat-optional" id="live-preview-in-chat-optional"></a>

The chat's **Editor preview** panel shows the Blender viewport live. It uses a small separate add-on, not the MCP add-on: open **Editor preview**, pick **Blender**, download the add-on and install it in Blender with **Preferences → Add-ons → Install from Disk**. Start the preview in Unsloth, then in Blender press **N** in the 3D view, open **Unsloth**, paste the pairing code and click **Connect preview**. **Waiting for editor** means it is not paired yet. Scene edits from chat work without it.

### Blender example <a href="#blender-example" id="blender-example"></a>

Try: _"Use the Blender tools to build a small low-poly island with a sea, a grassy hill, a few trees, a wooden cabin and a warm sun."_

7 tool calls, then a render of the result.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FXCamb2pYkBUCE7e5AGFr%252Freplace-3.webp%3Falt%3Dmedia%26token%3D98ae92a8-680f-4b31-b03d-d110ba78e75c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4685afbc25280efbc2dfbc25ddd51285&#x26;sv=3" alt="A turntable render of the low-poly island created in Blender" height="405" width="720">

## Unity <a href="#unity" id="unity"></a>

1

#### Install Unity 2021.3+ <a href="#install-unity-2021.3" id="install-unity-2021.3"></a>

Install <a href="https://unity.com/download" target="_blank">Unity Hub</a> (<a href="https://docs.unity.com/en-us/hub/install-hub-linux" target="_blank">Linux steps</a>), then add an editor under **Installs → Install Editor**. Also <a href="https://docs.astral.sh/uv/getting-started/installation/" target="_blank">install uv</a>: MCP for Unity runs its server with it.

2

#### Install MCP for Unity <a href="#install-mcp-for-unity" id="install-mcp-for-unity"></a>

In **Window → Package Manager**, click **+ → Add package from git URL** and paste `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main`.

3

#### Start its server <a href="#start-its-server" id="start-its-server"></a>

Open **Window → MCP for Unity**, keep the transport on **HTTP** (port 8080) and start the server.

4

#### Connect Unsloth <a href="#connect-unsloth-1" id="connect-unsloth-1"></a>

Pick **Unity** in the **MCP** menu, tick the permission box, then **Test connection** and **Enable**.

Amber **MCP only**: the server is up but no Unity Editor has joined yet. Green **Connected**: ready.

### Unity example <a href="#unity-example" id="unity-example"></a>

Try: _"_&#x55;se Unity MCP to create a professional-quality low-poly palm prefab with a slender curved trunk and an uneven crown of arching fronds, lime above deep green. Frame the whole tree on warm sand against blue sky with soft side lighting. Check its silhouette at thumbnail size, refine if needed, save the prefab, and show the Game view in chat._"_

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZZs1IDBIV7uhhrZsLWeQ%252Fimage.png%3Falt%3Dmedia%26token%3Ddbaa7139-df52-44f2-ac08-61b3e754551a&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6439767b4742ee064549395771e8acf8&#x26;sv=3" alt="" height="2066" width="3840">

Now that we have our asset, we can also ask Qwen3.8-27B to add it to an existing scene.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FGDKfCdFiyiEE3edplE8d%252FPalmGrove-Matched-Article.gif%3Falt%3Dmedia%26token%3De4e91ab1-4d05-4f23-85ca-4ad71a39c2f0&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4db14e9e208554c9e317f31d3a707d6a&#x26;sv=3" alt="" height="244" width="432">

#### Keep building in the same chat <a href="#keep-building-in-the-same-chat" id="keep-building-in-the-same-chat"></a>

Once you have a first version, ask for one visible change at a time. For example: “Group the palms toward one side of the island and leave an open stretch of beach. Show me the Game view.” Then use the screenshot to decide what to change next.

For longer builds, open **Run settings → Tools → Max Tool Calls Per Message** and raise the limit, or drag it to **Max**. If a response stops partway through, try: “Check what’s already in the scene and continue from there.”

#### Edit an existing scene <a href="#edit-an-existing-scene" id="edit-an-existing-scene"></a>

Open a scene you already have and describe what you want to change.

Prompt: “Turn this dinosaur beach into a hazy sunset and add three pale turquoise eggs on the sand between the dinosaurs. Keep the camera in place so I can compare the two shots.”

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FsqEIPA5MpUSw8gUi4Uss%252Fimage.png%3Falt%3Dmedia%26token%3Da0dfaaa5-c339-483b-bc35-69ca0e58e753&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d3f37629a6dc136d5ab59930e515f8d6&#x26;sv=3" alt="" height="2276" width="2202">

## Unreal Engine <a href="#unreal-engine" id="unreal-engine"></a>

1

#### Get Unreal Engine 5.8+ <a href="#get-unreal-engine-5.8" id="get-unreal-engine-5.8"></a>

Windows and macOS: the Epic Games Launcher. Linux: the <a href="https://www.unrealengine.com/en-US/linux" target="_blank">Installed Build</a>, or build from source after linking GitHub in your Epic account (**Connections → Accounts**) and accepting the **@EpicGames** invite:

2

#### Turn on the plugin <a href="#turn-on-the-plugin" id="turn-on-the-plugin"></a>

In **Edit → Plugins**, turn on **Unreal MCP** and **All Toolsets** (both off by default), then restart the editor.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Ff1SIbQD1nP775MytDpAc%252Fmcp-unreal-plugins.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4f3f66186c9aed2c886d071b27983b0c&#x26;sv=3" alt="Unreal Editor Plugins window: Unreal MCP and All Toolsets ticked" height="383" width="1042">

3

#### Start Unreal MCP server <a href="#start-unreal-mcp-server" id="start-unreal-mcp-server"></a>

The server is off by default. In **Edit → Editor Preferences → General → Model Context Protocol**, turn on **Auto Start Server** and restart the editor. It listens on port 8000.

4

#### Connect Unsloth <a href="#connect-unsloth-2" id="connect-unsloth-2"></a>

Pick **Unreal Engine** in the **MCP** menu, tick the permission box, then **Test connection** and **Enable**.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Feyc5T1P5bsswVb2o8aXS%252Fmcp-unreal-setup.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6468fe9f6c5d825e7391229828af2c77&#x26;sv=3" alt="Unsloth connected to Unreal Engine 5.8 through Epic&#x27;s Unreal MCP plugin" height="1044" width="896">

Using the community <a href="https://github.com/ChiR24/Unreal_mcp" target="_blank">EngineWire</a> plugin? Set port 3000 and your project folder under **Advanced settings**.

No display? Run `Engine/Binaries/Linux/UnrealEditor MyProject.uproject -RenderOffscreen -ModelContextProtocolStartServer`. Through a public `--secure` link, start Unsloth with `UNSLOTH_STUDIO_ALLOW_STDIO_MCP=1` ([details](./#local-mcp-servers-with-remote-access-or-lan-access)).

### Unreal Engine example <a href="#unreal-engine-example" id="unreal-engine-example"></a>

Try: _"Build a small, colorful village square with the Unreal tools: a grass slab, a stone well, four beige houses with red roofs and six trees."_ Naming the toolsets (`SceneTools`, `PrimitiveTools`, `MaterialInstanceTools`) helps the model find them faster.

Qwen3.8-27B builds the scene through Unreal's own tools.Rendered by Unreal Engine 5.8.

## Godot <a href="#godot" id="godot"></a>

1

#### Install Godot 4 <a href="#install-godot-4" id="install-godot-4"></a>

Get Godot 4.5+ from <a href="https://godotengine.org/download/" target="_blank">godotengine.org</a>, extract the zip and run it. No installer needed.

2

#### Install the plugin <a href="#install-the-plugin" id="install-the-plugin"></a>

Open the **AssetLib** tab (**Asset Store** in Godot 4.7), search **Godot MCP Native**, then download and install it.

3

#### Enable it <a href="#enable-it" id="enable-it"></a>

In **Project → Project Settings → Plugins**, tick **Godot MCP Native**.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FCMzRL4lRxGJrHAT8d146%252Fmcp-godot-plugin.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=12726ae55e289e662a163054d204bc43&#x26;sv=3" alt="Godot Project Settings, Plugins tab with Godot MCP Native enabled" height="396" width="2240">

4

#### Start its server <a href="#start-its-server-1" id="start-its-server-1"></a>

Open the **MCP** tab at the top of the editor, keep the transport on **http** (port 9080) and click **Start Server**. Tick **Auto Start** to start it with the editor next time.

Look for **Status: Running**.5

#### Connect Unsloth <a href="#connect-unsloth-3" id="connect-unsloth-3"></a>

Pick **More → Godot** in the **MCP** menu, tick the permission box, then **Test connection** and **Enable**.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FYDBxsjMV3z1MHIPxOMOm%252Fmcp-godot-setup.png%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=14529b40e2e8874019291c25a9166879&#x26;sv=3" alt="Godot MCP connected in Unsloth" height="371" width="448">

No display? Run `godot --headless --editor --path /path/to/project -- --mcp-server`.

### Godot example <a href="#godot-example" id="godot-example"></a>

Try: _"Use the Godot tools to make a self-playing Pong game."_

25 tool calls, then the game it made.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FGQ5cDj5EWbHFyRfsPX1O%252Fmcp-godot-result-lossless.webp%3Falt%3Dmedia&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=5a008427e8132c1e41cdee5fa957c707&#x26;sv=3" alt="" height="405" width="720">

## Figma <a href="#figma" id="figma"></a>

1

#### Open a file <a href="#open-a-file" id="open-a-file"></a>

Open a design file in the **Figma desktop app** (Windows or macOS, Dev or Full seat).

2

#### Start its server <a href="#start-its-server-2" id="start-its-server-2"></a>

With nothing selected, switch to **Dev Mode** and click **Enable desktop MCP server** in the right sidebar (port 3845).

3

#### Connect Unsloth <a href="#connect-unsloth-4" id="connect-unsloth-4"></a>

Pick **More → Figma** in the **MCP** menu, tick the permission box, then **Test connection** and **Enable**. Figma's server is read-only: the model can read frames, styles and assets but not change them.

## Roblox Studio <a href="#roblox-studio" id="roblox-studio"></a>

1

#### Turn on Studio's server <a href="#turn-on-studios-server" id="turn-on-studios-server"></a>

In Roblox Studio (Windows or macOS), open **Assistant → … → Manage MCP Servers** and turn on **Enable Studio as MCP server**.

2

#### Connect Unsloth <a href="#connect-unsloth-5" id="connect-unsloth-5"></a>

Pick **More → Roblox Studio** in the **MCP** menu, tick the permission box, then **Test connection** and **Enable**. Unsloth starts Roblox's own <a href="https://create.roblox.com/docs/studio/mcp" target="_blank">MCP launcher</a>, so there is no port to set.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>MCP Server</td><td><a href="./">.</a></td></tr><tr><td><strong>Next</strong></td><td>Multi-GPU Training</td><td><a href="../multi-gpu-fine-tuning-with-unsloth/">multi-gpu-fine-tuning-with-unsloth</a></td></tr></tbody></table>

Last updated 20 days ago
