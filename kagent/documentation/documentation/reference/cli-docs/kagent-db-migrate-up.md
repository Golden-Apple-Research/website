# kagent db migrate up

Apply all pending migrations.

Apply all pending migrations

```bash
kagent db migrate up [flags]
```

**Flags:**

* `-h, --help[=true|false]` - help for up

**Global Flags:**

* `--ca-file string` - CA certificate file for KAgent endpoints
* `--config string` - Configuration file (default: user config directory/kagent/config.yaml)
* `--db-role string` - Owner role to assume after authentication (required)
* `--db-url string` - PostgreSQL connection URL for the owner login
* `--db-url-file string` - File containing the owner login’s PostgreSQL connection URL
* `--log-level string` - Log level: debug, info, warn, error (default “info”)
* `--server-name string` - TLS server name for KAgent endpoints
* `--source string` - Migration source for down, goto, or version
* `--user-id string` - Caller identity used to select the server-side data partition (default “[admin@kagent.dev](mailto:admin@kagent.dev)”)

[kagent db migrate status](kagent-db-migrate-status.md)[kagent db migrate version](kagent-db-migrate-version.md)
