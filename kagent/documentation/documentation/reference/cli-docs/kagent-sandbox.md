# kagent sandbox

Run commands and transfer files in standalone sandboxes.

Run commands and transfer files in standalone sandboxes

```bash
kagent sandbox [command]
```

**Subcommands:**

* [`kagent sandbox create`](kagent-sandbox-create.md) - Create a sandbox from a prepared template
* [`kagent sandbox delete`](kagent-sandbox-delete.md) - delete a sandbox
* [`kagent sandbox download`](kagent-sandbox-download.md) - Download a file, replacing the local destination only after success
* [`kagent sandbox exec`](kagent-sandbox-exec.md) - Start a command once and wait for its result
* [`kagent sandbox get`](kagent-sandbox-get.md) - get a sandbox
* [`kagent sandbox kill`](kagent-sandbox-kill.md) - Terminate a process and its children
* [`kagent sandbox list`](kagent-sandbox-list.md) - List your sandboxes
* [`kagent sandbox process`](kagent-sandbox-process.md) - Inspect process status without waiting
* [`kagent sandbox resume`](kagent-sandbox-resume.md) - resume a sandbox
* [`kagent sandbox suspend`](kagent-sandbox-suspend.md) - suspend a sandbox
* [`kagent sandbox templates`](kagent-sandbox-templates.md) - List SandboxTemplates in the selected namespace
* [`kagent sandbox upload`](kagent-sandbox-upload.md) - Stream a local file into a sandbox (replaces the remote file)
* [`kagent sandbox wait`](kagent-sandbox-wait.md) - Collect output and wait for an existing process without restarting it

**Flags:**

* `-h, --help[=true|false]` - help for sandbox

**Global Flags:**

* `--api-url string` - KAgent control-plane API URL (default “http://localhost:8083”)
* `--ca-file string` - CA certificate file for KAgent endpoints
* `--config string` - Configuration file (default: user config directory/kagent/config.yaml)
* `--gateway-url string` - KAgent A2A and MCP gateway URL (default “http://localhost:8083”)
* `--log-level string` - Log level: debug, info, warn, error (default “info”)
* `-n, --namespace string` - Namespace (default “kagent”)
* `-o, --output-format string` - Output format (default “table”)
* `--server-name string` - TLS server name for KAgent endpoints
* `--timeout duration` - Timeout (default 5m0s)
* `--user-id string` - Caller identity used to select the server-side data partition (default “[admin@kagent.dev](mailto:admin@kagent.dev)”)
* `-v, --verbose[=true|false]` - Verbose output

[kagent install](kagent-install.md)[kagent sandbox create](kagent-sandbox-create.md)
