# kagent agent session

Manage agent conversations.

Manage agent conversations

```bash
kagent agent session [command]
```

**Subcommands:**

* [`kagent agent session create`](kagent-agent-session-create.md) - Create a Session
* [`kagent agent session delete`](kagent-agent-session-delete.md) - Delete a Session
* [`kagent agent session get`](kagent-agent-session-get.md) - Get a Session
* [`kagent agent session list`](kagent-agent-session-list.md) - List your Sessions
* [`kagent agent session push`](kagent-agent-session-push.md) - Manage A2A task push callbacks
* [`kagent agent session upgrade`](kagent-agent-session-upgrade.md) - Upgrade a Session to a newer revision of its Agent

**Flags:**

* `-h, --help[=true|false]` - help for session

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

[kagent agent list](kagent-agent-list.md)[kagent agent session create](kagent-agent-session-create.md)
