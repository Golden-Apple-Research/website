# GKE with Cluster Toolkit

Provision a GKE cluster and a private agentgateway with the Cluster Toolkit blueprint.

Deploy agentgateway on a new Google Kubernetes Engine (GKE) cluster with <a href="https://docs.cloud.google.com/cluster-toolkit/docs/overview" target="_blank">Cluster Toolkit</a>. Cluster Toolkit is an open-source tool that uses customizable <a href="https://docs.cloud.google.com/cluster-toolkit/docs/setup/cluster-blueprint" target="_blank">blueprints</a> to provision clusters on Google Cloud. Use this approach to manage the cloud infrastructure and gateway configuration together.

1.  Clone the <a href="https://github.com/GoogleCloudPlatform/cluster-toolkit/releases/tag/v1.111.0" target="_blank">Cluster Toolkit v1.111.0 release</a>, which includes the agentgateway blueprint:

    ```sh
    git clone --branch v1.111.0 https://github.com/GoogleCloudPlatform/cluster-toolkit.git
    cd cluster-toolkit
    ```
2. Follow the <a href="https://github.com/GoogleCloudPlatform/cluster-toolkit/blob/v1.111.0/community/examples/agentgateway-gke/README.md" target="_blank">released deployment guide</a>. The blueprint README is the source of truth for prerequisites, architecture, supported versions, configuration options, validation, troubleshooting, and cleanup.
3. To install agentgateway in an existing cluster, use the [Helm installation guide](helm.md).

[FluxCD](fluxcd.md)[Sample app](sample-app.md)
