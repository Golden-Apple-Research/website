---
description: >-
  Create, inspect, list, and delete Flash applications that organize deployment
  environments, build artifacts, and configuration.
---

# app

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Manage Flash applications. An app is the top-level container that groups your deployment environments, build artifacts, and configuration.

{% code title="Command" %}
```
flash app <subcommand> [OPTIONS]
```
{% endcode %}

## Subcommands <a href="#subcommands" id="subcommands"></a>

| Subcommand | Description                         |
| ---------- | ----------------------------------- |
| `list`     | Show all apps in your account       |
| `create`   | Create a new app                    |
| `get`      | Show details of an app              |
| `delete`   | Delete an app and all its resources |

***

## app list <a href="#app-list" id="app-list"></a>

Show all Flash apps under your account.

{% code title="Command" %}
```
flash app list
```
{% endcode %}

### Output <a href="#output" id="output"></a>

```
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ Name           ┃ ID                   ┃ Environments            ┃ Builds           ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
│ my-project     │ app_abc123           │ dev, staging, prod      │ build_1, build_2 │
│ demo-api       │ app_def456           │ production              │ build_3          │
│ ml-inference   │ app_ghi789           │ dev, production         │ build_4, build_5 │
└────────────────┴──────────────────────┴─────────────────────────┴──────────────────┘
```

***

## app create <a href="#app-create" id="app-create"></a>

Register a new Flash app on Runpod’s backend.

{% code title="Command" %}
```
flash app create <NAME>
```
{% endcode %}

### Arguments <a href="#arguments" id="arguments"></a>

Name for the new Flash app. Must be unique within your account.

### What it creates <a href="#what-it-creates" id="what-it-creates"></a>

This command registers a Flash app in Runpod’s backend—essentially creating a namespace for your environments and builds. It does not:

* Create local files (use `flash init` for that).
* Provision cloud resources (endpoints, volumes, etc.).
* Deploy any code.

The app is just a container that groups environments and builds together.

### When to use <a href="#when-to-use" id="when-to-use"></a>

{% hint style="info" %}
Most users don’t need to run `flash app create` explicitly. Apps are created automatically when you first run `flash deploy`. This command is primarily for CI/CD pipelines that need to pre-register apps before deployment.
{% endhint %}

***

## app get <a href="#app-get" id="app-get"></a>

Get detailed information about a Flash app.

{% code title="Command" %}
```
flash app get <NAME>
```
{% endcode %}

### Arguments <a href="#arguments-2" id="arguments-2"></a>

Name of the Flash app to inspect.

### Output <a href="#output-2" id="output-2"></a>

```
╭─────────────────────────────────╮
│ Flash App: my-project           │
├─────────────────────────────────┤
│ Name: my-project                │
│ ID: app_abc123                  │
│ Environments: 3                 │
│ Builds: 5                       │
╰─────────────────────────────────╯

              Environments
┏━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ Name       ┃ ID                 ┃ State   ┃ Active Build     ┃ Created          ┃
┡━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
│ dev        │ env_dev123         │ DEPLOYED│ build_xyz789     │ 2024-01-15 10:30 │
│ staging    │ env_stg456         │ DEPLOYED│ build_xyz789     │ 2024-01-16 14:20 │
│ production │ env_prd789         │ DEPLOYED│ build_abc123     │ 2024-01-20 09:15 │
└────────────┴────────────────────┴─────────┴──────────────────┴──────────────────┘

                     Builds
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ ID                 ┃ Status                   ┃ Created          ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
│ build_abc123       │ COMPLETED                │ 2024-01-20 09:00 │
│ build_xyz789       │ COMPLETED                │ 2024-01-18 15:45 │
│ build_def456       │ COMPLETED                │ 2024-01-15 11:20 │
└────────────────────┴──────────────────────────┴──────────────────┘
```

***

## app delete <a href="#app-delete" id="app-delete"></a>

Delete a Flash app and all its associated resources.

{% code title="Command" %}
```
flash app delete <NAME>
```
{% endcode %}

### Arguments <a href="#arguments-3" id="arguments-3"></a>

Name of the Flash app to delete.

### Process <a href="#process" id="process"></a>

1. Shows app details and resources to be deleted.
2. Prompts for confirmation (required).
3. Deletes all environments and their resources.
4. Deletes all builds.
5. Tears down the app’s Serverless endpoints. Flash discovers them per Flash environment on Runpod’s backend, so teardown works even when no local resource tracking exists (for example, in CI).
6. If every endpoint was removed, deletes the app record.

If any endpoint cannot be removed, the app record is not deleted and the command exits with a non-zero status; see [app delete fails to remove an endpoint](app.md#app-delete-fails-to-remove-an-endpoint).

### Output <a href="#output-3" id="output-3"></a>

Each removed endpoint prints a confirmation line, where `<endpoint-name>` and `<endpoint-id>` are the endpoint’s name and ID:

```
✓ deleted endpoint <endpoint-name>  <endpoint-id>
```

{% hint style="warning" %}
This operation is irreversible. All environments, builds, endpoints, volumes, and configuration will be permanently deleted.
{% endhint %}

***

## App hierarchy <a href="#app-hierarchy" id="app-hierarchy"></a>

See [Apps and environments](../apps-and-environments-1.md#app-hierarchy) for the complete app organization structure.

## Auto-detection <a href="#auto-detection" id="auto-detection"></a>

Flash CLI automatically detects the app name from your current directory:

```
cd /path/to/APP_NAME
flash deploy          # Deploys to 'APP_NAME' app
flash env list        # Lists 'APP_NAME' environments
```

Override with the `--app` flag:

```
flash deploy --app other-project
flash env list --app other-project
```

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### app delete fails to remove an endpoint <a href="#app-delete-fails-to-remove-an-endpoint" id="app-delete-fails-to-remove-an-endpoint"></a>

When any endpoint cannot be removed, `flash app delete` does not delete the app record and exits with a non-zero status (exit code 1). It names each endpoint that survived teardown. When the endpoint still has an ID, the message gives the command to remove it:

```
endpoint <endpoint-id> not removed; delete it with runpodctl serverless delete <endpoint-id>
```

Remove the surviving endpoint with [`runpodctl serverless delete`](https://docs.runpod.io/runpodctl/reference/runpodctl-serverless#delete-an-endpoint):

```
runpodctl serverless delete <endpoint-id>
```

If an endpoint is reported without an ID, it cannot be removed this way; delete it from the Runpod console instead. Re-running `flash app delete <NAME>` after a partial teardown is safe: endpoints that were already removed count as removed, so the command retries only the survivors.

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash env`](env.md) - Manage environments within an app
* [`flash deploy`](deploy.md) - Deploy to an app’s environment
* [`flash init`](init.md) - Create a new project

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/app.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/app" target="_blank">Raise issue</a>
