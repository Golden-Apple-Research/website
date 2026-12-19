# Validate your deployment

Validation proves the deployment works and holds up under load. Harden the deployment first, then measure it, so that the numbers reflect the configuration you will actually run.

## Harden first

* Confirm the deployment reports healthy in [Health check](../administration/monitor-coder/deployment-health.md).
* Turn on the telemetry you need to interpret a load test, including [metrics](../administration/monitor-coder/deployment-metrics.md) and [logs](../administration/monitor-coder/logs.md).
* Apply the controls a security reviewer expects, such as [audit logs](../administration/security/audit-logs.md) and [database encryption](/broken/pages/a0e1cbe63d90de87b72340f2f487ccfa7f6670a7).

## Then measure

* Run a load test that reflects your expected usage with [Scale testing](/broken/pages/ea30cddb9c0c8567dfd92579e3807ca10181d1f8).
* Compare the results against the size target you chose in [Plan your deployment](plan-your-deployment/). A result that misses the target is a planning question, not a testing failure.

## Before you move on

You should have a template developers can build a workspace from, a successful workspace build by someone other than the person who installed Coder, and a load test result you're willing to show the team that owns the infrastructure.

Next: [Operate and maintain](operate-and-maintain/).
