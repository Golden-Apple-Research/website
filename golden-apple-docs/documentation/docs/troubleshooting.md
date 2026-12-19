# Troubleshooting

**Tip**

You can ask OpenCode to debug itself. Describe the problem and ask it to use this troubleshooting page; it can read the steps below, inspect its service and logs, and help identify the issue.

OpenCode uses a client-server architecture. A background server owns sessions, plugins, permissions, and other application state. Start by determining whether an issue is in a client, the shared server, or a specific project.

## Check the background service <a href="#check-the-background-service" id="check-the-background-service"></a>

Show the current server information:

{% code title="Terminal" %}
```bash
opencode service status
```
{% endcode %}

Verify that its API is healthy:

{% code title="Terminal" %}
```bash
opencode api get /api/info
```
{% endcode %}

If the service is stuck or unhealthy, restart it:

{% code title="Terminal" %}
```bash
opencode service restart
```
{% endcode %}

You can also stop and start it explicitly:

{% code title="Terminal" %}
```bash
opencode service stop
opencode service start
```
{% endcode %}

**Note**

OpenCode normally discovers or starts the shared background service automatically. The service commands are only needed when diagnosing its lifecycle.

## Allow a browser origin <a href="#allow-a-browser-origin" id="allow-a-browser-origin"></a>

If a browser client on another origin cannot connect because of CORS, add the client’s origin to the service configuration:

{% code title="Terminal" %}
```bash
opencode service set cors http://192.168.1.10:3001
opencode service get cors
```
{% endcode %}

Use an exact HTTP or HTTPS origin, including the port when needed, without a path or trailing slash. To allow multiple origins, pass a comma-separated list as one argument; whitespace around each origin is trimmed:

{% code title="Terminal" %}
```bash
opencode service set cors "http://192.168.1.10:3001, https://app.example.com"
```
{% endcode %}

`service get cors` prints a JSON array. Remove the configured list with:

{% code title="Terminal" %}
```bash
opencode service unset cors
```
{% endcode %}

Setting or unsetting service configuration stops the background service. Its next start picks up the new configuration; use `opencode service start` to start it explicitly.

For a foreground server, repeat `--cors` for each additional allowed origin:

{% code title="Terminal" %}
```bash
opencode serve --cors http://192.168.1.10:3001 --cors https://app.example.com
```
{% endcode %}

With `serve --service`, supplied `--cors` flags override the persisted list for that process. Without those flags, service mode uses the persisted list. CORS does not change the listening address or bypass server authentication.

## Inspect the API <a href="#inspect-the-api" id="inspect-the-api"></a>

The `api` command uses the local service discovery and authentication flow. It accepts either an HTTP method and path or an OpenAPI operation ID.

See the [API reference](intro/server/api.md) for all endpoints and operation IDs.

Pass a JSON request body with `--data` or `-d`, and add headers with `--header` or `-H`.

**Warning**

Running `opencode api` may start the background service when no compatible healthy service is available.

## Read logs <a href="#read-logs" id="read-logs"></a>

Installed builds write logs to:

```
~/.local/share/opencode/log/opencode.log
```

Follow the log while reproducing the problem:

{% code title="Terminal" %}
```bash
tail -f ~/.local/share/opencode/log/opencode.log
```
{% endcode %}

Each line includes a process `run` ID and a `role` field. Use `role=server` for session, provider, plugin, permission, and tool activity.

{% code title="Terminal" %}
```bash
grep 'role=server' ~/.local/share/opencode/log/opencode.log
grep 'run=8fc3b1d5' ~/.local/share/opencode/log/opencode.log
```
{% endcode %}

## Export logs <a href="#export-logs" id="export-logs"></a>

In the desktop app, you can bundle recent diagnostics and redacted logs into one ZIP archive for a bug report.

1. Open the menu and select **Help**, then **Export Logs…**. On Windows and Linux, click the menu button in the top left of the window. On macOS, use **Help** or **OpenCode** in the menu bar. You can also open the command palette (`Cmd+K` or `Ctrl+K`) and run **Export logs**, or choose **Export logs** from the crash notification after an unexpected exit.
2. Wait for the **Logs exported** notification. OpenCode saves an archive such as `opencode-debug-20261023T013012.zip` to your Downloads folder and reveals it in Finder or File Explorer, or opens the folder on Linux.
3. Open an issue in [GitHub Issues](https://github.com/anomalyco/opencode/issues) describing what happened, and keep the archive ready to share privately when a maintainer asks for it. Do not attach the `.zip` file to a public issue.

The archive includes the following files when present.

* Structured desktop snapshots (`system.json`, `settings.json`, `plugins.json`, `servers.json`, `browser.json`, `crash.json`, `updater.json`, `perf.json`, and `perf/rune-perf-v1.json`) plus a `manifest.json` index.
* Local desktop and server logs from the last 24 hours, capped at 10 MiB per file and 50 MiB compressed total. Remote server logs are not included, and raw browser engine logs are excluded.
* Updater apply logs (`updater/apply.log`, capped at the last 256 KiB, and `updater/apply-timing.json`, up to 64 KiB). These are not trimmed to the last 24 hours.
* Up to 10 recent [performance traces](troubleshooting.md#capture-a-performance-trace) (`opencode-perf-*.json`) saved in your Downloads folder in the last 24 hours, up to 4 MiB each.

**Warning**

OpenCode automatically scrubs common secrets, private keys, tokens, emails, IP addresses, URLs, home and local file paths, and `sessionID` fields, and omits binary files. However, exported server logs can still retain internal IDs in request paths or JSON keys (such as session, message, shell, or organization IDs), configured model and provider names, MCP server names, skill names, plugin IDs, relative paths in `/api/fs/read/` requests, bare hostnames in DNS errors, raw MCP transport error payloads, and free-form upstream error text. Treat exported archives as private and do not share them publicly.

## Export telemetry <a href="#export-telemetry" id="export-telemetry"></a>

OpenCode can send its logs and traces to an OpenTelemetry collector or an APM backend that accepts OTLP over HTTP. Set the collector’s base URL, without a path:

{% code title="Terminal" %}
```bash
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
export OTEL_EXPORTER_OTLP_HEADERS="authorization=Bearer example-token"
export OTEL_RESOURCE_ATTRIBUTES="team=platform,host.name=dev-laptop"
opencode
```
{% endcode %}

| Variable                      | Behavior                                                                                                       |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | Base URL. Logs go to `<endpoint>/v1/logs` and traces to `<endpoint>/v1/traces`. Unset turns export off.        |
| `OTEL_EXPORTER_OTLP_HEADERS`  | Comma-separated `key=value` headers sent with every export, such as an API key.                                |
| `OTEL_RESOURCE_ATTRIBUTES`    | Comma-separated, URL-encoded `key=value` attributes added to every record. One malformed entry drops them all. |

Every record also carries `service.name` (`opencode`), `service.version`, `deployment.environment.name` (the release channel), `opencode.client`, and `opencode.run`, the same run ID as in the log file.

The background service is a separate process and doesn’t inherit your shell. Set the variables on it too, so model calls and tool runs are traced:

{% code title="Terminal" %}
```bash
opencode service set env OTEL_EXPORTER_OTLP_ENDPOINT http://localhost:4318
opencode service set env OTEL_EXPORTER_OTLP_HEADERS "authorization=Bearer example-token"
opencode service start
```
{% endcode %}

## Capture a heap snapshot <a href="#capture-a-heap-snapshot" id="capture-a-heap-snapshot"></a>

Write a memory (heap) snapshot of the running background server on any platform:

{% code title="Terminal" %}
```bash
opencode debug heap-dump
```
{% endcode %}

The command waits until the snapshot is complete, then prints its path:

```
/home/me/.local/share/opencode/log/heap-48213-2026-10-23T013012345Z.heapsnapshot
```

Write it somewhere else with `--directory`. The server creates the directory when it is missing:

{% code title="Terminal" %}
```bash
opencode debug heap-dump --directory ./snapshots
```
{% endcode %}

* It only uses a server that is already running. It never starts, replaces, or restarts one.
* Use `--server <url>` to capture a server you started with `opencode serve`. Set `OPENCODE_PASSWORD` if it has one. `--directory` is then a path on the server’s machine.
* Open the file in the Memory panel of Chrome DevTools.

**Warning**

The server pauses while it writes the snapshot, and its memory use can increase for a short time. The snapshot can contain prompts, file contents, and credentials. Do not share it publicly.

### In the desktop app <a href="#in-the-desktop-app" id="in-the-desktop-app"></a>

Run **Capture heap snapshots** from the command palette. It writes one folder in your Downloads folder with a snapshot of each part of the app, plus a breakdown of the memory a snapshot cannot show:

```
opencode-heap-2026-10-23T013012345Z/
  memory.json                  where the memory is, per process, in MiB: start here
  memory-infra.json            Chromium's memory dump trace; open it in https://ui.perfetto.dev
  heap-48213-….heapsnapshot    the desktop's own server
  window-1-48390.heapsnapshot  one per app window
  main-48102.heapsnapshot      the desktop main process
  gpu.json                     the GPU and driver
  manifest.json                processes, PIDs, and memory before and after; written last
```

* A heap snapshot holds only JavaScript objects and the page. Images, layout, compositor layers and GPU memory are in `memory.json` and `memory-infra.json` instead.
* Remote servers are not captured. Use `opencode debug heap-dump` on that machine instead.
* The server writes its snapshot straight into the folder, so nothing large is moved or copied.
* Browser tabs are not included, because their snapshots contain the content of the pages you visited.

## Capture a performance trace <a href="#capture-a-performance-trace" id="capture-a-performance-trace"></a>

If the desktop app feels sluggish, stutters, or uses more memory than expected, the built-in performance monitor can record a trace you can attach to a bug report.

1. Open the performance monitor by pressing `Cmd+Shift+F3` on macOS or `Ctrl+Shift+F3` on Windows and Linux. You can also open the command palette (`Cmd+K` or `Ctrl+K`) and run **Toggle Performance**.
2. Keep the window visible and the panel open while you use the app normally to trigger the issue. Scroll, switch tabs, or let a reply stream so the monitor captures real activity. Closing the panel clears what it has collected.
3. Give the buffers a little time to fill. The monitor keeps the last 2,000 frames and roughly 4 minutes of memory samples (240 at one per second), so wait a minute or two for steady memory growth, or export right after a stutter so the slow frames stay in the window.
4. Click the download icon in the panel header to export the trace. OpenCode saves a file such as `opencode-perf-20261023-013012.json` to your Downloads folder and shows a **Copy file** button in the notification.
5. Attach that `.json` file to a new issue in [GitHub Issues](https://github.com/anomalyco/opencode/issues), along with a short note on what you were doing when it happened.

**Note**

Performance traces only store timing and memory metrics, your OpenCode version, OS, GPU, and active plugin names. They do not include prompts, file contents, file paths, session IDs, hostnames, or URLs, so they are safe to upload to a public issue.

## Capture CPU and memory profiles <a href="#capture-cpu-and-memory-profiles" id="capture-cpu-and-memory-profiles"></a>

On macOS and Linux, you can signal a running OpenCode process to capture diagnostic data. Get the background server PID from the health endpoint:

{% code title="Terminal" %}
```bash
opencode api get /api/info
```
{% endcode %}

Use the `pid` from the response with one of these signals:

*   `SIGPROF` captures a ten-second CPU profile:

    <pre class="language-bash" data-title="Terminal"><code class="lang-bash">kill -SIGPROF &#x3C;pid>
    </code></pre>

    The result is written to the log directory as `cpu-<pid>-<timestamp>.cpuprofile`.
*   `SIGUSR1` captures a memory (heap) snapshot:

    <pre class="language-bash" data-title="Terminal"><code class="lang-bash">kill -SIGUSR1 &#x3C;pid>
    </code></pre>

    The result is written to the log directory as `heap-<pid>-<timestamp>.heapsnapshot`.

Wait for `CPU profile written` or `heap snapshot written` in `opencode.log` before opening the file. The corresponding log entry includes its complete path. You can inspect both file types in Chrome DevTools.

**Note**

Signal-triggered profiles are not available on Windows. Use `opencode debug heap-dump` for heap snapshots instead. Writing a heap snapshot can pause the process and temporarily increase its memory usage.

## Service files <a href="#service-files" id="service-files"></a>

The shared server registers itself at:

```
~/.local/state/opencode/service.json
```

Its private service configuration is stored separately at:

```
~/.config/opencode/service.json
```

The database normally lives at:

```
~/.local/share/opencode/opencode.db
```

`OPENCODE_DB` can override the database location.

**Warning**

Do not delete or edit service files or the database while troubleshooting. Use the service commands to manage the daemon, and make a backup before inspecting persistent data with external tools.

## Illegal instruction at startup <a href="#illegal-instruction-at-startup" id="illegal-instruction-at-startup"></a>

If `opencode` exits right away with `Illegal instruction` or `SIGILL`, or the desktop app reports `Server process terminated by SIGILL`, the CPU is probably missing instructions that OpenCode needs. Check it against the [system requirements](https://opencode.ai/docs/#system-requirements):

{% tabs %}
{% tab title="Linux" %}
`grep -o -w -E 'sse4_2|popcnt|avx|avx2' /proc/cpuinfo | sort -u`
{% endtab %}

{% tab title="macOS" %}
`sysctl hw.optional.sse4_2 hw.optional.avx1_0 hw.optional.avx2_0`
{% endtab %}
{% endtabs %}

On a CPU without AVX, every crash report includes `CPU lacks AVX support`, whatever caused the crash. If the CPU meets the requirements, or OpenCode crashes later instead of at startup, [report an issue](troubleshooting.md#report-an-issue) with the full crash output, including the `bun.report` link.

## Report an issue <a href="#report-an-issue" id="report-an-issue"></a>

Include the following when reporting a reproducible problem:

* Output from `opencode --version`
* Output from `opencode service status`
* The smallest sequence of steps that reproduces the issue
* Whether the issue affects the shared service, a specific client, or one project
* Relevant log lines, including their `run` and `role` fields

Remove API keys, authorization headers, prompts, file contents, and other sensitive data before sharing logs.

File reproducible problems in [GitHub Issues](https://github.com/anomalyco/opencode/issues).
