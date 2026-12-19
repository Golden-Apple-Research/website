# Install kagent

## Install kagent

Install kagent and Agent Substrate, on a local kind cluster or on a Kubernetes cluster that you already run, with the kagent CLI or with Helm, then connect your model providers.

## Install kagent

Every installation puts the same pieces in your cluster: the CRDs, Agent Substrate, a PostgreSQL database, and kagent. Pick the path that fits where you install and how you manage the cluster.

[Start with the Quickstart](../../get-started/quickstart.md)

### Choose a path

|                | Local kind cluster                            | Kubernetes cluster that you already run                                                                                                  |
| -------------- | --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **kagent CLI** | [Quickstart](../../get-started/quickstart.md) | [Quickstart](../../get-started/quickstart.md), then [Customize the CLI installation](advanced-install.md#customize-the-cli-installation) |
| **Helm**       | [Install with Helm](install-with-helm.md)     | [Install with Helm](install-with-helm.md)                                                                                                |
| **Production** | Not recommended                               | [Advanced Install](advanced-install.md#install-with-helm): your own PostgreSQL and certificates                                          |

### Configure models

Agents call a model through a ModelConfig. The Quickstart and Helm installs create one for the provider that you pick, and you can add more providers at any time.

[Configure modelsConnect kagent to OpenAI, Anthropic, Gemini, Ollama, a cloud provider, or a model service of your own.](configure-model-providers/)

### After you install

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Verify the installation</strong></td><td>Check that every component runs and that the UI answers.</td><td><a href="advanced-install.md#verify-the-installation">#verify-the-installation</a></td></tr><tr><td><strong>Build your first agent</strong></td><td>Create your first agent in the kagent UI or as YAML.</td><td><a href="../../get-started/build-your-first-agent.md">build-your-first-agent.md</a></td></tr><tr><td><strong>Upgrade or uninstall</strong></td><td>Move to a later release, or remove kagent from the cluster.</td><td><a href="../operations/run-and-maintain/upgrade.md">upgrade.md</a></td></tr></tbody></table>

[Quickstart](../../get-started/quickstart.md)
