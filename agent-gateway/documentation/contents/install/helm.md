# Helm

Verified : Automated tests passed for: End-to-end run: Every step ran in a fresh test environment and the results were checked.

Install agentgateway and related components.

In this installation guide, you install the agentgateway control plane**Control Plane**Components that manage and distribute configuration and policies to the data plane. in a Kubernetes cluster by using <a href="https://helm.sh/" target="_blank">Helm</a>. Helm is a popular package manager for Kubernetes configuration files. This approach is flexible for adopting to your own command line, continuous delivery, or other workflows.

As part of the control plane installation, you enable the agentgateway data plane.

## Before you begin

1. Create or use an existing Kubernetes cluster.
2. Install the following command-line tools.
   * <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, the Kubernetes command line tool. Download the `kubectl` version that is within one minor version of the Kubernetes clusters you plan to use.
   * <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a>, the Kubernetes package manager.

## Install

Install the agentgateway control plane by using Helm.

1.  Install the custom resources of the Kubernetes Gateway API. The examples in this guide use Gateway API 1.7.0 for the standard channel and 1.7.0 for the experimental channel, but you can use any version within the [supported range](/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb) by setting the variable accordingly.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Azure Kubernetes Service (AKS) with managed Gateway API?</strong> If you enabled <a href="https://learn.microsoft.com/azure/aks/managed-gateway-api" target="_blank">managed Gateway API</a> on your cluster, skip this step. AKS installs the standard channel CRDs and manages their lifecycle. It does not allow experimental channel CRDs, so guides that require them do not work on these clusters. The CRD bundle version follows the Kubernetes version of the cluster. Make sure that it is in the Gateway API range in the <a href="/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb">versions table</a>. Features that became standard in a later Gateway API version than your bundle are also unavailable, as listed in <a href="/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb#experimental-features">Experimental features in Gateway API</a>.</p></div>

    Example output:

    ```console
    customresourcedefinition.apiextensions.k8s.io/gatewayclasses.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/gateways.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/httproutes.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/referencegrants.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/grpcroutes.gateway.networking.k8s.io created
    ```
2. Apply the agentgateway CRDs for the upgrade version by using Helm.
   1.  **Optional**: To check the CRDs locally, download the CRDs to a `helm` directory.

       ```sh
       helm template --version v1.8.1 agentgateway-crds oci://cr.agentgateway.dev/charts/agentgateway-crds --output-dir ./helm
       ```

       The command writes all CRDs to a single `./helm/agentgateway-crds/templates/crds.yaml` file as compact JSON. To read the CRDs as formatted YAML, pull and unpack the chart instead. The CRDs are in the `files/crds` directory.

       ```sh
       helm pull oci://cr.agentgateway.dev/charts/agentgateway-crds --version v1.8.1 --untar --untardir ./helm-pull
       ls ./helm-pull/agentgateway-crds/files/crds
       ```

       Example output:

       ```txt
       agentgateway.dev_agentgatewaybackends.yaml
       agentgateway.dev_agentgatewaymodels.yaml
       agentgateway.dev_agentgatewayparameters.yaml
       agentgateway.dev_agentgatewaypolicies.yaml
       ```
   2.  Deploy the agentgateway CRDs by using Helm. This command creates the agentgateway-system namespace and creates the agentgateway CRDs in the cluster.

       <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Why does the CRD installation use a namespace?</strong> CRDs are cluster-scoped resources, so the <code>--namespace</code> flag does not scope the CRDs themselves. Instead, Helm uses it to decide where to store the metadata of the release, which is kept in a Secret that is named <code>sh.helm.release.v1.&#x3C;release-name></code> and that is namespaced. Installing the CRD chart into the agentgateway-system namespace keeps the release record for the CRDs next to the release record for the control plane, so that <code>helm list</code>, <code>helm upgrade</code>, and <code>helm uninstall</code> find both releases with the same <code>-n agentgateway-system</code> flag. The CRDs themselves are registered cluster-wide and can be used from any namespace.</p></div>
3. Install the agentgateway Helm chart.
   1.  **Optional**: Pull and inspect the agentgateway Helm chart values before installation. You might want to update the Helm chart values files to customize the installation. For example, you might change the namespace, update the resource limits and requests, or enable extensions such as for AI.

       ```sh
       helm pull oci://cr.agentgateway.dev/charts/agentgateway --version v1.8.1

       tar -xvf agentgateway-v1.8.1.tgz

       open agentgateway/values.yaml
       ```
   2.  Install agentgateway control plane by using Helm. If you modified the `values.yaml` file with custom installation values, add the `-f agentgateway/values.yaml` flag.

       Example output:

       ```txt
       NAME: agentgateway
       LAST DEPLOYED: Thu Feb 13 14:03:51 2025
       NAMESPACE: agentgateway-system
       STATUS: deployed
       REVISION: 1
       TEST SUITE: None
       ```
4.  Verify that the control plane is up and running.

    ```sh
    kubectl get pods -n agentgateway-system
    ```

    Example output:

    ```txt
    NAME                                      READY   STATUS    RESTARTS   AGE
    agentgateway-78658959cd-cz6jt             1/1     Running   0          12s
    ```
5.  Verify that the `agentgateway` GatewayClass is created. You can optionally take a look at how the GatewayClass is configured by adding the `-o yaml` option to your command.

    ```sh
    kubectl get gatewayclass agentgateway
    ```

    Example output:

    ```txt
    NAME             CONTROLLER                       ACCEPTED   AGE   
    agentgateway     agentgateway.dev/agentgateway    True       6m36s
    ```

## Next steps

Now that you have the agentgateway control plane set up and running, check out the following guides to start using the agentgateway data plane.

* Learn more about [agentgateway, its features and benefits](../about/overview.md).
* [Set up an agentgateway proxy](../gateway-setup/) to start routing to AI workloads.

## Cleanup

You can remove the resources that you created in this guide.

Follow the [Uninstall guide](/broken/pages/f6b72c5b276841e2c58796ff56bcda78c533c6f4).

[ArgoCD](argocd.md)
