# ArgoCD

Install agentgateway and related components.

In this installation guide, you install agentgateway in a Kubernetes cluster by using <a href="https://argoproj.github.io/cd/" target="_blank">Argo CD</a>. Argo CD is a declarative continuous delivery tool that is especially popular for large, production-level installations at scale. This approach incorporates Helm configuration files.

## Before you begin

1. Create or use an existing Kubernetes cluster.
2. Install the following command-line tools.
   * <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, the Kubernetes command line tool. Download the `kubectl` version that is within one minor version of the Kubernetes clusters you plan to use.
   * <a href="https://argo-cd.readthedocs.io/en/stable/cli_installation/" target="_blank">`argo`</a>, the Argo CD command line tool.
3.  If you do not already have Argo CD installed in your cluster, install it.

    ```shell
    kubectl create namespace argocd
    until kubectl apply --server-side --force-conflicts -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml > /dev/null 2>&1; do sleep 2; done
    # wait for deployment to complete
    kubectl -n argocd rollout status deploy/argocd-applicationset-controller
    kubectl -n argocd rollout status deploy/argocd-dex-server
    kubectl -n argocd rollout status deploy/argocd-notifications-controller
    kubectl -n argocd rollout status deploy/argocd-redis
    kubectl -n argocd rollout status deploy/argocd-repo-server
    kubectl -n argocd rollout status deploy/argocd-server   
    ```
4.  Update the default Argo CD password for the admin user to `gateway`.

    ```shell
    # bcrypt(password)=$2y$10$f6GlB5V/8OzCduEDEgBU.ugVn4vzxgT7cq7vuCebZAKoADaNve9Ve
    # password: gateway
    kubectl -n argocd patch secret argocd-secret \
     -p '{"stringData": {                         
     "admin.password": "$2y$10$f6GlB5V/8OzCduEDEgBU.ugVn4vzxgT7cq7vuCebZAKoADaNve9Ve",
     "admin.passwordMtime": "'$(date +%FT%T%Z)'"
     }}' 
    ```

## Install

Install agentgateway by using Argo CD.

1.  Install the custom resources of the Kubernetes Gateway API. This example uses Gateway API 1.7.0, but you can use any version within the [supported range](/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb) by setting the variable accordingly.

    ```sh
    export GWAPI_VERSION=1.7.0
    kubectl apply --server-side -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v$GWAPI_VERSION/standard-install.yaml
    ```

    Example output:

    ```console
    customresourcedefinition.apiextensions.k8s.io/backendtlspolicies.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/gatewayclasses.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/gateways.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/grpcroutes.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/httproutes.gateway.networking.k8s.io created
    customresourcedefinition.apiextensions.k8s.io/referencegrants.gateway.networking.k8s.io created
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>If you need to use an experimental feature such as TCPRoutes, install the experimental CRDs. For more information, see <a href="/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb#experimental-features">Experimental features in Gateway API</a>.</p></div>
2.  Port-forward the Argo CD server on port 9999.

    ```sh
    kubectl port-forward svc/argocd-server -n argocd 9999:443
    ```
3. Open the <a href="https://localhost:9999/" target="_blank">Argo CD UI</a>.
4.  Log in with the `admin` username and `gateway` password.

    <figure><img src="../../.gitbook/assets/argocd welcome.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/argocd welcome.png" alt=""><figcaption></figcaption></figure>
5.  Create an Argo CD application to deploy the agentgateway CRD Helm chart.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: argoproj.io/v1alpha1
    kind: Application
    metadata:
      name: agentgateway-crds-helm
      namespace: argocd
    spec:
      destination:
        namespace: agentgateway-system
        server: https://kubernetes.default.svc
      project: default
      source:
        chart: agentgateway-crds
        helm:
          skipCrds: false
        repoURL: cr.agentgateway.dev/charts
        targetRevision: v1.8.1
      syncPolicy:
        automated:
          # Prune resources during auto-syncing (default is false)
          prune: true 
          # Sync the app in part when resources are changed only in the target Kubernetes cluster
          # but not in the git source (default is false).
          selfHeal: true 
        syncOptions:
        - CreateNamespace=true 
        - ServerSideApply=true
    EOF
    ```
6.  Create an Argo CD application to install the agentgateway Helm chart. For development builds, you might also need to set `controller.image.pullPolicy=Always` to ensure you get the latest image.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: argoproj.io/v1alpha1
    kind: Application
    metadata:
      name: agentgateway-helm
      namespace: argocd
    spec:
      destination:
        namespace: agentgateway-system
        server: https://kubernetes.default.svc
      project: default
      source:
        chart: agentgateway
        helm:
          skipCrds: false
          parameters:
          - name: controller.image.pullPolicy
            value: "Always"
        repoURL: cr.agentgateway.dev/charts
        targetRevision: v1.8.1
      syncPolicy:
        automated:
          # Prune resources during auto-syncing (default is false)
          prune: true 
          # Sync the app in part when resources are changed only in the target Kubernetes cluster
          # but not in the git source (default is false).
          selfHeal: true 
        syncOptions:
        - CreateNamespace=true 
        - ServerSideApply=true
    EOF
    ```
7.  Verify that the control plane is up and running.

    ```sh
    kubectl get pods -n agentgateway-system 
    ```

    Example output:

    ```txt
    NAME                             READY   STATUS    RESTARTS   AGE
    agentgateway-helm-6b5bb4db6b-c2pkq   1/1     Running   0          4m4s
    ```
8.  Verify that the `agentgateway` GatewayClass is created. You can optionally take a look at how the gateway class is configured by adding the `-o yaml` option to your command.

    ```sh
    kubectl get gatewayclass agentgateway
    ```
9.  Open the Argo CD UI and verify that you see the Argo CD application with a `Healthy` and `Synced` status.

    <figure><img src="../../.gitbook/assets/argo app agw.png" alt=""><figcaption></figcaption></figure>

    <figure><img src="../../.gitbook/assets/argo app agw.png" alt=""><figcaption></figcaption></figure>

## Next steps

Now that you have agentgateway set up and running, check out the following guides to expand your gateway capabilities.

* [Set up your agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
* Review the [LLM consumption](../llm-consumption/), [inference routing](../llm-consumption/inference-workloads/), [MCP](../mcp-connectivity/), or [agent connectivity](../agent-connectivity/) guides to learn more about common agentgateway use cases.
* Deploy your apps in agentgateway by using [Argo Rollouts](/broken/pages/edf668359bbc79a64c7c4e8324e54f300060f174)

## Cleanup

You can remove the resources that you created in this guide.

Follow the [Uninstall with Argo CD guide](/broken/pages/f6b72c5b276841e2c58796ff56bcda78c533c6f4#argocd).

[Helm](helm.md)[FluxCD](fluxcd.md)
