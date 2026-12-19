# Load balancing

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Distribute requests across multiple LLM providers automatically (Power of Two Choices, P2C).

Distribute requests across multiple LLM providers automatically (also known as Power of Two Choices, or P2C).

{% hint style="info" %}
**Model-centric alternative**: To split traffic across models by weight, you can also use the `AgentgatewayModel` API with `virtualModel.weighted`. For more information, see [Virtual models](models/virtual-models.md).
{% endhint %}

## About load balancing

Load balancing distributes incoming requests across multiple backend LLM providers to optimize performance, cost, and availability. agentgateway uses an intelligent **Power of Two Choices (P2C)** algorithm with health-aware scoring to automatically select the best available provider for each request.

Unlike simple strategies like round-robin or random selection, the P2C algorithm makes smarter routing decisions by:

1. **Selecting two random providers** from the available pool (the same provider can be selected twice, preventing starvation of the lowest-scored endpoint)
2. **Scoring each provider** based on health, latency, and pending requests
3. **Routing to the provider with the better score**

This approach provides superior performance compared to named strategies found in other AI gateways (such as “least-busy,” “least-latency,” or “cost-based” routing) without requiring you to manually select a strategy.

### How P2C load balancing works

The load balancing algorithm uses several factors to score each provider:

* **Health score (EWMA)**: An exponentially-weighted moving average that tracks success rate. Each successful request records 1.0, each failure records 0.0. Recent results weigh more heavily (α = 0.3). Providers with recent failures receive lower scores.
* **Request latency (EWMA)**: Tracks average response time in seconds using the same EWMA calculation. Only successful requests contribute to latency tracking—failures are not measured to avoid skewing results with fast error responses.
* **Pending requests**: Accounts for the number of active in-flight requests to avoid overloading busy providers. Each pending request adds a 10% penalty to the latency component.
* **Eviction**: Temporarily removes providers that consistently fail or return rate limit errors, moving them to a rejected state until they can be retried.

The final score for each provider is calculated as:

```
score = health / (1 + latency_penalty)
where latency_penalty = request_latency * (1 + pending_requests * 0.1)
```

This scoring mechanism automatically adapts to changing conditions, routing traffic away from slow or failing providers without manual intervention.

### Load balancing within priority groups

When you configure multiple [priority groups](model-failover.md) (for failover or traffic splitting), load balancing applies **within each priority group**. The gateway:

1. Selects the highest-priority group with available providers
2. Uses P2C algorithm to choose the best provider within that group
3. Falls back to the next priority group if all providers in the current group are unavailable

This combines the benefits of automatic intelligent load balancing with explicit priority-based failover control.

## Load balancing across Pod replicas

When you register an LLM provider backend that points at an in-cluster Kubernetes Service with multiple Pod replicas behind it, the load balancing behavior depends on how the backend is configured.

{% hint style="info" %}
This section covers the `host` and `port` fields of an **LLM provider**, not Kubernetes Services in general. When an HTTPRoute routes to a Service directly, the proxy load balances across that Service’s endpoints with P2C, for LLM and non-LLM traffic alike. See [Load balancing](../traffic-management/load-balancing.md).
{% endhint %}

### Using `host`/`port` with a normal ClusterIP Service

When you use the `host` and `port` fields (available on all provider types) to point at a normal Kubernetes Service with a `ClusterIP`, agentgateway resolves the provider to a single target rather than to the Service’s endpoints. Load balancing across Pods is therefore left to kube-proxy and its iptables or IPVS rules, and agentgateway’s P2C scoring does not apply.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
metadata:
  name: my-backend
  namespace: agentgateway-system
spec:
  ai:
    provider:
      openai:
        model: my-model
      host: my-llm-service.my-namespace.svc.cluster.local  # Normal ClusterIP Service
      port: 80
```

### Using `host`/`port` with a headless Service

When you point `host`/`port` at a **headless Service** (`clusterIP: None`) backed by multiple pods, agentgateway re-resolves DNS periodically and can distribute traffic across the resolved Pod IPs. However, this is **not health-aware** — agentgateway does not monitor the health of individual Pod endpoints or evict unhealthy ones in this scenario.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-llm-service
  namespace: my-namespace
spec:
  clusterIP: None  # Headless Service
  selector:
    app: my-llm
  ports:
  - port: 8000
    targetPort: 8000
---
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayBackend
metadata:
  name: my-backend
  namespace: agentgateway-system
spec:
  ai:
    provider:
      openai:
        model: my-model
      host: my-llm-service.my-namespace.svc.cluster.local  # Headless Service
      port: 8000
```

### Using `custom` provider with `backendRef` (Recommended)

For **health-aware P2C load balancing** across individual Pod replicas, use the `custom` provider type with the `backendRef` field. Agentgateway resolves the Service’s `EndpointSlices` directly and applies its P2C load balancing and health scoring across individual Pods, bypassing kube-proxy entirely.

{% hint style="info" %}
The `backendRef` field is only available for the `custom` provider type. Use this approach when you want agentgateway’s health-aware load balancing across replicas of a self-hosted LLM backend. Because `backendRef` is namespace-local, the Service must be in the same namespace as the AgentgatewayBackend resource.
{% endhint %}

1.  Create a Service for your LLM backend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: Service
    metadata:
      name: my-llm-service
      namespace: agentgateway-system
    spec:
      selector:
        app: my-llm
      ports:
      - port: 8000
        targetPort: 8000
        protocol: TCP
    EOF
    ```
2.  Create an AgentgatewayBackend using the `custom` provider type with `backendRef`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: my-backend
      namespace: agentgateway-system
    spec:
      ai:
        provider:
          custom:
            model: my-model
            backendRef:
              name: my-llm-service
              port: 8000
            formats:
            - type: Completions
    EOF
    ```

Agentgateway will automatically discover all Pod endpoints behind the Service and apply its P2C load balancing algorithm with health-aware scoring across them.

To prefer the same Pod endpoint for requests that share a session or user value, configure session affinity. For more information, see [Session affinity on AI backends](../traffic-management/load-balancing.md#session-affinity-ai).

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. Set up [API access to each LLM provider](provider-api-keys.md) that you want to use.

## Load balance across multiple providers

Create a backend with multiple providers in the same priority group to enable load balancing.

1.  Create an AgentgatewayBackend with multiple providers. In this example, requests are load balanced across OpenAI and Anthropic.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: loadbalanced-backend
      namespace: agentgateway-system
    spec:
      ai:
        groups:
          - providers:
              - name: openai-gpt4
                openai:
                  model: gpt-4o
                policies:
                  auth:
                    secretRef:
                      name: openai-secret
              - name: anthropic-claude
                anthropic:
                  model: claude-3-5-sonnet-latest
                policies:
                  auth:
                    secretRef:
                      name: anthropic-secret
    EOF
    ```
2.  Create an HTTPRoute to route traffic to the backend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: loadbalanced-route
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /chat
          backendRefs:
            - name: loadbalanced-backend
              namespace: agentgateway-system
              group: agentgateway.dev
              kind: AgentgatewayBackend
    EOF
    ```
3.  Send multiple requests to observe load balancing behavior.

    You’ll see responses from both providers, with the P2C algorithm automatically selecting the best provider for each request based on current health and performance metrics.

## Traffic splitting for A/B testing

You can use weighted `backendRefs` in HTTPRoute to split traffic for A/B testing or canary deployments. This is useful for comparing model performance or gradually rolling out a new model.

For a complete guide on traffic splitting patterns, see [Traffic splitting](../traffic-management/traffic-splitting.md).

1.  Create separate AgentgatewayBackend resources for the stable and canary models.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: stable-backend
      namespace: agentgateway-system
    spec:
      ai:
        groups:
          - providers:
              - name: stable-model
                openai:
                  model: gpt-4o
                policies:
                  auth:
                    secretRef:
                      name: openai-secret
    ---
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: canary-backend
      namespace: agentgateway-system
    spec:
      ai:
        groups:
          - providers:
              - name: canary-model
                openai:
                  model: gpt-4o-mini
                policies:
                  auth:
                    secretRef:
                      name: openai-secret
    EOF
    ```
2.  Create an HTTPRoute with weighted backend references. This example routes 80% of traffic to the stable model and 20% to the canary model.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: test-route
      namespace: agentgateway-system
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /test
          backendRefs:
            - name: stable-backend
              namespace: agentgateway-system
              group: agentgateway.dev
              kind: AgentgatewayBackend
              weight: 80
            - name: canary-backend
              namespace: agentgateway-system
              group: agentgateway.dev
              kind: AgentgatewayBackend
              weight: 20
    EOF
    ```

    Each backend can contain multiple providers that are load balanced using P2C within that backend, while the HTTPRoute distributes traffic between backends based on the configured weights.

## Known limitations

{% hint style="warning" %}
**Eviction within a single priority group needs a health policy**: Default eviction applies only to an AgentgatewayBackend with more than one priority group. When all providers share one group and no health policy targets the AgentgatewayBackend, providers that return errors receive lower health scores (EWMA) and fewer requests, but are not evicted. Traffic can still reach a provider that fails consistently, at a reduced rate. To evict failing providers, add a health policy with an `eviction` block. For more information, see [Failover](model-failover.md).
{% endhint %}

## Monitoring load balancing

Use [observability features](metrics-and-logs.md) to monitor load balancing behavior:

* **Metrics**: Track request counts and latencies per provider
* **Traces**: View which provider handled each request
* **Health scores**: Monitor provider health and eviction events

The gateway automatically exports OpenTelemetry metrics that include provider selection information, allowing you to verify that load balancing is working as expected.

## Cleanup

You can remove the resources that you created in this guide.

```shell
kubectl delete AgentgatewayBackend loadbalanced-backend -n agentgateway-system
kubectl delete httproute loadbalanced-route -n agentgateway-system
```

## Next steps

* Configure [failover](model-failover.md) with priority groups for high availability
* [Share connection settings](share-connection-settings.md) between a provider in this group and a separate backend, without changing the load balancing behavior
* Set up [cost tracking](cost-controls/llm-cost-tracking.md) to monitor spending across providers
* Use [budget limits](cost-controls/budget-and-spend-limits.md) to control costs per provider or user

[Cost controls](cost-controls/)[Share connection settings](share-connection-settings.md)
