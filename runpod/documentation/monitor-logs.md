---
description: >-
  View and access logs for Serverless endpoints and workers. Review setup,
  configuration, deployment, and operations guidance for Runpod Serverless.
---

# Monitor logs

&#x20;Runpod provides comprehensive logging capabilities for Serverless endpoints and workers. You can view real-time and historical logs through the Runpod console to help you monitor, debug, and troubleshoot your applications. To learn how to write structured logs from your handler functions, see [Write logs](write-logs.md).

## Endpoint logs <a href="#endpoint-logs" id="endpoint-logs"></a>

{% hint style="info" %}
Endpoint logs are retained for 32 days, after which they are automatically removed from the system. If you need to retain logs indefinitely, you can [write them to a network volume](monitor-logs.md#persistent-log-storage) or an external service.
{% endhint %}

Endpoint logs are automatically collected from your worker instances and streamed to Runpod’s centralized logging system. These logs include:

* **Standard output (stdout)** from your handler functions.
* **Standard error (stderr)** from your applications.
* **System messages** related to worker lifecycle events.
* **Framework logs** from the Runpod SDK.

To view endpoint logs, navigate to your Serverless endpoint in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a> and click the **Logs** tab.

{% hint style="warning" %}
If your worker generates excessive output, logs may be throttled and dropped to prevent system overload. See [Log throttling](monitor-logs.md#log-throttling) for more information.
{% endhint %}

### Real-time streaming <a href="#real-time-streaming" id="real-time-streaming"></a>

The Logs tab streams new log entries automatically — no manual page refresh needed. Logs appear within a few seconds of being emitted by the worker. To scroll back through historical logs without the view jumping to new entries, scroll up in the log viewer. The stream continues in the background and new entries accumulate at the bottom.

### Request filtering <a href="#request-filtering" id="request-filtering"></a>

To view logs for a specific job, use the request filter:

1. Click the **Filter** field at the top of the Logs tab.
2. Enter the job ID you want to inspect.
3. The log view updates to show only entries associated with that request.

Filtering by request is useful when debugging a specific failed job in a high-traffic endpoint where logs from many requests are interleaved. To clear the filter and return to the full log stream, remove the value from the filter field.

### View in context <a href="#view-in-context" id="view-in-context"></a>

**View in context** lets you jump to the surrounding log lines for a specific entry. This is useful for seeing what happened immediately before and after an event of interest, such as an error or an unexpected output. To use View in context:

1. Find the log entry you want to investigate.
2. Click **View in context** next to the entry.
3. The log view scrolls to and highlights that entry with the surrounding lines visible.

## Worker logs <a href="#worker-logs" id="worker-logs"></a>

Worker logs are temporary logs that exist only on the specific server where the worker is running. These logs are not throttled, but are not persistent, and are removed when a worker terminates. To view worker logs:

1. Navigate to your Serverless endpoint in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a>.
2. Click on the **Workers** tab.
3. Click on a worker to view its logs and request history.
4. Use the search and filtering capabilities to find specific log entries.
5. Download logs as text files for offline analysis.

## Stream output to clients <a href="#stream-output-to-clients" id="stream-output-to-clients"></a>

To send progress updates or stream results to clients during job execution, see [Progress updates](overview-5.md#progress-updates) and [Streaming handlers](overview-5.md#streaming-handlers).

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Missing logs <a href="#missing-logs" id="missing-logs"></a>

If logs are not appearing in the Logs tab:

1. **Check log throttling**: Excessive logging may trigger throttling.
2. **Verify output streams**: Ensure you’re writing to stdout/stderr.
3. **Check worker status**: Logs only appear for successfully initialized workers.
4. **Review retention period**: Logs older than 32 days are automatically removed.

### Log throttling <a href="#log-throttling" id="log-throttling"></a>

To avoid log throttling, follow these best practices:

1. **Reduce log verbosity** in production environments.
2. **Use structured logging** to make logs more efficient.
3. **Implement log sampling** for high-frequency events.
4. **Store detailed logs** in network volumes instead of console output.

Last modified on December 1, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/development/logs.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/development/logs" target="_blank">Raise issue</a>
