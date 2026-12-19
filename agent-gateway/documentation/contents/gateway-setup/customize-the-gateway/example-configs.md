# Example configs

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Review example configurations for different agentgateway deployment scenarios.

Review common proxy customizations that you might want to apply in your environment. For steps on how to apply these configurations, see [Customize the gateway](customize-the-gateway.md).

## Built-in customization

Use built-in customization options to automatically validate your changes when you create the agentgateway proxy in your cluster.

To learn more, see [Built-in customization](customization-options.md#built-in).

### Add environment variables

Add custom environment variables to the agentgateway container. To set a default environment variable to an empty value, set `value: ""` as shown for the `RUST_BACKTRACE` environment variable.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  env:
    - name: MY_CUSTOM_VAR
      value: "my-value"
    - name: CONNECTION_MIN_TERMINATION_DEADLINE
      value: "500s"
    # Set a default env variable to null
    - name: RUST_BACKTRACE
      value: ""
EOF
```

### Custom image

Use the `image` config to specify a custom container image, such as in airgapped environments.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  image:
    registry: my-registry.io
    repository: my-org/agentgateway
    tag: v2.0.0
    pullPolicy: Always
EOF
```

You can also pin to a specific digest for immutable deployments:

```yaml
spec:
  image:
    registry: my-registry.io
    repository: my-org/agentgateway
    digest: sha256:abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890
```

### Change logging format

Change the logging format from `text` to `json`.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  logging:
    format: json
EOF
```

### Resource requests and limits

Configure CPU and memory requests and limits for the agentgateway container.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  resources:
    requests:
      cpu: 100m
      memory: 128Mi
    limits:
      cpu: 500m
      memory: 512Mi
EOF
```

### Run as a DaemonSet

Run the managed gateway proxy as a DaemonSet instead of the default Deployment. DaemonSet mode creates one agentgateway pod on each schedulable matching node. Use the `daemonSet` overlay for DaemonSet-specific settings such as update strategy, node selectors, affinities, and tolerations.

{% hint style="warning" %}
The `deployment` and `horizontalPodAutoscaler` overlays are not valid for DaemonSet workloads. When changing workload kinds, move applicable pod template customizations to the matching overlay and remove fields that apply only to the previous kind, such as `spec.replicas` for Deployments.
{% endhint %}

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-daemonset
  namespace: agentgateway-system
spec:
  workload:
    kind: DaemonSet
  daemonSet:
    spec:
      updateStrategy:
        type: RollingUpdate
      template:
        spec:
          tolerations:
            - operator: Exists
EOF
```

Attach the AgentgatewayParameters resource to a Gateway to apply the DaemonSet workload mode to that Gateway.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: agentgateway-daemonset
  namespace: agentgateway-system
spec:
  gatewayClassName: agentgateway
  infrastructure:
    parametersRef:
      group: agentgateway.dev
      kind: AgentgatewayParameters
      name: agentgateway-daemonset
  listeners:
    - name: http
      port: 80
      protocol: HTTP
      allowedRoutes:
        namespaces:
          from: All
EOF
```

## Overlays

To learn more about overlays, see [Overlays](customization-options.md#overlays).

### Change deployment replicas

Set a specific number of replicas for the agentgateway deployment.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      replicas: 3
EOF
```

### Image pull secrets

Add image pull secrets to pull container images from private registries.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          imagePullSecrets:
            - name: my-registry-secret
EOF
```

### Remove security context for OpenShift

OpenShift manages security contexts through Security Context Constraints (SCCs). Remove the default security context to allow OpenShift to assign appropriate values. Use `$patch: delete` to remove security contexts, or set the field to `null` to set the security context to a null value.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          # Delete pod-level securityContext using $patch: delete (works with any apply mode)
          securityContext:
            $patch: delete
          containers:
            - name: agentgateway
              # Delete container-level securityContext using null (requires server-side apply)
              securityContext: null
EOF
```

### Custom pod security context

Configure custom security settings for the pod and containers.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          securityContext:
            runAsUser: 1000
            runAsGroup: 2000
            fsGroup: 3000
EOF
```

### Pod and node affinity

Configure node selectors, affinities, tolerations, and topology spread constraints to control where agentgateway proxy pods are scheduled.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          nodeSelector:
            node-type: agent
            zone: us-west-1a
          affinity:
            nodeAffinity:
              requiredDuringSchedulingIgnoredDuringExecution:
                nodeSelectorTerms:
                  - matchExpressions:
                      - key: kubernetes.io/arch
                        operator: In
                        values:
                          - amd64
                          - arm64
          tolerations:
            - key: dedicated
              operator: Equal
              value: agent-gateway
              effect: NoSchedule
          topologySpreadConstraints:
            - maxSkew: 1
              topologyKey: kubernetes.io/hostname
              whenUnsatisfiable: DoNotSchedule
              labelSelector:
                matchLabels:
                  app: agentgateway
EOF
```

### HorizontalPodAutoscaler (HPA)

Configure automatic scaling based on CPU utilization. The HPA resource is created only when you specify this overlay.

{% hint style="warning" %}
The `horizontalPodAutoscaler` overlay is valid only for Deployment workloads. Do not use this overlay with `workload.kind: DaemonSet`.
{% endhint %}

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  horizontalPodAutoscaler:
    metadata:
      labels:
        app.kubernetes.io/name: agentgateway-config
    spec:
      minReplicas: 2
      maxReplicas: 10
      metrics:
        - type: Resource
          resource:
            name: cpu
            target:
              type: Utilization
              averageUtilization: 80
EOF
```

### PodDisruptionBudget (PDB)

Configure a Pod Disruption Budget to ensure that at least one instance of your agentgateway proxy is up an running at any given time during voluntary disruptions, such as upgrades. The PDB resource is only created when you specify this overlay.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  podDisruptionBudget:
    metadata:
      labels:
        app.kubernetes.io/name: agentgateway-config
    spec:
      minAvailable: 1
EOF
```

### Custom ConfigMap as volume

Mount a custom ConfigMap to the `agentgateway` container that runs inside your agentgateway proxy pod. This example replaces the default volumes with a custom config.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          volumes:
            - name: custom-config
              configMap:
                name: my-custom-config
          containers:
            - name: agentgateway
              volumeMounts:
                - name: custom-config
                  mountPath: /etc/custom-config
                  readOnly: true
EOF
```

### Replace all volumes

Use `$patch: replace` to completely replace a list of volumes instead of merging. Note that the `$patch` directive must be on its own list item.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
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
EOF
```

{% hint style="warning" %}
**Important:** Place `$patch: replace` as a separate list item before your actual items. If you include it in the same item as your config, you might end up with an empty list.
{% endhint %}

### Custom labels and annotations

Add custom labels and annotations to deployments, pods, and services.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    metadata:
      labels:
        environment: production
        team: platform
      annotations:
        description: "Production agentgateway proxy"
    spec:
      template:
        metadata:
          labels:
            environment: production
          annotations:
            prometheus.io/scrape: "true"
            prometheus.io/port: "15020"
  service:
    metadata:
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-type: "nlb"
EOF
```

### Custom service ports

Replace the default service ports with custom port configurations.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  service:
    spec:
      ports:
        - $patch: replace
        - name: http
          port: 80
          targetPort: 8080
          protocol: TCP
        - name: https
          port: 443
          targetPort: 8443
          protocol: TCP
EOF
```

### Shutdown config

Configure graceful shutdown timeouts using the `shutdown` config.

During the `min` window, the proxy keeps accepting new connections and asks clients on existing connections to close them after the current request. After `min`, the proxy closes the listener, refuses new connections, and lets existing connections finish until all tracked connections close or `max` passes.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  shutdown:
    min: 15
    max: 120
EOF
```

| Field               | Description                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `spec.shutdown.min` | Time, in seconds, that the proxy keeps accepting new connections after it receives SIGTERM. Defaults to `10`.                                                                                                                                                                                                                                                                                                                 |
| `spec.shutdown.max` | Sets the `terminationGracePeriodSeconds` of the proxy pod. Defaults to `60`. The proxy’s total drain window is this value minus 5 seconds, or minus 1 second when the value is `10` or less, so that the proxy closes any remaining connections before Kubernetes stops the pod. For example, `max: 120` gives a drain window of 115 seconds. If `min` is longer than the drain window, the proxy shortens `min` to match it. |

### Internal-only ClusterIP service

By default, the service that is generated for a Gateway is of type `LoadBalancer`. Depending on your load balancer implementation, each generated service can consume an external IP address from the address pool of your cluster. When you create several Gateways across namespaces, you might exhaust that pool even though you do not need to expose every Gateway outside of the cluster.

To keep a Gateway reachable only from inside the cluster, set the service type to `ClusterIP`. No external IP address is allocated, and the Gateway is still managed by the agentgateway controller.

1.  Create an AgentgatewayParameters resource that sets the service type to `ClusterIP`.

    ```yaml
    kubectl apply --server-side -f- <<'EOF'
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayParameters
    metadata:
      name: internal-gateway
      namespace: agentgateway-system
    spec:
      service:
        spec:
          type: ClusterIP
    EOF
    ```
2.  Reference the AgentgatewayParameters resource from your Gateway in the `spec.infrastructure.parametersRef` field.

    ```yaml
    kubectl apply --server-side -f- <<'EOF'
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      infrastructure:
        parametersRef:
          name: internal-gateway
          group: agentgateway.dev
          kind: AgentgatewayParameters
      listeners:
        - name: http
          port: 80
          protocol: HTTP
    EOF
    ```
3.  Verify that the generated service is of type `ClusterIP` and that no external IP address is assigned.

    ```sh
    kubectl get svc agentgateway-proxy -n agentgateway-system
    ```

    Example output:

    ```txt
    NAME                 TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
    agentgateway-proxy   ClusterIP   172.xx.xxx.xx   <none>        80/TCP    10s
    ```

    To reach a `ClusterIP` gateway, send requests from a pod in the cluster to `agentgateway-proxy.agentgateway-system.svc.cluster.local`, or use `kubectl port-forward` for local testing.

#### Request a cluster-only address on the Gateway

Instead of the AgentgatewayParameters resource, you can use the Gateway API `routability` field to ask for an address that is reachable only from inside the cluster. The controller generates a `ClusterIP` service for the Gateway. Because `routability` is part of the Gateway API instead of an agentgateway resource, the same Gateway can work with other implementations that support this extended feature.

{% hint style="info" %}
The `routability` field requires the experimental channel of Gateway API version 1.7 or later. For the install command, see [Experimental features in Gateway API](/broken/pages/b51e5c53020c6a74d0ecbf0fa89e98a9124ac8bb#experimental-features).
{% endhint %}

1.  Create a Gateway with an address that has `Cluster` routability.

    ```yaml
    kubectl apply --server-side -f- <<'EOF'
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: internal-gateway
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      addresses:
      - type: IPAddress
        routability: Cluster
      listeners:
        - name: http
          port: 80
          protocol: HTTP
    EOF
    ```
2.  Verify that the generated service is of type `ClusterIP`.

    ```sh
    kubectl get svc internal-gateway -n agentgateway-system
    ```

    Example output:

    ```txt
    NAME               TYPE        CLUSTER-IP    EXTERNAL-IP   PORT(S)   AGE
    internal-gateway   ClusterIP   10.96.41.63   <none>        80/TCP    6s
    ```

To request a specific cluster IP address, set the `value` field of the address to an IP address in your service CIDR. Keep in mind the following rules:

* The `Cluster` value is the only routability that agentgateway supports. Any other value sets the `Accepted` condition of the Gateway to `False` with the `UnsupportedAddress` reason.
* You cannot mix `Cluster` addresses with addresses that have a different routability.
* A Gateway can have only one address. Otherwise, the `Accepted` condition is `False` with the `InvalidParameters` reason.

To remove the example Gateway, delete it. The controller also deletes the generated service.

```sh
kubectl delete gateway internal-gateway -n agentgateway-system
```

Example output:

```txt
gateway.gateway.networking.k8s.io "internal-gateway" deleted
```

### Static IP for LoadBalancer

Assign a static IP address to the LoadBalancer service.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  service:
    spec:
      loadBalancerIP: 203.0.113.10
EOF
```

### GKE-specific service annotations

Configure GKE-specific features like Regional Backend Services (RBS) and static IPs using service annotations.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  service:
    metadata:
      annotations:
        # Enable Regional Backend Services for better load balancing
        cloud.google.com/l4-rbs: "enabled"
        # Use pre-reserved static IPs
        networking.gke.io/load-balancer-ip-addresses: "my-v4-ip,my-v6-ip"
        # Specify the subnet for internal load balancers
        networking.gke.io/load-balancer-subnet: "my-subnet"
EOF
```

### AWS EKS load balancer annotations

Configure AWS-specific load balancer features using service annotations.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  service:
    metadata:
      annotations:
        # Use Network Load Balancer instead of Classic
        service.beta.kubernetes.io/aws-load-balancer-type: "nlb"
        # Make it internal (no public IP)
        service.beta.kubernetes.io/aws-load-balancer-internal: "true"
        # Enable cross-zone load balancing
        service.beta.kubernetes.io/aws-load-balancer-cross-zone-load-balancing-enabled: "true"
        # Specify subnets
        service.beta.kubernetes.io/aws-load-balancer-subnets: "subnet-abc123,subnet-def456"
EOF
```

### Azure AKS load balancer annotations

Configure Azure-specific load balancer features using service annotations.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  service:
    metadata:
      annotations:
        # Make it internal
        service.beta.kubernetes.io/azure-load-balancer-internal: "true"
        # Specify resource group for the load balancer
        service.beta.kubernetes.io/azure-load-balancer-resource-group: "my-resource-group"
EOF
```

### Add init containers

Add init containers that run before the main agentgateway container starts.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          initContainers:
            - name: wait-for-config
              image: busybox:1.38.0
              command: ['sh', '-c', 'until [ -f /config/ready ]; do sleep 1; done']
              volumeMounts:
                - name: config-volume
                  mountPath: /config
EOF
```

### Add sidecar containers

Add sidecar containers alongside the main agentgateway container.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  deployment:
    spec:
      template:
        spec:
          containers:
            - name: agentgateway
              # This merges with the existing agentgateway container
            - name: log-shipper
              image: fluent/fluent-bit:latest
              volumeMounts:
                - name: logs
                  mountPath: /var/log/agentgateway
EOF
```

### ServiceAccount annotations for IAM

Add annotations to the ServiceAccount for a cloud provider IAM integration, such as AWS IRSA or GKE Workload Identity.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  serviceAccount:
    metadata:
      annotations:
        # AWS IRSA
        eks.amazonaws.com/role-arn: "arn:aws:iam::123456789012:role/agentgateway-role"
        # Or GKE Workload Identity
        # iam.gke.io/gcp-service-account: "[email protected]"
EOF
```

## Custom xDS request headers

The proxy reads its configuration from the control plane over xDS. To attach operator-defined headers to those outbound xDS requests, set one or more `XDS_HEADER_*` environment variables on the proxy. Use them when something between the proxy and the control plane routes on a header, such as a revision selector or a tenant identifier.

Agentgateway derives the header name from the part of the variable name after the `XDS_HEADER_` prefix, lowercased, with each underscore replaced by a hyphen. For example, `XDS_HEADER_X_ISTIO_REVISION` sends the `x-istio-revision` header.

```yaml
kubectl apply --server-side -f- <<'EOF'
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayParameters
metadata:
  name: agentgateway-config
  namespace: agentgateway-system
spec:
  env:
    - name: XDS_HEADER_X_ISTIO_REVISION
      value: "canary"
    - name: XDS_HEADER_X_TENANT
      value: "team-a"
EOF
```

Agentgateway validates the headers when the proxy starts. A variable whose name or value cannot form a valid HTTP header stops startup with an error, rather than being dropped silently.

## Istio CA address defaults

When Istio integration is enabled, you can omit `spec.istio.caAddress` to let the control plane choose the Istio certificate authority (CA) endpoint. The control plane first uses the controller-wide `istio.caAddress` setting. If that setting is empty, the default revision uses `https://istiod.<istio namespace>.svc:15012`. A non-default `istio.revision` value changes the service name to `istiod-<revision>`.

For example, if `istio.revision` is `1-30` and the Istio namespace is omitted, the gateway uses `https://istiod-1-30.istio-system.svc:15012`. Set `spec.istio.caAddress` only when the gateway must use a different CA service name, namespace, scheme, or port.

## Cap the DNS cache time

The proxy uses DNS to resolve backend hostnames, such as the host of a static AgentgatewayBackend, an LLM provider, or a Dynamic Forward Proxy destination. Kubernetes Services do not use DNS, because the proxy gets their endpoints from the control plane. Each resolved address stays in a cache until the time to live (TTL) of the DNS record expires, but for at least 5 seconds. If the addresses behind a hostname change before the advertised TTL expires, requests go to old addresses until the next lookup. To refresh addresses sooner, set a maximum TTL with `config.dns.maxTtl`.

`config.dns.maxTtl` has no dedicated field. Set it in the `rawConfig` section of an AgentgatewayParameters resource.

1.  Check whether the Gateway already references an AgentgatewayParameters resource.

    ```sh
    kubectl get gateway agentgateway-proxy -n agentgateway-system -o jsonpath='{.spec.infrastructure.parametersRef}'
    ```

    If the command returns a reference, do not create a new resource, because the patch in step 3 replaces the reference. Instead, add `config.dns.maxTtl` to the `rawConfig` section of the referenced resource, and continue with step 4. If the command returns no output, continue with step 2.
2.  Create an AgentgatewayParameters resource that caps the DNS cache time at 30 seconds. The Gateway’s `rawConfig` replaces the entire `rawConfig` of the GatewayClass. The two are not merged.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayParameters
    metadata:
      name: dns-max-ttl
      namespace: agentgateway-system
    spec:
      rawConfig:
        config:
          dns:
            maxTtl: 30s
    EOF
    ```

    | Setting                            | Description                                                                                                                                                                                                                                                                                                                                                      |
    | ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `spec.rawConfig.config.dns.maxTtl` | The maximum time to keep a resolved address in the cache, regardless of the record’s TTL. Use a duration with a unit, such as `30s` or `1m`. Set `0s` to turn off the cache, so that the proxy resolves the hostname each time that it needs an address. A value lower than 5 seconds also overrides the 5-second minimum. By default, the record’s TTL applies. |
3.  Reference the AgentgatewayParameters resource from the Gateway.

    ```sh
    kubectl patch gateway agentgateway-proxy -n agentgateway-system --type merge \
      -p '{"spec":{"infrastructure":{"parametersRef":{"group":"agentgateway.dev","kind":"AgentgatewayParameters","name":"dns-max-ttl"}}}}'
    ```
4.  Wait for the new proxy pods. A `rawConfig` change restarts the proxy.

    ```sh
    kubectl rollout status deployment/agentgateway-proxy -n agentgateway-system
    ```
5.  Verify the setting in the proxy configuration.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000 & PF_PID=$!
    sleep 2
    curl -s localhost:15000/config_dump | jq '.config.dns.maxTtl'
    kill $PF_PID
    ```

    Example output:

    ```console
    "30s"
    ```
6.  Optional: Remove the reference from the Gateway, and delete the AgentgatewayParameters resource. The proxy restarts with the default DNS cache time. If you added the setting to an existing resource in step 1, remove the setting from that resource instead.

    ```sh
    kubectl patch gateway agentgateway-proxy -n agentgateway-system --type json \
      -p '[{"op":"remove","path":"/spec/infrastructure/parametersRef"}]'
    kubectl delete AgentgatewayParameters dns-max-ttl -n agentgateway-system
    ```

[Customize the gateway](customize-the-gateway.md)[Callout proxy](callout-proxy.md)
