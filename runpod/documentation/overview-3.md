---
description: >-
  Streamline your Pod deployments with templates, bundling prebuilt container
  images with hardware specs and network settings.
---

# Overview

templates are pre-configured [Docker image](https://docs.runpod.io/tutorials/introduction/containers#what-are-images) setups that let you quickly spin up Pods without manual environment configuration. Instead of installing PyTorch, configuring JupyterLab, and setting up dependencies yourself, you can select a template and have everything ready instantly.

## Explore templates <a href="#r_2aimndq6lkn4t9" id="r_2aimndq6lkn4t9"></a>

Browse official and community templates.

## Create a custom template <a href="#r_4aimndq6lkn4t9" id="r_4aimndq6lkn4t9"></a>

Build your own reusable Pod configuration.

## Manage your templates <a href="#r_6aimndq6lkn4t9" id="r_6aimndq6lkn4t9"></a>

Edit, share, and organize your templates.

## Environment variables <a href="#r_8aimndq6lkn4t9" id="r_8aimndq6lkn4t9"></a>

Configure template behavior with variables.

## Template types <a href="#template-types" id="template-types"></a>

| Type          | Description                                                                                         | Support                                                                                |
| ------------- | --------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| **Official**  | Curated by Runpod with proven demand and maintained quality. Regularly tested and updated.          | Full Runpod support                                                                    |
| **Community** | Created by users and promoted based on community usage. Wide variety of specialized configurations. | <a href="https://discord.com/invite/runpod" target="_blank">Community Discord</a> only |
| **Custom**    | Created by you for specialized workloads. Can be private or shared publicly.                        | Self-supported                                                                         |

{% hint style="warning" %}
Runpod does not maintain or provide customer support for community templates. If you encounter issues, contact the template creator directly or seek help on the <a href="https://discord.com/invite/runpod" target="_blank">community Discord</a>.
{% endhint %}

## What templates include <a href="#what-templates-include" id="what-templates-include"></a>

Templates contain all components needed to launch a fully configured Pod:

* **Container image**: The Docker image with all software packages and dependencies.
* **Hardware specifications**: Container disk size, volume size, and mount paths.
* **Network settings**: Exposed HTTP and TCP ports for web UIs or APIs.
* **Environment variables**: Pre-configured settings that customize application behavior.
* **Startup commands**: Instructions that run when the Pod launches.

Last modified on July 27, 2026<a href="https://github.com/runpod/docs/edit/main/pods/templates/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/templates/overview" target="_blank">Raise issue</a>
