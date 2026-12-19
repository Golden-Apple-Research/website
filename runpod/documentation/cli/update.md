---
description: >-
  Update the Flash CLI to the latest or a selected version, understand automatic
  update checks, and configure when those checks run.
---

# update

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Update the Flash CLI to the latest version or a specific version. The command fetches version information from PyPI and installs using uv (when available) or pip.

```
flash update [OPTIONS]
```

## Examples <a href="#examples" id="examples"></a>

Update to the latest version:

```
flash update
```

Update to a specific version:

```
flash update --version 1.4.0
```

## Flags <a href="#flags" id="flags"></a>

Target version to install. If not specified, updates to the latest version available on PyPI.

## Automatic update checks <a href="#automatic-update-checks" id="automatic-update-checks"></a>

Flash checks for newer versions in the background when you run most commands. If an update is available, a notice appears after the command completes:

```
A new version of runpod-flash is available: 2.0.0
  Run 'flash update' to upgrade.
```

This check runs at most once every 24 hours and is cached locally to `~/.config/runpod/update_check.json`.

### Excluded commands <a href="#excluded-commands" id="excluded-commands"></a>

The background check does not run for:

* `flash dev` - Long-running development server where the notice would appear at an unpredictable time.
* `flash update` - Already managing versions directly.

### Disabling update checks <a href="#disabling-update-checks" id="disabling-update-checks"></a>

Set the `FLASH_NO_UPDATE_CHECK` environment variable to skip automatic update checks:

```
export FLASH_NO_UPDATE_CHECK=1
```

Update checks are also skipped automatically in CI environments (when the `CI` environment variable is set) and in non-interactive sessions (when neither stdout nor stderr is a TTY).

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash --version`](cli-overview.md#getting-help) - Check your current Flash version

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/update.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/update" target="_blank">Raise issue</a>
