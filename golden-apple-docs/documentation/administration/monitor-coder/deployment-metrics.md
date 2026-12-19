# Deployment metrics

Coder exposes Prometheus metrics that show the current state of a live Coder deployment. This page helps administrators find the metrics for each part of a deployment and turn them on.

If you don't have a Prometheus server, follow the Prometheus [Getting started](https://prometheus.io/docs/prometheus/latest/getting_started/) guide.

## Set up metrics

The [Prometheus integration guide](/broken/pages/1f6e6a2c12205f474768eac60bc664631f48b128) covers setup for the control plane:

* [Enable Prometheus metrics](/broken/pages/1f6e6a2c12205f474768eac60bc664631f48b128#enable-prometheus-metrics) in the control plane.
* [Enable the Prometheus endpoint in Helm](/broken/pages/1f6e6a2c12205f474768eac60bc664631f48b128#kubernetes-deployment) if you deploy on Kubernetes.
* [Configure Prometheus to scrape Coder metrics](/broken/pages/1f6e6a2c12205f474768eac60bc664631f48b128#prometheus-configuration).

Some components run as separate processes and serve metrics on their own endpoints. Turn on and scrape each of them separately. The pages in the next section explain how.

## Metrics by area

Each of these pages covers monitoring for one part of a deployment:

| Area                  | Page                                                                                                                               | Separate endpoint |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ----------------- |
| External provisioners | [Provisioner metrics](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md#prometheus-metrics) | Yes               |
| Workspace proxies     | [Workspace proxy observability](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7#observability)                              | Yes               |
| Prebuilt workspaces   | [Prebuilt workspace metrics](../../templates/extend-templates/prebuilt-workspaces.md#available-metrics)                            | No                |
| AI Gateway            | [AI Gateway Prometheus metrics](/broken/pages/f4962c553c0658cf49e05946e958587db979d00e#prometheus-metrics)                         | Standalone only   |
| Agent Relay           | [Agent Relay Prometheus metrics](../../agent-relay/monitor-agent-relay.md#prometheus-metrics)                                      | Yes               |

## All metrics

For every metric Coder exports, with its type, description, and labels, refer to [Available metrics](/broken/pages/1f6e6a2c12205f474768eac60bc664631f48b128#available-metrics).
