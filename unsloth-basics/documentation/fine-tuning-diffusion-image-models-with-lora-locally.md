---
description: >-
  Train an image LoRA on your own pictures in Unsloth, with examples for FLUX.3,
  Qwen-Image-2.1, MiniMax-H3-Image and MOSS-Image.
---

# Fine-tuning Diffusion Image Models with LoRA locally

A LoRA is a small add-on that teaches an image model a new style or subject. In Unsloth you train one from 10 to 50 of your own images, without writing code, then use it in **Create**. Each example below shows the same prompt and seed without (left) and with (right) a LoRA trained in Unsloth.

FLUX.3 Image Klein, 500 steps on 60 tarot cardsMOSS-Image without the LoRAWith a LoRA trained on 16 neon line-art images

## Which models you can train <a href="#which-models-you-can-train" id="which-models-you-can-train"></a>

ModelTrain onUse the LoRA onGPU memory (NVIDIA)Default steps, rank, learning rate, resolution

[FLUX.3 Image Klein](fine-tuning-diffusion-image-models-with-lora-locally.md#flux.3-image-klein)

FLUX.3 Klein Base

Klein and Klein Base

12 GB+ (nf4)

500, 32, 0.0001, 768

[Qwen-Image-2.1](fine-tuning-diffusion-image-models-with-lora-locally.md#qwen-image-2.1)

Qwen-Image-2.1

Qwen-Image-2.1 and Turbo

about 20 GB

500, 16, 0.0001, 768

[Qwen-Image-2.1-Turbo](fine-tuning-diffusion-image-models-with-lora-locally.md#qwen-image-2.1-turbo)

Qwen-Image-2.1

Turbo

about 20 GB

500, 16, 0.0001, 768

[MiniMax-H3-Image](fine-tuning-diffusion-image-models-with-lora-locally.md#minimax-h3-image)

MiniMax-H3-Image

MiniMax-H3-Image (full model)

32 GB+ (estimate)

150, 32, 0.00005, 1024

[MOSS-Image](fine-tuning-diffusion-image-models-with-lora-locally.md#moss-image)

MOSS-Image-SFT (or Base)

MOSS-Image INT8, FP8 or bf16

about 18 GB

500, 32, 0.0001, 768

Distilled models (Klein, Qwen-Image-2.1-Turbo) are not training bases: train on their base model and run the LoRA on the distilled one. For video models, see [Fine-tune LTX-2.5](https://unsloth.ai/docs/models/ltx-2.5/fine-tune-ltx-2.5) and [Fine-tune MiniMax-H3](https://unsloth.ai/docs/models/minimax-h3/fine-tune-minimax-h3).

## How to train an image LoRA <a href="#how-to-train-an-image-lora" id="how-to-train-an-image-lora"></a>

{% hint style="info" %}
Image LoRA training needs Unsloth 2026.11.5 or newer (MOSS-Image: a release newer than 2026.11.6). Launch with `unsloth studio -H 0.0.0.0 -p 8888`.
{% endhint %}

**You need:**

* A supported GPU. Memory depends on the model; see the table above. AMD training is supported with bf16 and nf4 bases. MOSS-Image needs an NVIDIA GPU with bf16 (Ampere or newer).
* **10 to 50 images** of one style or subject.
* A **trigger word** in every caption, such as `trtcrd` or `sks neon style`, to turn the LoRA on in prompts.

1

#### Prepare your images <a href="#prepare-your-images" id="prepare-your-images"></a>

* **Formats:** PNG, JPG, WebP or BMP.
* **Captions:** a `.txt` (or `.caption`) file with the same name next to each image, for example `card1.png` and `card1.txt`. You can instead put a `metadata.jsonl` in the folder with one line per image, such as `{"file_name": "card1.png", "text": "a trtcrd of a queen holding a cup"}`. A caption file wins over `metadata.jsonl`.
* **Trigger word:** start every caption with it. Images without a caption use the **Trigger prompt**; with no trigger prompt they are skipped.
* Keep the set to one style or one subject. 16 images were enough for the neon examples below.

One of 16 training images, caption ending in "sks neon style"2

#### Open Train and pick the model <a href="#open-train-and-pick-the-model" id="open-train-and-pick-the-model"></a>

In **Images**, click **Train** and set **Model family**. Pick the training base from the table above, for example **FLUX.3 Klein Base** for Klein or **Qwen-Image-2.1** for Turbo.

Train setup with the 1920 Tarot example dataset3

#### Add your images <a href="#add-your-images" id="add-your-images"></a>

Under **Training images**, pick **Upload new images...** and upload the images with their captions, or start from an example dataset such as **1920 Tarot** (60 cards, captions start with `a trtcrd of`). Set an **Adapter name**: the LoRA's name in Create.

4

#### Check the settings <a href="#check-the-settings" id="check-the-settings"></a>

The defaults per model are in the table above. All models use a constant schedule with **20 warmup steps**. Set **Sample every** (for example `100`) and a **Sample prompt** with your trigger word to see preview images while it trains.

Default settings for Qwen-Image-2.1

**Base precision** is the precision of the frozen base model:

* **Auto** (recommended): on NVIDIA it picks bf16, then int8, then nf4 by free GPU memory.
* **nf4** uses the least memory. Use it on NVIDIA GPUs with 20 to 24 GB for Qwen-Image-2.1.
* On AMD, use bf16, nf4 or Auto; int8 and fp8 training bases are not supported.

5

#### Start training <a href="#start-training" id="start-training"></a>

Click **Start training**. The loss is noisy; watch the smoothed line. Click a step number to compare the sample images.

FLUX.3 Klein Base, bf16: 3.68 images/s, 13.1 GB peakMOSS-Image samples at steps 0, 100 and 2006

#### Use the LoRA <a href="#use-the-lora" id="use-the-lora"></a>

When **Adapter ready** appears, the LoRA is in the LoRA list. Click **Deploy to Create** to load a model with your LoRA, then prompt with your trigger word and click **Generate**.

A finished run

To add it yourself, load the model in Create, click **Add LoRA** and pick your LoRA. FP8 and INT8 builds add LoRAs only when the model loads, so click **Reapply** after adding one. Lower the LoRA **Weight** below 1 for a lighter effect.

## Examples by model <a href="#examples-by-model" id="examples-by-model"></a>

### FLUX.3 Image Klein <a href="#flux.3-image-klein" id="flux.3-image-klein"></a>

Train on **FLUX.3 Klein Base**; the LoRA runs on both Klein and Klein Base. We trained on **1920 Tarot** (60 cards, trigger `trtcrd`) with the defaults: 500 steps took a little over 2 minutes on an NVIDIA RTX PRO 6000.

Base precisionTraining speedTraining loop memory

nf4

2.07 images/s

6.9 GB

int8

1.92 images/s

9.5 GB

bf16

3.69 images/s

13.1 GB

fp8

4.41 images/s

8.6 GB

Same prompt and seed on Klein, without (left) and with (right) the LoRA: `a trtcrd of a cat sitting on a throne holding a golden cup, "queen of cats"`.

16 steps, seed 42FLUX.3 Image Klein with the LoRA in Create

**Deploy to Create** loads Klein with your LoRA. If Klein Base loaded as FP8 or INT8, click **Reapply** after adding the LoRA. Full guide: [Fine-tune FLUX 3](https://unsloth.ai/docs/models/flux-3/fine-tune-flux-3).

### Qwen-Image-2.1 <a href="#qwen-image-2.1" id="qwen-image-2.1"></a>

Train on **Qwen-Image-2.1** (base `Qwen/Qwen-Image-2.1`). Budget about 20 GB on NVIDIA: the training loop uses about 6.5 GB with nf4, but caption encoding peaks at about 17.6 GB. Our run used **1920 Tarot** with the defaults and took about 7 minutes (3.5 for the 500 steps).

Base precisionTraining speedTraining loop memory

nf4

1.48 images/s

6.5 GB

int8

1.66 images/s

9.9 GB

bf16

2.56 images/s

16.0 GB

fp8

3.28 images/s

9.1 GB

Measured on an NVIDIA RTX PRO 6000. fp8 is experimental. nf4 runs of 200+ steps are compiled and faster (2.29 images/s).

Seed 42, 1024 × 1024, 25 steps, guidance 1; only the LoRA changes. Prompt: `a trtcrd of a cat sitting on a throne holding a golden cup, "queen of cats"`

Without the LoRAWith the LoRA (500 steps, nf4)

Use a square image near 1024 × 1024; a tall 832 × 1248 image showed little of the style. Full guide: [Fine-tune Qwen-Image-2.1](https://unsloth.ai/docs/models/qwen-image-2.1/fine-tune-qwen-image-2.1).

### Qwen-Image-2.1-Turbo <a href="#qwen-image-2.1-turbo" id="qwen-image-2.1-turbo"></a>

Turbo is distilled, so train on **Qwen-Image-2.1** and run the LoRA on Turbo. **Deploy to Create** after training loads Turbo with your LoRA; or load Turbo, click **Add LoRA**, pick your LoRA and click **Reapply**.

Seed 42, 1024 × 1024, 8 steps, guidance 1, INT8; only the LoRA changes (500 steps on 1920 Tarot). Prompt: `a trtcrd of a cat sitting on a throne holding a golden cup, "queen of cats"`

Without the LoRAWith the LoRA

Full guide: [Fine-tune Qwen-Image-2.1-Turbo](https://unsloth.ai/docs/models/qwen-image-2.1/qwen-image-2.1-turbo/fine-tune-qwen-image-2.1-turbo).

### MiniMax-H3-Image <a href="#minimax-h3-image" id="minimax-h3-image"></a>

Train on **MiniMax-H3-Image**. Plan for 32 GB+ of GPU memory (an estimate; tested on 96 GB) and about 95 GB of disk. **Auto** uses a bf16 base with 56 GB+ free (45.5 GB peak), else int8 (about 24 GB peak). The defaults are 150 steps at 1024 px and learning rate 0.00005; more steps can overcook the style and garble text. 150 steps on 1920 Tarot took about 100 seconds on an RTX PRO 6000 (about 8 minutes including the first download and load).

Seed 42, 1024 × 1024, enhancer off: `a trtcrd of a cat sitting on a throne holding a golden cup, "queen of cats"` and `a trtcrd of an astronaut standing on the moon holding a lantern, "the explorer"`.

No LoRAWeight 0.6Weight 1.0No LoRAWeight 1.0

**Deploy to Create** loads the full 66 GB model (not the FP8 repo) with the LoRA merged in; changing the LoRA or its **Weight** needs a reload. The style is strongest at 1024 × 1024, the training size. Full guide: [Fine-tune MiniMax-H3-Image](https://unsloth.ai/docs/models/minimax-h3-image/fine-tune-minimax-h3-image).

### MOSS-Image <a href="#moss-image" id="moss-image"></a>

Train on **OpenMOSS-Team/MOSS-Image-SFT** (the default) or **MOSS-Image-Base**. It needs an NVIDIA GPU with bf16 (not a T4); Unsloth suggests about 18 GB. Our nf4 run's training loop used 4.6 GB, and the whole run peaked at 16.5 GB while the Qwen3.5-9B text encoder encoded the captions. Resolution must be a multiple of 16.

Our run: 16 neon line-art images, nf4 base, rank 32, learning rate 0.0002, 512 px, 200 steps. It trained at 5.5 images/s on an NVIDIA RTX PRO 6000 (Colab G4) and took about 3.3 minutes including loading and previews.

Seed 7, 512 × 512, 25 steps, guidance 2.5; only the LoRA changes. Prompt: `a cat sitting on a sofa in a cozy living room, sks neon style`

INT8, without the LoRAINT8, LoRA added at loadbf16 (Speed Eager), without the LoRAbf16 (Speed Eager), LoRA weight 1

On the INT8 or FP8 build, click **Add LoRA**, pick your LoRA, then **Reapply**. On bf16, set **Advanced → Speed** to **Eager** or **Off (bit-exact)** before loading; with **Speed** on **Auto**, MOSS-Image compiles from the first image and LoRAs are turned off. Full guide: [Fine-tune MOSS-Image](https://unsloth.ai/docs/models/moss-image/fine-tune-moss-image).

## Tips <a href="#tips" id="tips"></a>

* **Use the trigger word** in your prompts. Prompts without it change much less.
* **Weight:** 1.0 gives the full style; 0.6 to 0.8 is subtler.
* **Image size:** the style is strongest near the training resolution and a square canvas.
* **Too strong or garbled text:** train fewer steps or lower the weight.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Previous</strong></td><td>Generate Images Diffusion</td><td><a href="how-to-run-image-diffusion-models-locally-with-unsloth.md">how-to-run-image-diffusion-models-locally-with-unsloth.md</a></td></tr><tr><td><strong>Next</strong></td><td>Fine-tuning Video Models</td><td><a href="fine-tuning-video-models-with-lora-locally.md">fine-tuning-video-models-with-lora-locally.md</a></td></tr></tbody></table>
