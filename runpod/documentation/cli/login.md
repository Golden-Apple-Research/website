---
description: >-
  Authenticate the Flash CLI with Runpod, save your API key locally, and
  configure browser-based authorization options and timeouts.
---

# login

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Authenticate with Runpod and save your API key for all Flash operations, including CLI commands and standalone `@Endpoint` functions.

```
flash login [OPTIONS]
```

## Example <a href="#example" id="example"></a>

Authenticate with Runpod (opens browser automatically):

```
flash login
```

The command opens your default browser to the Runpod authorization page. After you approve the request, your API key is saved locally for future CLI operations.

## How it works <a href="#how-it-works" id="how-it-works"></a>

1. Flash generates an authorization request.
2. Your browser opens to the Runpod console authorization page.
3. You approve the request in your browser.
4. Flash saves your API key to `~/.runpod/config.toml`.

## Flags <a href="#flags" id="flags"></a>

Don’t automatically open the browser. Instead, manually copy the authorization URL and open it yourself.Maximum time in seconds to wait for authorization. Default is 600 seconds (10 minutes).Force re-authentication even if credentials already exist. By default, `flash login` skips the browser flow when it finds existing credentials.

## Credential storage <a href="#credential-storage" id="credential-storage"></a>

After successful login, your API key is saved to `~/.runpod/config.toml`. This file is used by:

* All Flash CLI commands (`flash dev`, `flash deploy`, etc.)
* Standalone Python scripts using `@Endpoint` functions
* Any code using the Flash SDK

{% hint style="info" %}
Keep your API key secure. Never commit it to version control. The credentials file is stored in your home directory, outside of project directories.
{% endhint %}

## Alternative: Environment variable authentication <a href="#alternative-environment-variable-authentication" id="alternative-environment-variable-authentication"></a>

Instead of using `flash login`, you can set your API key directly as an environment variable:

```
export RUNPOD_API_KEY=your_api_key_here
```

Or add it to your project’s `.env` file for local CLI use:

```
RUNPOD_API_KEY=your_api_key_here
```

Generate an API key from <a href="https://console.runpod.io/user/settings" target="_blank">Settings > API Keys</a> in the Runpod console.

## Credential resolution priority <a href="#credential-resolution-priority" id="credential-resolution-priority"></a>

Flash checks for credentials in this order:

1. `RUNPOD_API_KEY` environment variable
2. `RUNPOD_API_KEY` in a `.env` file (loaded automatically at startup)
3. Credentials file (`~/.runpod/config.toml`)

The first valid credential found is used. Environment variables take precedence over the credentials file, so you can override per-project or per-session without modifying stored credentials.

{% hint style="warning" %}
Values in your `.env` file are only used for local CLI commands and development. They are **not** passed to deployed endpoints. To set environment variables on deployed endpoints, use the `env` parameter in your endpoint configuration. See [Endpoint parameters](../endpoint-parameters.md#env) for details.
{% endhint %}

{% hint style="warning" %}
Your Runpod API key needs **All** access permissions.
{% endhint %}

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash init`](init.md) - Create a new Flash project
* [`flash dev`](dev.md) - Start the development server
* [`flash deploy`](deploy.md) - Build and deploy to Runpod

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/login.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/login" target="_blank">Raise issue</a>
