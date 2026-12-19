# Quickstart

## Quickstart

Install kagent and configure the model providers that your agents use.

## Quickstart

Install kagent and Agent Substrate on your Kubernetes cluster with one command, then open the dashboard and build your first agent.

[Install with CLI](quickstart.md#install-kagent)

### Before you begin

1. Install the following tools.
   * <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, the Kubernetes command line tool.
   * <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a> 3, the Kubernetes package manager. The kagent CLI runs `helm` to install each chart.
   * <a href="https://kind.sigs.k8s.io/docs/user/quick-start/#installation" target="_blank">`kind`</a> v0.32.0 or later, only if you create a local cluster.
2. Have a Kubernetes cluster at version **1.37 or later**.
3. Set the API key of your model provider.

For the full requirements, see <a href="../documentation/install-kagent/advanced-install.md#before-you-begin" target="_blank">Advanced Install</a>.

### Install with CLI

The CLI installation suits evaluation, because it deploys a development PostgreSQL database. To pin a release or pass your own chart values, see <a href="../documentation/install-kagent/advanced-install.md#customize-the-cli-installation" target="_blank">Customize the CLI installation</a>.

1.  Install the kagent CLI and run it. The first command downloads the `kagent` CLI. The second installs the CRDs, Agent Substrate, a development PostgreSQL database, and kagent into your cluster, and takes a few minutes. `kagent install` reads the API key that you set in [Before you begin](quickstart.md#before-you-begin), and uses OpenAI unless you name another provider in the `--provider` flag.

    On Windows, install the CLI from PowerShell. The script installs `kagent.exe` in `%LOCALAPPDATA%\Programs\kagent`, verifies its checksum, and adds the directory to your user `PATH`. Set the API key in the same PowerShell session.

    ```powershell
    $env:OPENAI_API_KEY = "your-api-key-here"
    irm https://raw.githubusercontent.com/kagent-dev/kagent/main/scripts/get-kagent.ps1 | iex
    kagent install
    ```

    <figure><img src="../.gitbook/assets/kagent install cli kind.gif" alt="A terminal creating a kind cluster, running the kagent install command, and listing the running kagent pods"><figcaption><p>Figure: Installing kagent on a local kind cluster with the CLI, sped up</p></figcaption></figure>
2.  Open the kagent dashboard. The dashboard lists your agents, models, MCP servers, and the tools that kagent discovered.

    ```bash
    kagent dashboard
    ```

    The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

    <figure><img src="../.gitbook/assets/kagent ui dashboard.png" alt="The kagent dashboard after a fresh installation"><figcaption><p>Figure: The kagent dashboard after a fresh installation</p></figcaption></figure>

    <figure><img src="../.gitbook/assets/kagent ui dashboard dark.png" alt="The kagent dashboard after a fresh installation"><figcaption><p>Figure: The kagent dashboard after a fresh installation</p></figcaption></figure>

Then <a href="build-your-first-agent.md" target="_blank">build your first agent</a>.

### Next steps

[Build your first agent](build-your-first-agent.md)

[Verify the installation](../documentation/install-kagent/advanced-install.md#verify-the-installation)

[Configure model providers](../documentation/install-kagent/configure-model-providers/)

[Setup](../documentation/install-kagent/)[Tutorials](../documentation/tutorials/)
