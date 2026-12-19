---
description: >-
  List or delete Runpod Serverless endpoints created by Flash, including
  individual deployments and local development resources.
---

# undeploy

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Manage and delete Runpod Serverless endpoints deployed via Flash. Use this command to clean up endpoints created during local development with `flash dev`.

```
flash undeploy [NAME|list] [OPTIONS]
```

## Example <a href="#example" id="example"></a>

List all tracked endpoints:

```
flash undeploy list
```

Remove a specific endpoint:

```
flash undeploy ENDPOINT_NAME
```

Remove all endpoints:

```
flash undeploy --all
```

## Usage modes <a href="#usage-modes" id="usage-modes"></a>

### List endpoints <a href="#list-endpoints" id="list-endpoints"></a>

Display all tracked endpoints with their current status:

```
flash undeploy list
```

Output includes:

* **Name**: Endpoint name
* **Endpoint ID**: Runpod endpoint identifier
* **Status**: Current health status (Active/Inactive/Unknown)
* **Type**: Resource type (Live Serverless, Cpu Live Serverless, etc.)

**Status indicators:**

| Status   | Meaning                                         |
| -------- | ----------------------------------------------- |
| Active   | Endpoint is running and responding              |
| Inactive | Tracking exists but endpoint deleted externally |
| Unknown  | Error during health check                       |

### Undeploy by name <a href="#undeploy-by-name" id="undeploy-by-name"></a>

Delete a specific endpoint:

```
flash undeploy ENDPOINT_NAME
```

This:

1. Searches for endpoints matching the name.
2. Shows endpoint details.
3. Prompts for confirmation.
4. Deletes the endpoint from Runpod.
5. Removes from local tracking.

### Undeploy all <a href="#undeploy-all" id="undeploy-all"></a>

Delete all tracked endpoints (requires double confirmation):

```
flash undeploy --all
```

Safety features:

1. Shows total count of endpoints.
2. First confirmation: Yes/No prompt.
3. Second confirmation: Type “DELETE ALL” exactly.
4. Deletes all endpoints from Runpod.
5. Removes all from tracking.

### Interactive selection <a href="#interactive-selection" id="interactive-selection"></a>

Select endpoints to undeploy using checkboxes:

```
flash undeploy --interactive
```

Use arrow keys to navigate, space bar to select/deselect, and Enter to confirm.

### Clean up stale tracking <a href="#clean-up-stale-tracking" id="clean-up-stale-tracking"></a>

Remove inactive endpoints from tracking without API deletion:

```
flash undeploy --cleanup-stale
```

Use this when endpoints were deleted via the Runpod console or API (not through Flash). The local tracking file (`.flash/resources.pkl`) becomes stale, and this command cleans it up.

## Flags <a href="#flags" id="flags"></a>

Undeploy all tracked endpoints. Requires double confirmation for safety.Interactive checkbox selection mode. Select multiple endpoints to undeploy.Remove inactive endpoints from local tracking without attempting API deletion. Use when endpoints were deleted externally.

## Arguments <a href="#arguments" id="arguments"></a>

Name of the endpoint to undeploy. Use `list` to show all endpoints.

## undeploy vs env delete <a href="#undeploy-vs-env-delete" id="undeploy-vs-env-delete"></a>

| Command            | Scope                                    | When to use                           |
| ------------------ | ---------------------------------------- | ------------------------------------- |
| `flash undeploy`   | Individual endpoints from local tracking | Development cleanup, granular control |
| `flash env delete` | Entire environment + all resources       | Production cleanup, full teardown     |

For production deployments, use `flash env delete` to remove entire environments and all associated resources.

## How tracking works <a href="#how-tracking-works" id="how-tracking-works"></a>

Flash tracks deployed endpoints in `.flash/resources.pkl`. Endpoints are added when you:

* Run `flash dev --auto-provision`
* Run `flash dev` and call `@Endpoint` functions
* Run `flash deploy`

The tracking file is in `.gitignore` and should never be committed. It contains local deployment state.

## Common workflows <a href="#common-workflows" id="common-workflows"></a>

### Basic cleanup <a href="#basic-cleanup" id="basic-cleanup"></a>

```
# Check what's deployed
flash undeploy list

# Remove a specific endpoint
flash undeploy ENDPOINT_NAME

# Clean up stale tracking
flash undeploy --cleanup-stale
```

### Bulk operations <a href="#bulk-operations" id="bulk-operations"></a>

```
# Undeploy all endpoints
flash undeploy --all

# Interactive selection
flash undeploy --interactive
```

### Managing external deletions <a href="#managing-external-deletions" id="managing-external-deletions"></a>

If you delete endpoints via the Runpod console:

```
# Check status - will show as "Inactive"
flash undeploy list

# Remove stale tracking entries
flash undeploy --cleanup-stale
```

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Endpoint shows as “Inactive” <a href="#endpoint-shows-as-inactive" id="endpoint-shows-as-inactive"></a>

The endpoint was deleted via Runpod console or API. Clean up:

```
flash undeploy --cleanup-stale
```

### Can’t find endpoint by name <a href="#cant-find-endpoint-by-name" id="cant-find-endpoint-by-name"></a>

Check the exact name:

```
flash undeploy list
```

### Undeploy fails with API error <a href="#undeploy-fails-with-api-error" id="undeploy-fails-with-api-error"></a>

1. Check `RUNPOD_API_KEY` in `.env`.
2. Verify network connectivity.
3. Check if the endpoint still exists on Runpod.

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash dev`](dev.md) - Development server (creates endpoints)
* [`flash deploy`](deploy.md) - Deploy to Runpod
* [`flash env delete`](env.md) - Delete entire environment

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/undeploy.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/undeploy" target="_blank">Raise issue</a>
