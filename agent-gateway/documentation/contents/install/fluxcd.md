# FluxCD

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Install agentgateway and related components.

In this installation guide, you install agentgateway in a Kubernetes cluster by using <a href="https://fluxcd.io/" target="_blank">Flux</a>. Flux is a CNCF-graduated, GitOps-based continuous delivery tool that reconciles cluster state from a Git repository or OCI registry. This approach uses the `agentgateway` Helm charts that are published as OCI artifacts to `cr.agentgateway.dev`.

## Before you begin

1. Create or use an existing Kubernetes cluster.
2. Install the following command-line tools.
   * <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, the Kubernetes command line tool. Download the `kubectl` version that is within one minor version of the Kubernetes clusters you plan to use.
3. If you do not already have Flux installed in your cluster, install it by following the <a href="https://fluxcd.io/flux/installation/" target="_blank">Flux installation guide</a>. You can use the `flux` CLI, the <a href="https://fluxoperator.dev/" target="_blank">Flux Operator</a>, or any other supported method.

## Install

Install agentgateway by using Flux. The following steps use `kubectl apply` so you can try the procedure quickly, but in a GitOps workflow you would commit the same manifests to the Git or OCI source that Flux reconciles and let the controllers apply them for you.

1.  Create a `gateway-api` namespace and install the custom resources of the Kubernetes Gateway API version 1.7.0 by creating a `GitRepository` source and a `Kustomization` that reconciles the `standard` CRD channel from the upstream repository.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: Namespace
    metadata:
      name: gateway-api
    ---
    apiVersion: source.toolkit.fluxcd.io/v1
    kind: GitRepository
    metadata:
      name: gateway-api
      namespace: gateway-api
    spec:
      interval: 1h
      url: https://github.com/kubernetes-sigs/gateway-api
      ref:
        tag: v1.7.0
      sparseCheckout:
        - config/crd/standard
    ---
    apiVersion: kustomize.toolkit.fluxcd.io/v1
    kind: Kustomization
    metadata:
      name: gateway-api
      namespace: gateway-api
    spec:
      interval: 1h
      prune: true
      sourceRef:
        kind: GitRepository
        name: gateway-api
      path: ./config/crd/standard
    EOF
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>If you need to use an experimental feature such as TCPRoutes, reconcile the experimental channel by setting <code>sparseCheckout: [config/crd/experimental]</code> on the <code>GitRepository</code> and <code>path: ./config/crd/experimental</code> on the <code>Kustomization</code>. For more information, see <a href="/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb#experimental-features">Experimental features in Gateway API</a>.</p></div>
2.  Create the `agentgateway-system` namespace and the `OCIRepository` and `HelmRelease` resources that install the agentgateway CRD and control plane charts into it. For development builds, you might also need to set `controller.image.pullPolicy=Always` to ensure you get the latest image.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: Namespace
    metadata:
      name: agentgateway-system
    ---
    apiVersion: source.toolkit.fluxcd.io/v1
    kind: OCIRepository
    metadata:
      name: agentgateway-crds
      namespace: agentgateway-system
    spec:
      interval: 5m
      url: oci://cr.agentgateway.dev/charts/agentgateway-crds
      ref:
        tag: v1.8.1
    ---
    apiVersion: helm.toolkit.fluxcd.io/v2
    kind: HelmRelease
    metadata:
      name: agentgateway-crds
      namespace: agentgateway-system
    spec:
      interval: 5m
      releaseName: agentgateway-crds
      chartRef:
        kind: OCIRepository
        name: agentgateway-crds
      upgrade:
        strategy:
          name: RetryOnFailure
          retryInterval: 5m
    ---
    apiVersion: source.toolkit.fluxcd.io/v1
    kind: OCIRepository
    metadata:
      name: agentgateway
      namespace: agentgateway-system
    spec:
      interval: 5m
      url: oci://cr.agentgateway.dev/charts/agentgateway
      ref:
        tag: v1.8.1
    ---
    apiVersion: helm.toolkit.fluxcd.io/v2
    kind: HelmRelease
    metadata:
      name: agentgateway
      namespace: agentgateway-system
    spec:
      dependsOn:
        - name: agentgateway-crds
      interval: 5m
      releaseName: agentgateway
      chartRef:
        kind: OCIRepository
        name: agentgateway
      upgrade:
        strategy:
          name: RetryOnFailure
          retryInterval: 5m
      values:
        controller:
          image:
            pullPolicy: Always
    EOF
    ```
3.  Verify that the `HelmRelease` resources reconcile successfully.

    ```sh
    kubectl get helmrelease -n agentgateway-system
    ```

    Example output:

    ```txt
    NAME                AGE   READY   STATUS
    agentgateway        2m    True    Helm install succeeded for release agentgateway-system/agentgateway.v1
    agentgateway-crds   2m    True    Helm install succeeded for release agentgateway-system/agentgateway-crds.v1
    ```
4.  Verify that the control plane is up and running.

    ```sh
    kubectl get pods -n agentgateway-system
    ```

    Example output:

    ```txt
    NAME                             READY   STATUS    RESTARTS   AGE
    agentgateway-6b5bb4db6b-c2pkq   1/1     Running   0          4m4s
    ```
5.  Verify that the `agentgateway` GatewayClass is created. You can optionally take a look at how the GatewayClass is configured by adding the `-o yaml` option to your command.

    ```sh
    kubectl get gatewayclass agentgateway
    ```

## Next steps

Now that you have agentgateway set up and running, check out the following guides to expand your gateway capabilities.

* [Set up your agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
* Review the [LLM consumption](../llm-consumption/), [inference routing](../llm-consumption/inference-workloads/), [MCP](../mcp-connectivity/), or [agent connectivity](../agent-connectivity/) guides to learn more about common agentgateway use cases.

## Cleanup

You can remove the resources that you created in this guide.

Follow the [Uninstall with Flux guide](/broken/pages/f6b72c5b276841e2c58796ff56bcda78c533c6f4#flux).

[ArgoCD](argocd.md)[GKE with Cluster Toolkit](gke-with-cluster-toolkit.md)
