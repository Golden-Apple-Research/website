# Customization options

Learn about available customization options for your agentgateway proxy.

In the standalone agentgateway deployment, you can manage <a href="https://agentgateway.dev/docs/standalone/latest/documentation/configuration/overview/" target="_blank">configuration</a> via a YAML or JSON file. The configuration features of agentgateway are captured in the <a href="https://github.com/agentgateway/agentgateway/tree/main/schema" target="_blank">schema of the agentgateway codebase</a>.

Unlike in the standalone agentgateway deployment, you do not configure these features in a raw configuration file when running agentgateway on Kubernetes. Instead, you configure them in a Kubernetes Gateway API-native way by using an AgentgatewayParameters resource.

The following options can be used to provide custom agentgateway proxy configuration in the AgentgatewayParameters resource.

* [Built-in config options (recommended)](customization-options.md#built-in)
* [Overlays (strategic merge patch)](customization-options.md#overlays)
* [Raw upstream config](customization-options.md#raw-config)

To see a setup example for each option, see [Customize the gateway](customize-the-gateway.md). For common customization examples, see [Example configs](example-configs.md).

## Built-in customization (recommended)

The AgentgatewayParameters resource comes with built-in customization options that you can use to change certain aspects of your agentgateway proxy, such as the image that you use, logging configuration, resource limits and requests, environment variables, or the Kubernetes workload kind that runs the proxy. These built-in config options are automatically validated when you create the agentgateway proxy from your AgentgatewayParameters resource.

Review the built-in configurations that are provided via the [AgentgatewayParameters](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#agentgatewayparameters) resource.

| Built-in customization | Description                                                                                                                                                                                            |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `env`                  | Add custom environment variables to your agentgateway proxy deployment. To remove a default environment variable, set its value to `null`.                                                             |
| `image`                | Provide a custom image for the agentgateway proxy. This setting is useful if you deploy your proxy in an airgapped environment.                                                                        |
| `logging`              | Change the log level and format of the agentgateway proxy logs.                                                                                                                                        |
| `resources`            | Set resource limits and requests. For more information, see the <a href="https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/" target="_blank">Kubernetes documentation</a>. |
| `workload`             | Select the Kubernetes workload kind for the managed Gateway data plane.                                                                                                                                |

{% hint style="info" %}
Because the built-in customization options are provided by the agentgateway API, they are considered stable and do not change between upgrades. Use the built-in customization options where possible. To change configuration that is not exposed via the built-in options, use [overlays](customization-options.md#overlays) instead, or [add raw upstream agentgateway configuration](customization-options.md#raw-config) to your proxies.
{% endhint %}

To find common configuration examples, [Example configs](example-configs.md).

## Overlays

For advanced customization of the Kubernetes resources that the agentgateway control plane generates, such as Deployments, Services, and ServiceAccounts, you can configure overlays in the AgentgatewayParameters resource. Overlays use <a href="https://github.com/kubernetes/community/blob/main/contributors/devel/sig-api-machinery/strategic-merge-patch.md" target="_blank">Kubernetes strategic merge patch (SMP)</a> semantics to modify the generated resources after they are rendered. For additional examples, see the <a href="https://kubernetes.io/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/#use-a-strategic-merge-patch-to-update-a-deployment" target="_blank">kubectl patch documentation</a>.

Review the following table for the resource types that you can overlay in the AgentgatewayParameters spec.

| Field                     | Resource Type                 | Description                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `deployment`              | Deployment                    | The agentgateway proxy deployment. Common use cases include adding image pull secrets to pull images from private registries, removing default security contexts, configuring node selectors, affinities, and tolerations, adding custom labels and annotations, or mounting custom ConfigMaps or Secrets as volumes. Use this overlay only when `workload.kind` is unset or set to `Deployment`. |
| `daemonSet`               | DaemonSet                     | The agentgateway proxy DaemonSet. Common use cases include configuring DaemonSet update strategy, node selectors, affinities, and tolerations. Use this overlay only when `workload.kind` is set to `DaemonSet`.                                                                                                                                                                                  |
| `service`                 | Service                       | The service that exposes the agentgateway proxy. A common use case is configuring cloud provider-specific service annotations.                                                                                                                                                                                                                                                                    |
| `serviceAccount`          | ServiceAccount                | The service account for the proxy pods                                                                                                                                                                                                                                                                                                                                                            |
| `horizontalPodAutoscaler` | HorizontalPodAutoscaler (HPA) | Unlike Deployment, Service, and ServiceAccount, HPA are created **only** when an overlay is specified. HPA overlays are valid only for Deployment workloads.                                                                                                                                                                                                                                      |
| `podDisruptionBudget`     | PodDisruptionBudget (PDB)     | Unlike Deployment, Service, and ServiceAccount, PDBs are created **only** when an overlay is specified.                                                                                                                                                                                                                                                                                           |

### Deployment and DaemonSet workloads

Managed Gateways use a Deployment by default. To run a Gateway proxy as a DaemonSet, set `spec.workload.kind` to `DaemonSet` in the AgentgatewayParameters resource that is resolved for the Gateway. DaemonSet mode preserves the same Gateway API, service, listener, route, policy, and xDS behavior, but deploys proxy pods as a DaemonSet instead of a Deployment, resulting in exactly one proxy pod per schedulable node.

Use the overlay that matches the selected workload kind: `deployment` for Deployment workloads and `daemonSet` for DaemonSet workloads. When changing workload kinds, move any reusable pod template customizations to the matching overlay and remove fields that apply only to the previous kind, such as `spec.replicas` for Deployments. HPA overlays are rejected for DaemonSet workloads.

### How overlays work

Overlays are applied **after** the agentgateway control plane renders the base Kubernetes resources. The control plane runs through the following steps:

1. The control plane reads built-in customization options from the AgentgatewayParameters resource, such as `image`, `logging`, and `resources`.
2. The control plane generates the base resources for the agentgateway proxy, including the selected workload kind, Service, and ServiceAccount.
3. The control plane applies any overlays that you specified in the AgentgatewayParameters resource.
4. The control plane creates or updates the resources in the cluster.

{% hint style="warning" %}
Unlike the built-in customization options, overlays are **not validated** by the agentgateway control plane when you create the Gateway. Instead, the resulting resources, such as the Deployment or DaemonSet, are validated by Kubernetes when the resources are created or updated.

Keep in mind that the overlay API is **not stable** and might change between Kubernetes versions, which can lead to breaking changes or unexpected behaviors. Make sure to test your overlay configurations thoroughly after each upgrade and use these configurations only if the customization cannot be achieved with the built-in option.
{% endhint %}

### Remove or replace config

You can use overlays to also remove configuration from your resources, such as the pod security context when working in OpenShift environments. To remove configuration, the strategic merge patch allows the following methods:

**Set field value to null**

Set a field to a `null` value. This option is best for removing scalar values and simple objects.

The following example snippet sets the `securityContext` field in the container template to `null`. Note that you must use the `kubectl apply --server-side` command to apply the change and set the field to `null`. If you do not use the `--server-side` option, the `null` value is silently dropped when you apply the AgentgatewayParameters resource.

```yaml

spec:
  deployment:
    spec:
      template:
        spec:
          containers:
            - name: agentgateway
              # Removes the securityContext entirely
              securityContext: null
```

**Remove an entire field**

To remove an entire field, use the `$patch: delete` method instead.

The following example snippets removes the `securityContext` field from the deployment template.

```yaml

spec:
  deployment:
    spec:
      template:
        spec:
          # Removes the pod-level securityContext
          securityContext:
            $patch: delete
```

To replace a list, `$patch: delete` must be added as a separate list item as shown in the following snippet:

```yaml

spec:
  deployment:
    spec:
      template:
        spec:
          volumes:
            - $patch: replace
            - name: custom-config
              configMap:
                name: my-custom-config
```

## Raw config

For configuration that is not exposed via the AgentgatewayParameters’s built-in or overlay configuration options, or if you prefer to pass in raw upstream configuration, such as to migrate more easily from the agentgateway standalone binary to agentgateway on Kubernetes, you can use the `rawConfig` option in the AgentgatewayParameters resource.

To find the raw configuration that you want to apply, review <a href="https://agentgateway.dev/docs/standalone/latest/documentation/configuration/" target="_blank">Configuration</a> in the standalone agentgateway binary docs.

{% hint style="warning" %}
Raw configuration is not validated when you apply it. The proxy reads the raw configuration at startup, so a change rolls out new proxy pods. If the configuration is malformatted or has unsupported fields or values, the new pods fail to start and restart in a loop. The pods that were already running keep serving traffic with the previous configuration. The Gateway still reports `Programmed`, so the misconfiguration is easy to miss. However, any old pod that restarts, such as when a node is drained, also fails to start. When no pod is left running, the Gateway serves no traffic. Fix the configuration before an old pod restarts.
{% endhint %}

To find the error, check the rollout and read the logs of a pod that fails to start. Do not rely on `kubectl logs deploy/agentgateway-proxy`, which picks a running pod. The running pods have no error to show.

```sh
kubectl rollout status deploy/agentgateway-proxy -n agentgateway-system --timeout=60s
kubectl get pods -n agentgateway-system
kubectl logs -n agentgateway-system <pod-in-CrashLoopBackOff> --previous
```

Example output for a custom CEL function that calls itself:

```
Error: invalid config.customFunctions: variable: custom CEL function recursion is not supported: recurse
```

To recover, fix or remove the raw configuration in the AgentgatewayParameters resource. The rollout then completes. For the rules that `config.customFunctions` definitions must follow, see <a href="https://agentgateway.dev/docs/standalone/latest/reference/cel/custom-functions/" target="_blank">Custom CEL functions</a> in the standalone agentgateway docs.

For a setup example, see [Customize the gateway](customize-the-gateway.md#rawconfig).

## Configuration priority and precedence

You can attach an AgentgatewayParameters resource to either a GatewayClass that is shared by all Gateways that use that class, or to an individual Gateway. When the resource is applied to both, they are processed in the following order:

1. **Built-in configuration in the GatewayClass is applied first** - This includes settings, such as `image`, `logging`, `resources`, and `env`.
2. **Built-in configuration in the Gateway overrides GatewayClass settings** - If conflicting built-in configuration is specified on the Gateway, the GatewayClass configuration is overridden.
3. **Overlay configuration in GatewayClass** - After all built-in configuration is processed, overlay configuration that is defined on the GatewayClass is applied and might modify the rendered resources.
4. **Overlay configuration in Gateway overrides GatewayClass settings** - If conflicting overlay configuration is specified on the Gateway, the configuration in the GatewayClass is overridden by using strategic merge patch semantics. Consider the following examples:
   * For scalar values, such as `replicas`, the Gateway configuration takes precedence.
   * For maps, such as `labels`, the label keys are merged. If both the Gateway and GatewayClass specify the same label key, the label key on the Gateway takes precedence.

The selected workload kind follows the same precedence. A GatewayClass-level AgentgatewayParameters resource can set `workload.kind: DaemonSet` as the default for all Gateways in the class. A Gateway-level AgentgatewayParameters resource that is referenced by `spec.infrastructure.parametersRef` can override that setting for one Gateway. If neither level sets `workload.kind`, the control plane creates a Deployment.

**Example:**

Consider the following GatewayClass configuration:

```yaml

spec:
  deployment:
    spec:
      replicas: 3
      template:
        spec:
          containers:
            - name: agentgateway
              resources:
                limits:
                  memory: 512Mi
```

Consider the following Gateway configuration:

```yaml

spec:
  deployment:
    spec:
      replicas: 5
      template:
        spec:
          containers:
            - name: agentgateway
              resources:
                limits:
                  cpu: 500m
```

The resulting configuration merges both configurations as follows:

* `replicas: 5` - Gateway configuration takes precedence
* `memory: 512Mi` - GatewayClass setting is preserved
* `cpu: 500m` - Gateway setting is added

[Customize the gateway](customize-the-gateway.md)
