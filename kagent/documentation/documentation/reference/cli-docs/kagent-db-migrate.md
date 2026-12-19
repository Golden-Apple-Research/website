# kagent db migrate

Apply, roll back, and inspect database migrations.

Apply, roll back, and inspect database migrations. Migrations run as the owner login. Connection settings come from database.owner in the CLI configuration or explicit database flags.

```bash
kagent db migrate [command]
```

**Subcommands:**

* [`kagent db migrate down`](kagent-db-migrate-down.md) - Roll back the latest N migrations
* [`kagent db migrate goto`](kagent-db-migrate-goto.md) - Move one source to version V
* [`kagent db migrate status`](kagent-db-migrate-status.md) - Show migration status
* [`kagent db migrate up`](kagent-db-migrate-up.md) - Apply all pending migrations
* [`kagent db migrate version`](kagent-db-migrate-version.md) - Show the applied migration version

**Flags:**

* `--db-role string` - Owner role to assume after authentication (required)
* `--db-url string` - PostgreSQL connection URL for the owner login
* `--db-url-file string` - File containing the owner login’s PostgreSQL connection URL
* `-h, --help[=true|false]` - help for migrate
* `--source string` - Migration source for down, goto, or version

**Global Flags:**

* `--ca-file string` - CA certificate file for KAgent endpoints
* `--config string` - Configuration file (default: user config directory/kagent/config.yaml)
* `--log-level string` - Log level: debug, info, warn, error (default “info”)
* `--server-name string` - TLS server name for KAgent endpoints
* `--user-id string` - Caller identity used to select the server-side data partition (default “[admin@kagent.dev](mailto:admin@kagent.dev)”)

[kagent db](kagent-db.md)[kagent db migrate down](kagent-db-migrate-down.md)
