# Data retention

<details>

<summary>On this page</summary>



</details>

Coder supports configurable retention policies that automatically purge old Audit Logs, Connection Logs, Workspace Agent Logs, API keys, and AI Gateway records. These policies help manage database growth by removing records older than a specified duration.

## Overview <a href="#overview" id="overview"></a>

Large deployments can accumulate significant amounts of data over time. Retention policies help you:

* **Reduce database size**: Automatically remove old records to free disk space.
* **Improve performance**: Smaller tables mean faster queries and backups.
* **Meet compliance requirements**: Configure retention periods that align with your organization's data retention policies.

{% hint style="info" %}
Retention policies are disabled by default (set to `0`) to preserve existing behavior. The exceptions are API keys and workspace agent logs, which default to 7 days, and AI Gateway records, which default to 60 days.
{% endhint %}

## Configuration <a href="#configuration" id="configuration"></a>

You can configure retention policies using CLI flags, environment variables, or a YAML configuration file.

### Settings <a href="#settings" id="settings"></a>

| Setting              | CLI Flag                           | Environment Variable                   | Default        | Description                             |
| -------------------- | ---------------------------------- | -------------------------------------- | -------------- | --------------------------------------- |
| Audit Logs           | `--audit-logs-retention`           | `CODER_AUDIT_LOGS_RETENTION`           | `0` (disabled) | How long to retain Audit Log entries    |
| Connection Logs      | `--connection-logs-retention`      | `CODER_CONNECTION_LOGS_RETENTION`      | `0` (disabled) | How long to retain Connection Logs      |
| API Keys             | `--api-keys-retention`             | `CODER_API_KEYS_RETENTION`             | `7d`           | How long to retain expired API keys     |
| Workspace Agent Logs | `--workspace-agent-logs-retention` | `CODER_WORKSPACE_AGENT_LOGS_RETENTION` | `7d`           | How long to retain workspace agent logs |
| AI Gateway           | `--ai-gateway-retention`           | `CODER_AI_GATEWAY_RETENTION`           | `60d`          | How long to retain AI Gateway records   |

{% hint style="info" %}
AI Gateway retention is configured separately from other retention settings. See [AI Gateway Setup](/broken/pages/e16f81ada4d7892b4178a69781d4d88b6d3ce1cf#data-retention) for detailed configuration options.
{% endhint %}

### Duration Format <a href="#duration-format" id="duration-format"></a>

Retention durations support days (`d`) and weeks (`w`) in addition to standard Go duration units (`h`, `m`, `s`):

* `7d` - 7 days
* `2w` - 2 weeks
* `30d` - 30 days
* `90d` - 90 days
* `365d` - 1 year

### CLI Example <a href="#cli-example" id="cli-example"></a>

```
coder server \
  --audit-logs-retention=365d \
  --connection-logs-retention=90d \
  --api-keys-retention=7d \
  --workspace-agent-logs-retention=7d \
  --ai-gateway-retention=60d
```

### Environment Variables Example <a href="#environment-variables-example" id="environment-variables-example"></a>

```
export CODER_AUDIT_LOGS_RETENTION=365d
export CODER_CONNECTION_LOGS_RETENTION=90d
export CODER_API_KEYS_RETENTION=7d
export CODER_WORKSPACE_AGENT_LOGS_RETENTION=7d
export CODER_AI_GATEWAY_RETENTION=60d
```

### YAML Configuration Example <a href="#yaml-configuration-example" id="yaml-configuration-example"></a>

```
retention:
  audit_logs: 365d
  connection_logs: 90d
  api_keys: 7d
  workspace_agent_logs: 7d

ai_gateway:
  retention: 60d
```

## How Retention Works <a href="#how-retention-works" id="how-retention-works"></a>

### Background Purge Process <a href="#background-purge-process" id="background-purge-process"></a>

Coder runs a background process that periodically deletes old records. The purge process:

1. Runs approximately every 10 minutes.
2. Processes records in batches to avoid database lock contention.
3. Deletes records older than the configured retention period.
4. Logs the number of deleted records for monitoring.

### Effective Retention <a href="#effective-retention" id="effective-retention"></a>

Each retention setting controls its data type independently:

* When set to a non-zero duration, records older than that duration are deleted.
* When set to `0`, retention is disabled and data is kept indefinitely.

### API Keys Special Behavior <a href="#api-keys-special-behavior" id="api-keys-special-behavior"></a>

API key retention only affects **expired** keys. A key is deleted only when:

1. The key has expired (past its `expires_at` timestamp).
2. The key has been expired for longer than the retention period.

Setting `--api-keys-retention=7d` deletes keys that expired more than 7 days ago. Active keys are never deleted by the retention policy.

Keeping expired keys for a short period allows Coder to return a more helpful error message when users attempt to use an expired key.

### Workspace Agent Logs Behavior <a href="#workspace-agent-logs-behavior" id="workspace-agent-logs-behavior"></a>

Workspace agent logs are deleted based on when the agent last connected, not the age of the logs themselves. **Logs from the latest build of each workspace are always retained** regardless of when the agent last connected. This makes sure you can always debug issues with active workspaces.

For non-latest builds, logs are deleted if the agent hasn't connected within the retention period. Setting `--workspace-agent-logs-retention=7d` deletes logs for agents that haven't connected in 7 days (excluding those from the latest build).

### AI Gateway Data Behavior <a href="#ai-gateway-data-behavior" id="ai-gateway-data-behavior"></a>

AI Gateway retention applies to interception records and all related data, including token usage, prompts, and tool invocations. The default of 60 days provides a reasonable balance between storage costs and the ability to analyze usage patterns.

For details on what data is retained, see the [AI Gateway Data Retention](/broken/pages/e16f81ada4d7892b4178a69781d4d88b6d3ce1cf#data-retention) documentation.

## Best Practices <a href="#best-practices" id="best-practices"></a>

### Recommended Starting Configuration <a href="#recommended-starting-configuration" id="recommended-starting-configuration"></a>

For most deployments, we recommend:

```
retention:
  audit_logs: 365d
  connection_logs: 90d
  api_keys: 7d
  workspace_agent_logs: 7d

ai_gateway:
  retention: 60d
```

### Compliance Considerations <a href="#compliance-considerations" id="compliance-considerations"></a>

{% hint style="warning" %}
Audit Logs provide critical security and compliance information. Purging Audit Logs might impact your organization's ability to investigate security incidents or meet compliance requirements. Consult your security and compliance teams before configuring Audit Log retention.
{% endhint %}

Retention requirements depend on the regulations and frameworks your organization follows, and on how your organization applies them. Some frameworks set a minimum period for audit records, and others don't prescribe one, so Coder doesn't recommend a period for any specific framework.

### External Log Aggregation <a href="#external-log-aggregation" id="external-log-aggregation"></a>

If you use an external log aggregation system (Splunk, Datadog, and so on), you can configure shorter retention periods in Coder since logs are preserved externally. See [Capture and export audit logs](../security/audit-logs.md#capture-and-export-audit-logs) for details on exporting logs.

### Database Maintenance <a href="#database-maintenance" id="database-maintenance"></a>

After enabling retention policies, you might want to run a `VACUUM` operation on your PostgreSQL database to reclaim disk space. See [Maintenance Procedures](../security/audit-logs.md#maintenance-procedures-for-the-audit-logs-table) for guidance.

## Keep data indefinitely <a href="#keep-data-indefinitely" id="keep-data-indefinitely"></a>

To keep data indefinitely for any data type, set its retention value to `0`:

```
retention:
  audit_logs: 0s           # Keep audit logs forever
  connection_logs: 0s      # Keep connection logs forever
  api_keys: 0s             # Keep expired API keys forever
  workspace_agent_logs: 0s # Keep workspace agent logs forever

ai_gateway:
  retention: 0s            # Keep AI Gateway records forever
```

## Monitoring <a href="#monitoring" id="monitoring"></a>

The purge process logs deletion counts at the `DEBUG` level. To monitor retention activity, enable debug logging or search your logs for entries containing the table name (for example, `audit_logs`, `connection_logs`, `api_keys`).

## Related Documentation <a href="#related-documentation" id="related-documentation"></a>

* [Audit Logs](../security/audit-logs.md): Learn about Audit Logs and manual purge procedures.
* [Connection Logs](../monitor-coder/connection-logs.md): Learn about Connection Logs and monitoring.
* [AI Gateway](../../ai-governance/ai-gateway/): Learn about AI Gateway for centralized large language model (LLM) and Model Context Protocol (MCP) proxy management.
* [AI Gateway Setup](/broken/pages/e16f81ada4d7892b4178a69781d4d88b6d3ce1cf#data-retention): Configure AI Gateway data retention.
* [AI Gateway Monitoring](/broken/pages/f4962c553c0658cf49e05946e958587db979d00e): Monitor AI Gateway usage and metrics.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/setup/data-retention.md" target="_blank">Edit on GitHub</a>
