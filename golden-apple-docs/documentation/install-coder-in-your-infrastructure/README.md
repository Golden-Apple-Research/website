# Install Coder in your infrastructure

<details open>

<summary>On this page</summary>



</details>

This section is for a Coder deployment administrator who installs and runs the Coder control plane on infrastructure they control, including networks with no internet access.

{% hint style="success" %}
To try Coder on your own computer first, follow the [Quickstart](../quickstart/). To install only the `coder` command-line client and sign in to a deployment that already exists, use the <a href="https://coder.com/downloads" target="_blank">Coder downloads page</a>.
{% endhint %}

## Install the control plane <a href="#install-the-control-plane" id="install-the-control-plane"></a>

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Installation requirements</strong></td><td>Check the CPU, memory, database, platform versions, and network access the control plane needs.</td><td><a href="install-the-control-plane/installation-requirements.md">installation-requirements.md</a></td></tr><tr><td><strong>Air-gapped K3s quickstart</strong></td><td>Install Coder on one K3s node with no internet access, from staging the artifacts to a running workspace.</td><td><a href="install-the-control-plane/install-coder-on-kubernetes/install-coder-on-k3s-in-an-air-gapped-environment.md">install-coder-on-k3s-in-an-air-gapped-environment.md</a></td></tr><tr><td><strong>Install on Kubernetes</strong></td><td>The recommended platform for production, installed with the Helm chart on a managed cloud cluster, an on-premises cluster, or K3s.</td><td><a href="install-the-control-plane/install-coder-on-kubernetes/">install-coder-on-kubernetes</a></td></tr><tr><td><strong>Installation methods</strong></td><td>Compare every supported platform, from Kubernetes, Rancher, and OpenShift to Docker, Linux hosts, and cloud virtual machines.</td><td><a href="install-the-control-plane/">install-the-control-plane</a></td></tr></tbody></table>

## Run Coder in production <a href="#run-coder-in-production" id="run-coder-in-production"></a>

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Production deployment process</strong></td><td>Plan, prepare, install, validate, and operate a deployment that other people depend on.</td><td><a href="production-deployment-process.md">production-deployment-process.md</a></td></tr><tr><td><strong>Upgrade Coder</strong></td><td>Move a running deployment to a newer release, with steps for each installation method.</td><td><a href="operate-and-maintain/upgrade.md">upgrade.md</a></td></tr></tbody></table>

## Common tasks <a href="#common-tasks" id="common-tasks"></a>

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Air-gapped deployments</strong></td><td>Find what Coder and your templates download from the internet, and how to provide each download in a network with no internet access.</td><td><a href="prepare-prerequisites/air-gapped-deployments.md">air-gapped-deployments.md</a></td></tr><tr><td><strong>Use an external database</strong></td><td>Create a PostgreSQL role and database for the control plane, connect Coder to it, and use a custom schema if you need one.</td><td><a href="install-the-control-plane/use-coder-with-an-external-database.md">use-coder-with-an-external-database.md</a></td></tr><tr><td><strong>TLS and reverse proxies</strong></td><td>Serve Coder over HTTPS with its own TLS certificates, or behind Apache, Caddy, or NGINX.</td><td><a href="../administration/configure-control-plane-access/#tls--reverse-proxy">#tls--reverse-proxy</a></td></tr><tr><td><strong>Image pull secrets</strong></td><td>Pull workspace images from a private registry with a Kubernetes image pull secret that your template references.</td><td><a href="operate-and-maintain/define-imagepullsecrets-for-coder-workspaces.md">define-imagepullsecrets-for-coder-workspaces.md</a></td></tr></tbody></table>

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/index.md" target="_blank">Edit on GitHub</a>
