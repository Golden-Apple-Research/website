# Cost dashboard

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

View LLM spend, tokens, and traffic in the built-in UI when running agentgateway on Kubernetes.

The built-in **UI** includes a cost dashboard: the same **LLM > Analytics** page available in standalone mode. It plots spend, tokens, and calls over time, broken down by model, provider, user, group, or user agent. It works in Kubernetes too, but unlike standalone it is not enabled by default. The proxy ships without a request-log database, so the dashboard has nothing to show until you configure one.

## Requirements

Two pieces of configuration power the dashboard:

* A request-log database (`config.database`). The Kubernetes AgentgatewayParameters resource has no typed field for it, so you set it through `rawConfig`, which merges raw agentgateway configuration into the proxy’s config file. Point it at a writable path in the pod, such as the `/tmp` volume.
* A [model cost catalog](model-costs.md) (`spec.modelCatalog`) to price models that the built-in catalog does not cover. The built-in catalog prices common public models without any configuration. Requests to models that no catalog prices still count toward token and call volume, but add no cost.

{% hint style="warning" %}
The `/tmp` path is an ephemeral `emptyDir`, so the request-log history is per-pod and is lost when the pod restarts or scales. For durable history, back `config.database` with a persistent volume, and note that each replica keeps its own local database.
{% endhint %}

## Enable the dashboard

1.  Create (or update) a Gateway-level AgentgatewayParameters resource that enables the database through `rawConfig` and attaches a model catalog. The catalog `configMap` must already exist in the Gateway’s namespace (see [Model costs](model-costs.md)).

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayParameters
    metadata:
      name: cost-dashboard-params
      namespace: agentgateway-system
    spec:
      modelCatalog:
        sources:
          - configMap:
              name: my-model-costs
              key: catalog.json
      rawConfig:
        config:
          database:
            url: "sqlite:////tmp/data.db?mode=rwc"
    EOF
    ```
2.  Attach the AgentgatewayParameters resource to your Gateway with `infrastructure.parametersRef`. `modelCatalog` and `rawConfig` are honored only on a Gateway-level resource.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      infrastructure:
        parametersRef:
          name: cost-dashboard-params
          group: agentgateway.dev
          kind: AgentgatewayParameters
      listeners:
        - name: http
          port: 80
          protocol: HTTP
          allowedRoutes:
            namespaces:
              from: All
    EOF
    ```
3.  Wait for the proxy to roll out with the new configuration.

    ```sh
    kubectl rollout status deployment/agentgateway-proxy -n agentgateway-system
    ```

## Open the dashboard

Every request that flows through the proxy is now recorded and priced. Port-forward the proxy’s UI and open the Analytics page.

1.  Port-forward the UI port.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000
    ```
2.  Open <a href="http://localhost:15000/ui/llm/analytics" target="_blank">http://localhost:15000/ui/llm/analytics</a>. Send some LLM traffic through the gateway, then refresh to see traffic over time with a running tally of cost, tokens, and calls, plus a breakdown below the chart.

    <figure><img src="../../../.gitbook/assets/agentgateway ui kube cost dashboard.png" alt="agentgateway Analytics cost dashboard in the Kubernetes UI"><figcaption></figcaption></figure>

    <figure><img src="../../../.gitbook/assets/agentgateway ui kube cost dashboard dark.png" alt="agentgateway Analytics cost dashboard in the Kubernetes UI"><figcaption></figcaption></figure>

{% hint style="info" %}
In Kubernetes (xds) mode the UI is read-only. You view the dashboard, but you manage configuration through Kubernetes resources rather than the UI.
{% endhint %}

### Group by and measure

Use the **Group by** control to break the same traffic down by model, provider, user, group, or user agent\*, and toggle **Measure** between tokens, cost, and requests. Set to **Cost** to see realized spend in dollars. Use **Export** to pull the underlying numbers out for reporting.

[Model costs](model-costs.md)[LLM cost tracking](llm-cost-tracking.md)
