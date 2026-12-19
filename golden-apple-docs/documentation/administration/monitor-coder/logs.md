# Logs

<details open>

<summary>On this page</summary>



</details>

All Coder services log to standard error, which can be critical for identifying errors and monitoring Coder's deployment health. Like any service, logs can be captured via Splunk, Datadog, Grafana Loki, or other ingestion tools.

## `coderd` Logs <a href="#coderd-logs" id="coderd-logs"></a>

By default, `coderd`, the process that runs the control plane, exports human-readable logs to standard error. You can access these logs via `kubectl logs deployment/coder -n <coder-namespace>` on Kubernetes or `journalctl -u coder` if you deployed Coder on a host machine/VM.

* To change the log format/location, you can set [`CODER_LOGGING_HUMAN`](../../reference/command-line/coder-server.md#--log-human) and [`CODER_LOGGING_JSON`](../../reference/command-line/coder-server.md#--log-json) server config. options.
* To only display certain types of logs, use the[`CODER_LOG_FILTER`](../../reference/command-line/coder-server.md#-l---log-filter) server config. Using `.*` will result in the `DEBUG` log level being used.

{% hint style="info" %}
To disable human-readable logging, set `--log-human` (or `CODER_LOGGING_HUMAN`) to `/dev/null`. If you set no JSON or Stackdriver log location, Coder then writes no logs. Do not use an empty value to disable logging. If every log location is empty and [`--trace`](../../reference/command-line/coder-server.md#--trace) (`CODER_TRACE_ENABLE`) is off, the server exits with `no loggers provided, use /dev/null to disable logging`.
{% endhint %}

Events such as server errors, audit logs, user activities, and single sign-on (SSO) & OpenID Connect logs are all captured in the `coderd` logs.

## `provisionerd` Logs <a href="#provisionerd-logs" id="provisionerd-logs"></a>

Logs for [external provisioners](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md) are structured [and configured](/broken/pages/aac561c251f8602447b781ff2c3bc53e80f1c5f7#--log-human) similarly to `coderd` logs. Use these logs to troubleshoot and monitor the Terraform operations behind workspaces and templates.

## Workspace Logs <a href="#workspace-logs" id="workspace-logs"></a>

The [Coder agent](../../install-coder-in-your-infrastructure/plan-your-deployment/architecture.md#agents) inside workspaces provides useful logs around workspace-to-server and client-to-workspace connections. For Kubernetes workspaces, these are typically the pod logs as the agent runs via the container entrypoint.

Agent logs are also stored in the workspace filesystem by default:

* macOS/Linux: `/tmp/coder-agent.log`
* Windows: Refer to the template code (for example, <a href="https://github.com/coder/coder/blob/2cfadad023cb7f4f85710cff0b21ac46bdb5a845/examples/templates/azure-windows/Initialize.ps1.tftpl#L64" target="_blank">azure-windows</a>) to see where logs are stored.

{% hint style="info" %}
The agent rotates its log file once it reaches 5 MB and keeps up to 19 rotated files. For details, refer to [Trace connections](trace-workspace-connections.md#agent-logs).
{% endhint %}

Startup script logs are also stored in the temporary directory of macOS and Linux workspaces.

## Kubernetes Event Logs <a href="#kubernetes-event-logs" id="kubernetes-event-logs"></a>

Sometimes, a workspace might take a while to start or even fail to start due to underlying events on the Kubernetes cluster such as a node being out of resources or a missing image. You can install [coder-logstream-kube](/broken/pages/84379e37ce9972b0f108673dcbc2572a7c113fe5) to stream Kubernetes events to the Coder UI.

<img src="https://coder.com/docs/images/admin/monitoring/logstream-kube.png" alt="Kubernetes logs in Coder dashboard" height="1024" width="1792">

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/monitoring/logs.md" target="_blank">Edit on GitHub</a>
