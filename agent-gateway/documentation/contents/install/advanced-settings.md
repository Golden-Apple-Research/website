# Advanced settings

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. Helm values: The Helm values on this page were checked against the values the chart accepts.

Install agentgateway and related components.

You can update several installation settings in your Helm values file. For example, you can update the namespace, set resource limits and requests, or enable extensions such as for AI.

*   **Show all values**:

    ```sh
    helm show values oci://cr.agentgateway.dev/charts/agentgateway --version v$NEW_VERSION
    ```
*   **Get a file with all values**: You can get a `agentgateway/values.yaml` file for the upgrade version by pulling and inspecting the Helm chart locally.

    ```sh
    helm pull oci://cr.agentgateway.dev/charts/agentgateway --version v$NEW_VERSION
    tar -xvf agentgateway-v$NEW_VERSION.tgz
    open agentgateway/values.yaml
    ```

For more information, see the [Helm reference docs](/broken/pages/4427785fa8699645cc71b28965df48e194cf2904).

## Development builds

When using the development build 0.0.0-latest-dev, add `--set controller.image.pullPolicy=Always` to ensure you get the latest image. For production environments, this setting is not recommended as it might impact performance.

## Experimental Gateway API features

Experimental Gateway API features follow the channel of the Gateway API CRDs that you install. To use a feature that is experimental in your Gateway API version, install the experimental channel of the Gateway API CRDs.

For the list of experimental features and the install command, see [Experimental features in Gateway API](/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb#experimental-features).

## Leader election

Leader election is enabled by default to ensure that you can run agentgateway in a multi-control plane replica setup for high availability.

You can disable leader election by setting the `controller.disableLeaderElection` to `true` in your Helm chart.

```yaml
controller:
  disableLeaderElection: true
```

## Multiple control planes

You can run multiple independent agentgateway control planes in the same cluster. This setup is different from running multiple replicas of one control plane for high availability. Each independent control plane manages its own GatewayClass and set of Gateways.

Each additional control plane needs the following Helm settings.

| Setting                       | Description                                                                                                                               |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Release namespace             | Install each control plane in a separate namespace. The namespace separates the namespaced Helm resources and the leader election leases. |
| `gatewayClassName`            | A unique GatewayClass name. GatewayClasses are cluster-scoped, so their names must be unique across the cluster.                          |
| `controllerName`              | A unique controller name. The controller reconciles only the GatewayClasses whose `spec.controllerName` matches this value.               |
| `discoveryNamespaceSelectors` | Optional. The namespaces that the control plane watches for gateway configuration. Omit to watch all namespaces.                          |

{% hint style="warning" %}
Change `gatewayClassName` and `controllerName` together. If an additional installation changes only `controllerName`, both installations try to manage the default `agentgateway` GatewayClass. Separate release namespaces do not prevent this conflict, because GatewayClasses are cluster-scoped.
{% endhint %}

The following steps add a second control plane for a `tenant-b` team. The agentgateway and Kubernetes Gateway API custom resource definitions (CRDs) are cluster-scoped, so you install them only once per cluster and not again for each control plane.

1.  Create the namespace for the workloads and Gateways that the second control plane manages, and label it so that the second control plane discovers it.

    ```sh
    kubectl create namespace tenant-b
    kubectl label namespace tenant-b gateway-controller=tenant-b
    ```
2.  Create a `secondary-values.yaml` file for the second control plane. Each entry in `discoveryNamespaceSelectors` is disjunctive (OR semantics), so the control plane watches a namespace if that namespace matches any entry. This example matches two sets of namespaces: the control plane’s own namespace, `agentgateway-tenant-b-system`, and every namespace with the `gateway-controller: tenant-b` label. Include the control plane’s own namespace, because the controller watches resources in that namespace, such as the certificate that secures its xDS connection.

    ```yaml
    gatewayClassName: agentgateway-tenant-b
    controllerName: agentgateway.dev/agentgateway-tenant-b

    discoveryNamespaceSelectors:
    - matchExpressions:
      - key: kubernetes.io/metadata.name
        operator: In
        values:
        - agentgateway-tenant-b-system
    - matchLabels:
        gateway-controller: tenant-b
    ```
3.  Install the second control plane in its own namespace.

    ```sh
    helm upgrade -i --create-namespace \
    -n agentgateway-tenant-b-system agentgateway-tenant-b oci://cr.agentgateway.dev/charts/agentgateway \
    --version v1.8.1 \
    -f secondary-values.yaml
    ```
4.  Verify that each control plane owns its own GatewayClass.

    ```sh
    kubectl get gatewayclass -o custom-columns='NAME:.metadata.name,CONTROLLER:.spec.controllerName'
    ```

    Example output:

    ```console
    NAME                    CONTROLLER
    agentgateway            agentgateway.dev/agentgateway
    agentgateway-tenant-b   agentgateway.dev/agentgateway-tenant-b
    ```
5.  Create a Gateway that references the GatewayClass of the second control plane.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: tenant-b-gateway
      namespace: tenant-b
    spec:
      gatewayClassName: agentgateway-tenant-b
      listeners:
      - name: http
        protocol: HTTP
        port: 80
    EOF
    ```
6.  Verify that the second control plane provisions the proxy for the Gateway.

    ```sh
    kubectl get gateway,pods -n tenant-b
    ```

    Example output:

    ```console
    NAME                                                 CLASS                   ADDRESS   PROGRAMMED   AGE
    gateway.gateway.networking.k8s.io/tenant-b-gateway   agentgateway-tenant-b             True         12s

    NAME                                   READY   STATUS    RESTARTS   AGE
    pod/tenant-b-gateway-766895c6d-zkpxt   1/1     Running   0          12s
    ```

{% hint style="info" %}
If you omit `discoveryNamespaceSelectors`, each control plane watches gateway configuration in all namespaces. The unique controller and GatewayClass names still separate ownership, but they do not isolate discovery by namespace. If you enable proxy monitoring, also add the custom GatewayClass to `monitoring.proxy.gatewayClassNames` for that installation.
{% endhint %}

## Namespace discovery

You can limit the namespaces that agentgateway watches for gateway configuration. For example, you might have a multi-tenant cluster with different namespaces for different tenants. You can limit agentgateway to only watch a specific namespace for gateway configuration.

Namespace selectors are a list of matched expressions or labels.

* `matchExpressions`: Use this field for more complex selectors where you want to specify an operator such as `In` or `NotIn`.
* `matchLabels`: Use this field for simple selectors where you want to specify a label key-value pair.

Each entry in the list is disjunctive (OR semantics). This means that a namespace is selected if it matches any selector.

You can also use matched expressions and labels together in the same entry, which is conjunctive (AND semantics).

The following example selects namespaces for discovery that meet either of the following conditions:

* The namespace has the label `environment=prod` and the label `version=v2`, or
* The namespace has the label `version=v3`

```yaml
discoveryNamespaceSelectors:
- matchExpressions:
  - key: environment
    operator: In
    values:
    - prod
  matchLabels:
    version: v2
- matchLabels:
    version: v3
```

## Istio resource discovery

By default, the ClusterRole for the agentgateway control plane includes permission to read Istio ServiceEntry and WorkloadEntry resources, so that the controller can discover mesh services and workloads. In a cluster that does not have the Istio custom resource definitions (CRDs) installed, that rule refers to resources that do not exist. Set `istio.enabled` to `false` to leave the rule out.

```yaml
istio:
  enabled: false
```

Keep the following behavior in mind:

* The value controls RBAC generation only. It does not turn off Istio integration in the controller. To change whether gateways join the mesh, use `istio.autoEnabled`, or the `spec.istio` section of an `AgentgatewayParameters` resource.
*   Helm accepts a value that the installed chart does not define, so this setting has no effect on a chart version that predates it. After you upgrade, confirm that the rule is gone. The chart names the ClusterRole after the release namespace, so adjust the name if you installed into a different namespace.

    ```sh
    kubectl get clusterrole agentgateway-agentgateway-system -o yaml | grep networking.istio.io
    ```

    A command that returns no output means that the rule is no longer granted.

## TLS encryption

You can enable TLS encryption for the xDS gRPC server in the agentgateway control plane. For more information, see the [TLS encryption](tls-encryption.md) docs.

## Autoscaling

You can configure Horizontal Pod Autoscaler or Vertical Pod Autoscaler policies for the agentgateway control plane. To set up these policies, you use the `horizontalPodAutoscaler` or `verticalPodAutoscaler` fields in the Helm chart.

{% hint style="info" %}
Note that agentgateway uses leader election if multiple replicas are present. The elected leader’s workload is typically larger than the workload of non-leader replicas and therefore drives the overall infrastructure cost. Because of that, Vertical Pod Autoscaling can be a reasonable solution to ensure that the elected leader has the resources it needs to perform its work successfully. In cases where the leader has a large workload, Horizontal Pod Autoscaling might not be as effective as it adds more replicas that do not reduce the workload of the elected leader.
{% endhint %}

{% hint style="warning" %}
If you plan to set up both VPA and HPA policies, make sure to closely monitor performance and cost during scale up events. Using both policies can lead to conflict or even destructive loops that impact the performance of your control plane.
{% endhint %}

### Vertical Pod Autoscaler (VPA)

Vertical Pod Autoscaler (VPA) is a Kubernetes component that automatically adjusts the CPU and memory reservations of your pods to match their actual usage.

The following Helm configuration ensures that the control plane pod is always assigned a minimum of 0.1 CPU cores (100millicores) and 128Mi of memory.

```yaml

verticalPodAutoscaler:
  updatePolicy:
    updateMode: Auto
  resourcePolicy:
    containerPolicies:
    - containerName: "*"
      minAllowed:
        cpu: 100m
        memory: 128Mi
```

### Horizontal Pod Autoscaler (HPA)

Horizontal Pod Autoscaler (HPA) adds more instances of the pod to your environment when certain memory or CPU thresholds are reached.

In the following example, you want to have 1 control plane replica running at any given time. If the CPU utilization averages 80%, you want to gradually scale up your replicas. You can have a maximum of 5 replicas at any given time.

```yaml

horizontalPodAutoscaler:
  minReplicas: 1
  maxReplicas: 5
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 80
```

**Note**: To monitor the memory and CPU threshold, you need to deploy the Kubernetes `metrics-server` in your cluster. The `metrics-server` retrieves metrics, such as CPU and memory consumption for your workloads.

You can install the server with the following command:

```sh
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl -n kube-system patch deployment metrics-server \
 --type=json \
 -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
```

Then, start monitoring CPU and memory consumption with the `kubectl top pod` command.

## PriorityClass

You can assign a PriorityClassName to the control plane pods by using the Helm chart. <a href="https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/" target="_blank">Priority</a> indicates the importance of a pod relative to other pods. If a pod cannot be scheduled, the scheduler tries to preempt (evict) lower priority pods to make scheduling of the pending pod possible.

To assign a PriorityClassName to the control plane, you must first create a PriorityClass resource. The following example creates a PriorityClass with the name `system-cluster-critical` that assigns a priority of 1 Million.

```yaml
kubectl apply -f- <<EOF
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: system-cluster-critical
value: 1000000
globalDefault: false
description: "Use this priority class on system-critical pods only."
EOF
```

In your Helm values file, add the name of the PriorityClass in the `controller.priorityClassName` field.

```yaml
controller:
  priorityClassName: 
```

## Common labels

Add custom labels to all resources that are created by the agentgateway Helm charts, including the Deployment, Service, ServiceAccount, and ClusterRoles. This allows you to better organize your resources or integrate with external tooling.

The following snippet adds the `label-key` and `agw-managed` labels to all resources.

```yaml

commonLabels: 
  label-key: label-value
  agw-managed: "true"
```

## PodDisruptionBudget

Configure a Pod Disruption Budget to ensure that a minimum number of control plane instances are up and running at any given time during voluntary disruptions, such as upgrades. In this example, 50% of your control plane instances must be running.

```yaml
controller:
  podDisruptionBudget:
    minAvailable: 50%
```

## Init containers

Use `controller.extraInitContainers` to run containers before the controller starts. This setting affects only the control plane pod.

Set `restartPolicy: Always` for a <a href="https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/" target="_blank">native sidecar container</a>. It starts before the controller and runs for the life of the pod. Native sidecars require Kubernetes 1.29 or later.

The controller image has no shell, so you cannot run commands in the controller container with `kubectl exec`. The following example adds a shell through a native sidecar. Containers in a pod share a network namespace, so the shell can inspect the controller’s network from inside the pod, such as the ports that the controller listens on or how the pod resolves DNS names.

1.  Create a Helm values file that adds the sidecar.

    ```sh
    cat > init-values.yaml <<'EOF'
    controller:
      extraInitContainers:
      - name: debug-shell
        image: busybox:1.38.0
        restartPolicy: Always
        command: ["sh", "-c", "sleep infinity"]
    EOF
    ```
2.  Optional: Render the controller Deployment to check the init container.

    ```sh
    helm template agentgateway oci://cr.agentgateway.dev/charts/agentgateway \
      --version v1.8.1 \
      --namespace agentgateway-system \
      -f init-values.yaml \
      --show-only templates/deployment.yaml | sed -n '/initContainers:/,/containers:/p'
    ```

    Example output:

    ```yaml
          initContainers:
            - command:
              - sh
              - -c
              - sleep infinity
              image: busybox:1.38.0
              name: debug-shell
              restartPolicy: Always
          containers:
    ```
3.  Upgrade the controller Helm release with the values file. The controller pod restarts. For more information about upgrades, see [Upgrade](/broken/pages/ae5cb1dbb95698b8affbc256cb86cb19047c051a).

    ```sh
    helm upgrade -i agentgateway oci://cr.agentgateway.dev/charts/agentgateway \
      --version v1.8.1 \
      --namespace agentgateway-system \
      --reuse-values \
      -f init-values.yaml
    ```
4.  Check that the controller pod runs both containers.

    ```sh
    kubectl get pods -n agentgateway-system -l app.kubernetes.io/name=agentgateway
    ```

    Example output:

    ```
    NAME                            READY   STATUS    RESTARTS   AGE
    agentgateway-86bd4c7557-8nctr   2/2     Running   0          39s
    ```
5.  Run a command in the sidecar. For example, list the ports that the controller listens on. The output shows that the [controller admin server](/broken/pages/678e31772045d5704390e987aea59a63a9f361a9#control-plane) on port `9095` accepts connections only from inside the pod.

    ```sh
    kubectl exec -n agentgateway-system deploy/agentgateway -c debug-shell -- netstat -tln
    ```

    Example output:

    ```
    Active Internet connections (only servers)
    Proto Recv-Q Send-Q Local Address           Foreign Address         State
    tcp        0      0 127.0.0.1:9095          0.0.0.0:*               LISTEN
    tcp        0      0 :::9978                 :::*                    LISTEN
    tcp        0      0 :::9093                 :::*                    LISTEN
    tcp        0      0 :::9092                 :::*                    LISTEN
    ```

To remove the sidecar, upgrade the release again with `--reuse-values --set controller.extraInitContainers=null`.

## Namespace-scoped write permissions

By default, the controller holds cluster-wide write permissions for the objects that it provisions for a Gateway. To restrict those writes to the namespaces that hold your Gateways, set `rbac.gatewayNamespaces` in the controller Helm chart.

```yaml
rbac:
  gatewayNamespaces:
  - gateway-system
  - team-a
```

The chart then creates a RoleBinding in each listed namespace, instead of the single ClusterRoleBinding that it creates otherwise. Each RoleBinding grants the controller’s service account the `agentgateway-<controller-namespace>-deployer` ClusterRole, where `<controller-namespace>` is the namespace that you install the controller in. The chart creates no Role, so audit the ClusterRole to see the permissions and the RoleBindings to see where they apply.

That ClusterRole grants `create`, `delete`, `patch`, and `update` on the objects that the controller provisions for a Gateway, which are ConfigMaps, Secrets, Services, ServiceAccounts, Deployments, DaemonSets, HorizontalPodAutoscalers, and PodDisruptionBudgets. It also grants `create` and `patch` on Events. The cluster-wide role keeps read access to those objects.

Review the following constraints before you set the field.

| Constraint                                            | Detail                                                                                                                                                                                           |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Only listed namespaces can hold a Gateway             | The controller cannot provision a Gateway in a namespace that the list omits.                                                                                                                    |
| The namespaces must already exist                     | The chart does not create them.                                                                                                                                                                  |
| The default is an empty `rbac.gatewayNamespaces` list | An empty list keeps the cluster-wide write access, so an upgrade does not change permissions on its own.                                                                                         |
| Events are scoped too                                 | The controller publishes a warning Event on a Gateway when a proxy rejects its xDS configuration. After you set the field, the controller can create those Events in the listed namespaces only. |
| Cluster-scoped access is unaffected                   | Cluster-wide read permissions, and writes to cluster-scoped resources such as GatewayClass and status subresources, do not change.                                                               |

## Chart-created RBAC resources

By default, the controller Helm chart creates the ClusterRoles, Role, ClusterRoleBindings, and RoleBindings that the controller needs. If your cluster manages role-based access control (RBAC) resources outside of Helm, set `rbac.create` to `false`. The chart then creates none of these resources.

```yaml
rbac:
  create: false
```

Before you install with this setting, create the roles and bindings yourself. To get the rules that the chart would create, render its RBAC templates with `rbac.create` left at its default value.

```sh
helm template agentgateway oci://cr.agentgateway.dev/charts/agentgateway \
  --version v1.8.1 \
  --namespace agentgateway-system \
  --show-only templates/role.yaml \
  --show-only templates/serviceaccount.yaml
```

The output has the `agentgateway-<controller-namespace>` and `agentgateway-<controller-namespace>-deployer` ClusterRoles, the `agentgateway-<controller-namespace>-local` Role, and a binding for each to the controller’s service account.

Review the following constraints before you set the field.

| Constraint                                 | Detail                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The service account is separate            | `serviceAccount.create` still controls whether the chart creates the controller’s ServiceAccount.                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Bindings also need `serviceAccount.create` | The chart creates the ClusterRoleBindings and RoleBindings only when both `rbac.create` and `serviceAccount.create` are `true`. If you set `serviceAccount.create` to `false` to use an existing service account, the chart still creates the roles but no bindings, so bind the roles to that account yourself.                                                                                                                                                                                                                |
| `rbac.gatewayNamespaces` has no effect     | With `rbac.create` set to `false`, the chart creates no RoleBindings in the namespaces that `rbac.gatewayNamespaces` lists.                                                                                                                                                                                                                                                                                                                                                                                                     |
| ClusterTrustBundle read access             | If the cluster serves the ClusterTrustBundle API, the controller needs `get`, `list`, and `watch` on `clustertrustbundles` in the `certificates.k8s.io` API group. The rendered ClusterRole already includes this rule, and Kubernetes also grants it to all service accounts through the default `system:cluster-trust-bundle-discovery` ClusterRoleBinding. If you write your own roles and your cluster removes that default binding, add the rule to the controller’s ClusterRole, or the controller does not become ready. |

For the full list of chart values, see the [Helm reference](/broken/pages/4427785fa8699645cc71b28965df48e194cf2904).

[Sample app](sample-app.md)[TLS encryption](tls-encryption.md)
