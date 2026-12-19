---
description: >-
  Tutorial for fine-tuning your own LLM and deploying it on your Android or
  iPhone with ExecuTorch.
---

# 📱How to Run and Deploy LLMs on your iOS or Android Phone

We’re excited to show how you can train LLMs then **deploy them locally** to **Android phones** and **iPhones**. We collabed with <a href="https://github.com/pytorch/executorch/" target="_blank">ExecuTorch</a> from PyTorch & Meta to create a streamlined workflow using quantization-aware training ([QAT](https://unsloth.ai/docs/blog/quantization-aware-training-qat)) then deploy them directly to edge devices. With <a href="https://github.com/unslothai/unsloth" target="_blank">Unsloth</a>, TorchAO and ExecuTorch, we show how you can:

* Use the same tech (ExecuTorch) Meta has to power billions on Instagram, WhatsApp
* Deploy Qwen3-0.6B locally to **Pixel 8** and **iPhone 15 Pro at \~40 tokens/s**
* Apply QAT via TorchAO to recover 70% of accuracy
* Get privacy first, instant responses and offline capabilities
* Use our <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb" target="_blank">free Colab notebook</a> to fine-tune Qwen3 0.6B and export it for phone deployment

<a href="how-to-run-and-deploy-llms-on-your-ios-or-android-phone.md#ios-deployment" class="button primary">iOS Tutorial</a> <a href="how-to-run-and-deploy-llms-on-your-ios-or-android-phone.md#android-deployment" class="button secondary">Android Tutorial</a>

**Qwen3-4B** deployed on a iPhone 15 Pro

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F7tFjmj9c3p6o4eN3oHQq%252Funknown.png%3Falt%3Dmedia%26token%3D009699b3-e48f-4a94-bcd0-26cf6dedb8eb&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=5bb7fe78826387d958649bc3a3aabab6&#x26;sv=3" alt="" height="1072" width="1179">

**Qwen3-0.6B** running at \~40 tokens/s

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FWI9nU1RQVrPbVXrIihfA%252Fimage.png%3Falt%3Dmedia%26token%3D5d58eb94-aeb3-42c3-a891-561ceb4e22db&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d8f9db24efb444f694a7e18562e2034f&#x26;sv=3" alt="" height="807" width="880">

### 🦥 Training Your Model <a href="#training-your-model" id="training-your-model"></a>

We support Qwen3, Gemma3, Llama3, Qwen2.5, Phi4 and many other models for phone deployment! Follow the <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb" target="_blank">**free Colab notebook**</a> **for Qwen3-0.6B deployment:**

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb" target="_blank">![Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2Fssl.gstatic.com%2Fcolaboratory-static%2Fcommon%2Fa5148809e616158531e9f9e267606382%2Fimg%2Ffavicon.ico\&width=20\&dpr=3\&quality=100\&sign=fd5f059018f19d2aedd936a8bff50919\&sv=3)Google Colabcolab.research.google.com</a>

First update Unsloth and install TorchAO and Executorch.

Then simply use `qat_scheme = "phone-deployment"` to signify we want to deploy it to a phone. Note we also set `full_finetuning = True` for full finetuning!

We’re using `qat_scheme = "phone-deployment"` we actually use `qat_scheme = "int8-int4"` under the hood to enable Unsloth/TorchAO QAT that _simulates_ INT8 dynamic activation quantization with INT4 weight quantization for Linear layers during training (via fake quantization operations) while keeping computations in 16bits. After training, the model is converted to a real quantized version so the on-device model is smaller and typically **retains accuracy better than naïve PTQ**.

After finetuning as described in the <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb" target="_blank">Colab notebook</a>, we then save it to a `.pte` file via Executorch:

### 🏁 Deployment After Training <a href="#deployment-after-training" id="deployment-after-training"></a>

And now with your `qwen3_0.6B_model.pte` file which is around 472MB in size, we can deploy it! Pick your device and jump straight in:

* [iOS Deployment](how-to-run-and-deploy-llms-on-your-ios-or-android-phone.md#ios-deployment) – Xcode route, simulator or device
* [Android Deployment](how-to-run-and-deploy-llms-on-your-ios-or-android-phone.md#android-deployment) – command-line route, no Unsloth required

## iOS Deployment <a href="#ios-deployment" id="ios-deployment"></a>

Tutorial to get your model running on iOS (tested on an iPhone 16 Pro but will work for other iPhones too). You will need a physical macOS based device which must be capable of running XCode 15.

### macOS Development Environment Setup <a href="#macos-development-environment-setup" id="macos-development-environment-setup"></a>

**Install Xcode & Command Line Tools**

1. Install Xcode from the Mac App Store (must be version 15 or later)
2. Open Terminal and verify your installation: `xcode-select -p`
3. Install command line tools and accept the license:
   1. `xcode-select --install`
   2. `sudo xcodebuild -license accept`
4. Launch Xcode for the first time and install any additional components when prompted
5. If asked to select platforms, choose iOS 18 and download it for simulator access

{% hint style="warning" %}
Important: The first Xcode launch is crucial! Don't skip those extra component installations! Check <a href="https://developer.apple.com/documentation/xcode/downloading-and-installing-additional-xcode-components" target="_blank">here</a> and <a href="https://developer.apple.com/documentation/safari-developer-tools/adding-additional-simulators" target="_blank">here</a> for additional help.
{% endhint %}

**Verify Everything Works:** `xcode-select -p`

You should see a path printed. If not, repeat step 3.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FJii1jArd6GQrdaCMHvyR%252Funknown.png%3Falt%3Dmedia%26token%3Dbd8b7a75-23e3-4474-b84b-ab9ad34cc401&#x26;width=300&#x26;dpr=3&#x26;quality=100&#x26;sign=d801042ea561310118181885b4e73135&#x26;sv=3" alt="" height="74" width="640">

### Apple Developer Account Setup <a href="#apple-developer-account-setup" id="apple-developer-account-setup"></a>

**For Physical devices only!**

{% hint style="info" %}
Skip this entire section if you're only using the iOS Simulator. You only need a paid developer account for deployment to a physical iPhone.
{% endhint %}

**Create Your Apple ID**

Don't have an Apple ID?<a href="https://support.apple.com/en-us/108647?device-type=iphone" target="_blank"> Sign up here</a>.

#### **Add Your Account to Xcode** <a href="#add-your-account-to-xcode" id="add-your-account-to-xcode"></a>

1. Open Xcode
2. Navigate to Xcode → Settings → Accounts
3. Click the + button and select Apple ID
4. Sign in with your regular Apple ID

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FxG5ifHNeI6xKWqHw1pxL%252Funknown.png%3Falt%3Dmedia%26token%3D875fb5e4-e5f3-4c88-9af6-cb4e587975ca&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=999cd4b26d2f60a793b202456c86c0a1&#x26;sv=3" alt="" height="1128" width="1600">

#### **Enroll in the Apple Developer Program** <a href="#enroll-in-the-apple-developer-program" id="enroll-in-the-apple-developer-program"></a>

ExecuTorch requires the `increased-memory-limit capability`, which needs a paid developer account:

1. Visit<a href="https://developer.apple.com/" target="_blank"> developer.apple.com</a>
2. Sign in with your Apple ID
3. Enroll in the Apple Developer Program

### Setup the ExecuTorch Demo App <a href="#setup-the-executorch-demo-app" id="setup-the-executorch-demo-app"></a>

**Grab the Example Code:**

**Open in Xcode**

1. Open `apple/etLLM.xcodeproj` in Xcode
2. In the top toolbar, select `iPhone 16 Pro` Simulator as your target device
3. Hit Play (▶️) to build and run

🎉 Success! The app should now launch in the simulator. It won't work yet, we need to add your model.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FA4n2u44u9sLlauCkhf1b%252Funknown.png%3Falt%3Dmedia%26token%3Dc93fef18-aab6-47cb-b301-d895466314f6&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=4820df960399d1a372cb7765709833ed&#x26;sv=3" alt="" height="1041" width="1600">

### Deploying to Simulator <a href="#deploying-to-simulator" id="deploying-to-simulator"></a>

**No Developer Account is needed.**

**Prepare Your Model Files**

1. Stop the simulator in Xcode (press the stop button)
2. Navigate to your HuggingFace Hub repo (if not saved locally)
3. Download these two files:
   1. `qwen3_0.6B_model.pte` (your exported model)
   2. tokenizer.json (the tokenizer)

**Create a Shared Folder on the Simulator**

1. Click the virtual Home button on the simulator
2. Open the Files App → Browse → On My iPhone
3. Tap the ellipsis (•••) button and create a new folder named `Qwen3test`

**Transfer Files Using the Terminal**

When you see the folder run the following:

**Load & Chat**

1. Return to the etLLM app in the simulator. Tap it to launch.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F55YWFJN49DCiHsy9EKOA%252Funknown.png%3Falt%3Dmedia%26token%3D4f8c8e90-df0b-4121-99eb-24437580724b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=0e34a2d3258aba1ccb73aea8730bcb96&#x26;sv=3" alt="" height="574" width="848">

1. Load the model and tokenizer from the Qwen3test folder

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FpwUCX0nfarr6HSUd0pd3%252Funknown.png%3Falt%3Dmedia%26token%3D923b6ad3-d6e6-4e64-8223-947410c2218e&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=53b62dd9d44ad010e16ee57e6e8b8999&#x26;sv=3" alt="" height="2048" width="1075">

1. Start chatting with your fine-tuned model! 🎉

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FJrEzy1bvVeb4qLFxPFit%252Funknown.png%3Falt%3Dmedia%26token%3D36b7c70b-f014-4323-bdc5-cc5bf0fd12af&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=451a26a33a18b181a796dce3a7ffd74a&#x26;sv=3" alt="" height="2048" width="1075">

### Deploying to Your Physical iPhone <a href="#deploying-to-your-physical-iphone" id="deploying-to-your-physical-iphone"></a>

**Initial Device Setup**

1. Connect your iPhone to your Mac via USB
2. Unlock your iPhone and tap "Trust This Device"
3. In Xcode, go to Window → Devices and Simulators
4. Wait until your device appears on the left (it may show "Preparing" for a bit)

**Configure Xcode Signing**

1. Add your Apple Account: Xcode → Settings → Accounts → `+`
2. In the project navigator, click the etLLM project (blue icon)
3. Select etLLM under TARGETS
4. Go to the Signing & Capabilities tab
5. Check "Automatically manage signing"
6. Select your Team from the dropdown

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FFm4a47e9Wuo7JiNbEeYl%252Funknown.png%3Falt%3Dmedia%26token%3D3f958363-6c0d-4608-8895-8376b0e1b1b1&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=c6c563b1e79dfe30a5f9966175f1aa2a&#x26;sv=3" alt="" height="1041" width="1600">

{% hint style="warning" %}
Change the Bundle Identifier to something unique (e.g., com.yourname.etLLM). This fixes 99% of provisioning profile errors
{% endhint %}

**Add the Required Capability**

1. Still in Signing & Capabilities, click + Capability
2. Search for "Increased Memory Limit" and add it

**Build & Run**

1. In the top toolbar, select your physical iPhone from the device selector
2. Hit Play (▶️) or press Cmd + R

**Trust the Developer Certificate**

Your first build will fail—this is normal!

1. On your iPhone, go to Settings → Privacy & Security → Developer Mode
2. Toggle On
3. Agree and accept notices
4. Restart device, return to Xcode and hit Play again

{% hint style="warning" %}
Developer Mode allows XCode to run and install apps on your iPhone
{% endhint %}

**Transfer Model Files to Your iPhone**

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FqAGQov6BgjlDSqA5GENN%252Funknown.png%3Falt%3Dmedia%26token%3D386b17df-703c-4e2c-9969-895577a98f0a&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=7be65c03b53000555c7daaf37bc2abe5&#x26;sv=3" alt="" height="487" width="1600">

1. Once the app is running, open Finder on your Mac
2. Select your iPhone in the sidebar
3. Click the Files tab
4. Expand etLLM
5. Drag and drop your .pte and tokenizer.json files directly into this folder
6. Be patient! These files are large and may take a few minutes

**Load & Chat**

1. On your iPhone, switch back to the etLLM app

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FXY4EPFNcxaaBpjVroja3%252Funknown.jpeg%3Falt%3Dmedia%26token%3D7e8eca62-a5de-4705-9f0c-832b40579e78&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=db9b1aceccde0f8e6b44f7c7ea7616f5&#x26;sv=3" alt="" height="734" width="1206">

1. Load the model and tokenizer from the app interface

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FUzKWYRNR02vkVn5S3SQ5%252Funknown.jpeg%3Falt%3Dmedia%26token%3D84a85440-bf98-438d-a035-d8a11912a7a8&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=ccf0345cdf82f42da3864a6564f162d6&#x26;sv=3" alt="" height="1600" width="1203">

1. Your fine-tuned Qwen3 is now running natively on your iPhone!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FBX1nCLPbsnuRQchJXyAS%252Funknown.png%3Falt%3Dmedia%26token%3Dd276d4d6-2fc7-4cba-87f1-634aaea29884&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=801333b78c9ea218fc38699091272757&#x26;sv=3" alt="" height="1600" width="736">

## Android Deployment <a href="#android-deployment" id="android-deployment"></a>

This guide covers how to build and install the ExecuTorch Llama demo app on an Android device (tested using Pixel 8 but will also work on other Android phones too) using a Linux/Mac command line environment. This approach minimizes dependencies (no Android Studio required) and offloads the heavy build process to your computer.

### Requirements <a href="#requirements" id="requirements"></a>

Ensure your development machine has the following installed:

* Java 17 (Java 21 is often the default but may cause build issues)
* Git
* Wget / Curl
* Android Command Line Tools
* <a href="https://www.xda-developers.com/install-adb-windows-macos-linux/" target="_blank">Guide to install</a> and setup `adb` on your android and your computer

#### Verification <a href="#verification" id="verification"></a>

Check that your Java version matches 17.x:

If it does not match, install it via Ubuntu/Debian:

Then set it as default or export `JAVA_HOME`:

If you are on a different OS or distribution, you might want to follow <a href="https://docs.oracle.com/en/java/javase/25/install/overview-jdk-installation.html" target="_blank">this guide</a> or just ask your favorite LLM to guide you through.

### Step 1: Install Android SDK & NDK <a href="#step-1-install-android-sdk-and-ndk" id="step-1-install-android-sdk-and-ndk"></a>

Set up a minimal Android SDK environment without the full Android Studio.

1\. Create the SDK directory:

1. Install Android Command Line Tools

### Step 2: Configure Environment Variables <a href="#step-2-configure-environment-variables" id="step-2-configure-environment-variables"></a>

Add these to your `~/.bashrc` or `~/.zshrc`:

Reload them:

### Step 3: Install SDK Components <a href="#step-3-install-sdk-components" id="step-3-install-sdk-components"></a>

ExecuTorch requires specific NDK versions.

Set the NDK variable:

### Step 4: Get the Code <a href="#step-4-get-the-code" id="step-4-get-the-code"></a>

We use the `executorch-examples` repository, which contains the updated Llama demo.

### Step 5: Fix Common Compilation Issues <a href="#step-5-fix-common-compilation-issues" id="step-5-fix-common-compilation-issues"></a>

Note that the current code doesn't have these issues but we have faced them previously and might be helpful to you:

**Fix "SDK Location not found":**

Create a `local.properties` file to explicitly tell Gradle where the SDK is:

**Fix `cannot find symbol` error:**

The current code uses a deprecated method `getDetailedError()`. Patch it with this command:

### Step 6: Build the APK <a href="#step-6-build-the-apk" id="step-6-build-the-apk"></a>

This step compiles the app and native libraries.

1. Navigate to the Android project:
2.  Build with Gradle (explicitly set `JAVA_HOME` to 17 to avoid toolchain errors):

    Note: The first run will take a few minutes.
3. The final generated apk can be found at:

### Step 7: Install on your Android device <a href="#step-7-install-on-your-android-device" id="step-7-install-on-your-android-device"></a>

You have two options to install the app.

#### Option A: Using ADB (Wired/Wireless) <a href="#option-a-using-adb-wired-wireless" id="option-a-using-adb-wired-wireless"></a>

If you have `adb` access to your phone:

#### Option B: Direct File Transfer <a href="#option-b-direct-file-transfer" id="option-b-direct-file-transfer"></a>

If you are on a remote VM or don't have a cable:

1. Upload the app-debug.apk to a place where you can download from on the phone
2. Download it on your phone
3. Tap to Install (Enable "Install from unknown sources" if prompted).

### Step 8: Transfer Model Files <a href="#step-8-transfer-model-files" id="step-8-transfer-model-files"></a>

The app needs the .pte model and tokenizer files.

1. Transfer Files: Move your model.pte and tokenizer.bin (or tokenizer.model) to your phone's storage (e.g., Downloads folder).
2. Open LlamaDemo App: Launch the app on your phone.
3. Select Model
4. Tap the Settings (gear icon) or the file picker.
5. Navigate to your Download folder.
6. Select your .pte file.
7. Select your tokenizer file.

Done! You can now chat with the LLM directly on your device.

### Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

* Build Fails? Check java -version. It MUST be 17.
* Model not loading? Ensure you selected both the `.pte` AND the `tokenizer`.
* App crashing? Valid `.pte` files must be exported specifically for ExecuTorch (usually XNNPACK backend for CPU).

### Transferring model to your phone <a href="#transferring-model-to-your-phone" id="transferring-model-to-your-phone"></a>

Currently, `executorchllama` app that we built only supports loading the model from a specific directory on Android that is unfortunately not accessible via regular file managers. But we can save the model files to the said directory using adb.

#### Make sure that adb is running properly and connected <a href="#make-sure-that-adb-is-running-properly-and-connected" id="make-sure-that-adb-is-running-properly-and-connected"></a>

1.  If you have connected via wireless debugging, you’d see something like this:

    <img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FX1uYoIhXRdboBK36FX9D%252Funknown.png%3Falt%3Dmedia%26token%3D32955e17-56b7-4e2c-a06d-a1558d51427b&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=121ab42be37538394865dc245e3973e8&#x26;sv=3" alt="" height="176" width="1022">

    Or if you have connected via a wire/cable:

    <img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FBu88g0y9ivw0UQYsUyJJ%252Funknown.png%3Falt%3Dmedia%26token%3D8eda0918-398f-486d-a1f2-6976f895a7c2&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=6b424413f5676f51cdc113dcb2266522&#x26;sv=3" alt="" height="176" width="538">

    If you haven’t given permissions to the computer to access your phone:

    <img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FSFkcwJyvgTcjvsPzCoDc%252Funknown.png%3Falt%3Dmedia%26token%3Dcb4bbdb6-4b83-473c-8a96-bbf75d8ba49e&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=825e6f9c80739ee6a1d70cd2f731b519&#x26;sv=3" alt="" height="176" width="538">
2. Then you need to check your phone for a pop up dialog that looks like (which you might want to allow)

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FfqqtrC2590Wd71uzzbA5%252Funknown.png%3Falt%3Dmedia%26token%3De9a15b34-d794-47d1-ac63-cc5809f3e650&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=d83cd1e024c88426ea415a003ee3886c&#x26;sv=3" alt="" height="1600" width="720">

Once done, it's time to create the folder where we need to place the `.pte` and `tokenizer.json` files.

Create the said directory on the phone’s path.

Verify that the directory is created properly.

Push the contents to the said directory. This might take a couple of minutes to more depending on your computer, the connection and the phone. Please be patient.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FwqtWYiRBiyAOhi3aecn9%252Fimage.png%3Falt%3Dmedia%26token%3Dab04a1d1-194d-420d-a980-3336f90e7e42&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=cc5bd376f6af533a548292009f70f624&#x26;sv=3" alt="" height="176" width="2010">

1. Open the `executorchllamademo` app you installed in Step 5, then tap the gear icon in the top-right to open Settings.
2. Tap the arrow next to Model to open the picker and select a model. If you see a blank white dialog with no filename, your ADB model push likely failed - redo that step. Also note it may initially show “no model selected.”
3. After you select a model, the app should display the model filename.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FmwIP3Fg2xWNfq5h719rE%252Funknown.png%3Falt%3Dmedia%26token%3D3b560fc2-6820-4dd1-a8fa-1a76e5523672&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=92a931103a14fe7d7c397a77b87f5427&#x26;sv=3" alt="" height="1600" width="720">

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F5ft9HycpKPtCYhWgTmMn%252Funknown.png%3Falt%3Dmedia%26token%3Ddc35909b-9541-4fb1-9c7a-7a4be242afd4&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=097b1b1ac87706a5ec5a8fc2e9a52f7b&#x26;sv=3" alt="" height="1600" width="720">

1. Now repeat the same for tokenizer. Click on the arrow next to the tokenizer field and select the corresponding file.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fhga4tR05b5D0IqLvB2PM%252Funknown.png%3Falt%3Dmedia%26token%3Dfb00738e-9429-4014-836d-3e35821279cd&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=900e4d29d56d1a702d75ab4e6536a6a8&#x26;sv=3" alt="" height="1600" width="720">

1. You might need to select the model type depending on which model you're uploading. Qwen3 is selected here.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FjAZd67Ruub3gfblDrwUs%252Funknown.png%3Falt%3Dmedia%26token%3Dcf0f6938-2e9c-4bf4-b0f2-c7512b5506ad&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=c449bdc7ce8ab47674b8964718c8a728&#x26;sv=3" alt="" height="1600" width="720">

1. Once you have selected both files, click on the "Load Model" button.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FGaPBdnweeeRIWgWsK9Fg%252Funknown.png%3Falt%3Dmedia%26token%3D73ec7e74-d9f8-4080-a6b0-ef239fd640d9&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=72fe0dd7b5cb01683adc0edc616b69a3&#x26;sv=3" alt="" height="1600" width="720">

1. It will take you back to the original screen with the chat window, and it might show "model loading". It might take a few seconds to finish loading depending on your phone's RAM and storage speeds.

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252F1XHwMpnWEB2JiwNAR6hy%252Funknown.png%3Falt%3Dmedia%26token%3D18bcff85-b67c-4bbe-a961-28f5c5e58ce3&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=1cded3bcbd406d865af690ccfbd95d4f&#x26;sv=3" alt="" height="1600" width="720">

1. Once it says "successfully loaded model," you can start chatting with the model. Et Voila, you now have an LLM running natively on your Android phone!

<img src="https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FRoYe3aDedHoovwfPJVOh%252Funknown.png%3Falt%3Dmedia%26token%3De9a2cc0a-2407-4c0b-adf1-6e2ba122212c&#x26;width=768&#x26;dpr=3&#x26;quality=100&#x26;sign=2ffa27fa0914269ee910833ab4609e52&#x26;sv=3" alt="" height="1600" width="720">

### 📱ExecuTorch powers billions <a href="#docs-internal-guid-7d7d5aee-7fff-f138-468c-c35853fee9ca" id="docs-internal-guid-7d7d5aee-7fff-f138-468c-c35853fee9ca"></a>

ExecuTorch <a href="https://engineering.fb.com/2025/07/28/android/executorch-on-device-ml-meta-family-of-apps/" target="_blank">powers on-device ML experiences for billions of people</a> on Instagram, WhatsApp, Messenger, and Facebook. Instagram Cutouts uses ExecuTorch to extract editable stickers from photos. In encrypted applications like Messenger, ExecuTorch enables on-device privacy aware language identification and translation. ExecuTorch supports over a dozen hardware backends across Apple, Qualcomm, ARM and <a href="https://ai.meta.com/blog/executorch-reality-labs-on-device-ai/" target="_blank">Meta’s Quest 3 and Ray Bans</a>.

## Other model support <a href="#other-model-support" id="other-model-support"></a>

* All Qwen 3 dense models (<a href="https://huggingface.co/unsloth/Qwen3-0.6B" target="_blank">Qwen3-0.6B</a>, <a href="https://huggingface.co/unsloth/Qwen3-4B" target="_blank">Qwen3-4B</a>, <a href="https://huggingface.co/unsloth/Qwen3-32B" target="_blank">Qwen3-32B</a> etc)
* All Gemma 3 models (<a href="https://huggingface.co/unsloth/gemma-3-270m-it" target="_blank">Gemma3-270M</a>, <a href="https://huggingface.co/unsloth/gemma-3-4b-it" target="_blank">Gemma3-4B</a>, <a href="https://huggingface.co/unsloth/gemma-3-27b-it" target="_blank">Gemma3-27B</a> etc)
* All Llama 3 models (<a href="https://huggingface.co/unsloth/Llama-3.1-8B-Instruct" target="_blank">Llama 3.1 8B</a>, <a href="https://huggingface.co/unsloth/Llama-3.3-70B-Instruct" target="_blank">Llama 3.3 70B Instruct</a> etc)
* Qwen 2.5, Phi 4 Mini models, and much more!

You can customize the <a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb" target="_blank">**free Colab notebook**</a> for Qwen3-0.6B to allow phone deployment for any of the models above!

**Qwen3 0.6B main phone deployment notebook**

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(0_6B)-Phone_Deployment.ipynb" target="_blank">![Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2Fssl.gstatic.com%2Fcolaboratory-static%2Fcommon%2Fa5148809e616158531e9f9e267606382%2Fimg%2Ffavicon.ico\&width=20\&dpr=3\&quality=100\&sign=fd5f059018f19d2aedd936a8bff50919\&sv=3)Google Colabcolab.research.google.com</a>

Works with Gemma 3

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma3_(4B).ipynb" target="_blank">![Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2Fssl.gstatic.com%2Fcolaboratory-static%2Fcommon%2Fd1a74e59c6ad862405906c9e6b671a6c%2Fimg%2Ffavicon.ico\&width=20\&dpr=3\&quality=100\&sign=a74cb14636911ed663cd1c7c318cec8e\&sv=3)Google Colabcolab.research.google.com</a>

Works with Llama 3

<a href="https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Llama3.2_(1B_and_3B)-Conversational.ipynb" target="_blank">![Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2Fssl.gstatic.com%2Fcolaboratory-static%2Fcommon%2F84612441351fe2e790189b84c430462f%2Fimg%2Ffavicon.ico\&width=20\&dpr=3\&quality=100\&sign=ef54706e87784d6ab721263719ad4472\&sv=3)Google Colabcolab.research.google.com</a>

Go to our [Unsloth Notebooks](https://unsloth.ai/docs/get-started/unsloth-notebooks) page for all other notebooks.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>llama-server</td><td><a href="llama-server-and-openai-endpoint-deployment-guide.md">llama-server-and-openai-endpoint-deployment-guide.md</a></td></tr><tr><td><strong>Next</strong></td><td>Troubleshooting Inference</td><td><a href="troubleshooting-inference.md">troubleshooting-inference.md</a></td></tr></tbody></table>

Last updated 5 months ago
