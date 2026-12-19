---
description: >-
  Create, inspect, list, and delete isolated Flash deployment environments for
  development, staging, and production applications.
---

# env

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Manage deployment environments for Flash applications. Environments are isolated deployment contexts (like `dev`, `staging`, `production`) within a Flash app.

{% code title="Command" %}
```
flash env <subcommand> [OPTIONS]
```
{% endcode %}

## Subcommands <a href="#subcommands" id="subcommands"></a>

| Subcommand | Description                             |
| ---------- | --------------------------------------- |
| `list`     | Show all environments for an app        |
| `create`   | Create a new environment                |
| `get`      | Show details of an environment          |
| `delete`   | Delete an environment and its resources |

***

## env list <a href="#env-list" id="env-list"></a>

Show all available environments for an app.

{% code title="Command" %}
```
flash env list [OPTIONS]
```
{% endcode %}

### Example <a href="#example" id="example"></a>

```
# List environments for current app
flash env list

# List environments for specific app
flash env list --app APP_NAME
```

### Flags <a href="#flags" id="flags"></a>

Flash app name. Auto-detected from current directory if not specified.

### Output <a href="#output" id="output"></a>

```
┏━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ Name       ┃ ID                  ┃ Active Build      ┃ Created At       ┃
┡━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
│ dev        │ env_abc123          │ build_xyz789      │ 2024-01-15 10:30 │
│ staging    │ env_def456          │ build_uvw456      │ 2024-01-16 14:20 │
│ production │ env_ghi789          │ build_rst123      │ 2024-01-20 09:15 │
└────────────┴─────────────────────┴───────────────────┴──────────────────┘
```

***

## env create <a href="#env-create" id="env-create"></a>

Create a new deployment environment.

{% code title="Command" %}
```
flash env create <NAME> [OPTIONS]
```
{% endcode %}

### Example <a href="#example-2" id="example-2"></a>

```
# Create staging environment
flash env create staging

# Create environment in specific app
flash env create production --app APP_NAME
```

### Arguments <a href="#arguments" id="arguments"></a>

Name for the new environment (e.g., `dev`, `staging`, `production`).

### Flags <a href="#flags-2" id="flags-2"></a>

Flash app name. Auto-detected from current directory if not specified.

### Notes <a href="#notes" id="notes"></a>

* If the app doesn’t exist, it’s created automatically.
* Environment names must be unique within an app.
* Newly created environments have no active build until first deployment.

{% hint style="info" %}
You don’t always need to create environments explicitly. Running `flash deploy --env <name>` creates the environment automatically if it doesn’t exist.
{% endhint %}

***

## env get <a href="#env-get" id="env-get"></a>

Show detailed information about a deployment environment.

{% code title="Command" %}
```
flash env get <NAME> [OPTIONS]
```
{% endcode %}

### Example <a href="#example-3" id="example-3"></a>

```
# Get details for production environment
flash env get production

# Get details for specific app's environment
flash env get staging --app APP_NAME
```

### Arguments <a href="#arguments-2" id="arguments-2"></a>

Name of the environment to inspect.

### Flags <a href="#flags-3" id="flags-3"></a>

Flash app name. Auto-detected from current directory if not specified.

### Output <a href="#output-2" id="output-2"></a>

```
╭────────────────────────────────────╮
│ Environment: production            │
├────────────────────────────────────┤
│ ID: env_ghi789                     │
│ State: DEPLOYED                    │
│ Active Build: build_rst123         │
│ Created: 2024-01-20 09:15:00       │
╰────────────────────────────────────╯

           Associated Endpoints
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┓
┃ Name           ┃ ID                 ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━┩
│ my-gpu         │ ep_abc123          │
│ my-cpu         │ ep_def456          │
└────────────────┴────────────────────┘

       Associated Network Volumes
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┓
┃ Name           ┃ ID                 ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━┩
│ model-cache    │ nv_xyz789          │
└────────────────┴────────────────────┘
```

***

## env delete <a href="#env-delete" id="env-delete"></a>

Delete a deployment environment and all its associated resources.

{% code title="Command" %}
```
flash env delete <NAME> [OPTIONS]
```
{% endcode %}

### Examples <a href="#examples" id="examples"></a>

```
# Delete development environment
flash env delete dev

# Delete environment in specific app
flash env delete staging --app APP_NAME
```

### Arguments <a href="#arguments-3" id="arguments-3"></a>

Name of the environment to delete.

### Flags <a href="#flags-4" id="flags-4"></a>

Flash app name. Auto-detected from current directory if not specified.

### Process <a href="#process" id="process"></a>

1. Shows environment details and resources to be deleted.
2. Prompts for confirmation (required).
3. Undeploys all associated endpoints.
4. Removes all associated network volumes.
5. Deletes the environment from the app.

{% hint style="warning" %}
This operation is irreversible. All endpoints, volumes, and configuration associated with the environment will be permanently deleted.
{% endhint %}

***

## Environment states <a href="#environment-states" id="environment-states"></a>

| State     | Description                          |
| --------- | ------------------------------------ |
| PENDING   | Environment created but not deployed |
| DEPLOYING | Deployment in progress               |
| DEPLOYED  | Successfully deployed and running    |
| FAILED    | Deployment or health check failed    |
| DELETING  | Deletion in progress                 |

## Common workflows <a href="#common-workflows" id="common-workflows"></a>

### Three-tier deployment <a href="#three-tier-deployment" id="three-tier-deployment"></a>

```
# Create environments
flash env create dev
flash env create staging
flash env create production

# Deploy to each
flash deploy --env dev
flash deploy --env staging
flash deploy --env production
```

### Feature branch testing <a href="#feature-branch-testing" id="feature-branch-testing"></a>

```
# Create feature environment
flash env create FEATURE_NAME

# Deploy feature branch
git checkout FEATURE_NAME
flash deploy --env FEATURE_NAME

# Clean up after merge
flash env delete FEATURE_NAME
```

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash deploy`](deploy.md) - Deploy to an environment
* [`flash app`](app.md) - Manage applications
* [`flash undeploy`](undeploy.md) - Remove specific endpoints

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/env.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/env" target="_blank">Raise issue</a>
