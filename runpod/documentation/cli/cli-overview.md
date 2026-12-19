---
description: >-
  Learn how to use the Flash CLI for local development and deployment. Review
  setup, configuration, deployment, and usage guidance for Runpod Flash.
---

# CLI overview

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

The Flash CLI provides commands for initializing projects, running local development servers, building deployment artifacts, and managing your applications on Runpod Serverless. Before using the CLI, make sure you’ve [installed Flash](../overview.md#install-flash).

## Available commands <a href="#available-commands" id="available-commands"></a>

| Command                         | Description                                               |
| ------------------------------- | --------------------------------------------------------- |
| [`flash init`](init.md)         | Create a new Flash project with a template structure      |
| [`flash login`](login.md)       | Authenticate with Runpod using your API key               |
| [`flash dev`](dev.md)           | Start the local development server with automatic updates |
| [`flash build`](build.md)       | Build a deployment artifact without deploying             |
| [`flash deploy`](deploy.md)     | Build and deploy your application to Runpod               |
| [`flash env`](env.md)           | Manage deployment environments                            |
| [`flash app`](app.md)           | Manage Flash applications                                 |
| [`flash undeploy`](undeploy.md) | Remove deployed endpoints                                 |
| [`flash update`](update.md)     | Update Flash to the latest or a specific version          |

## Getting help <a href="#getting-help" id="getting-help"></a>

View help for any command by adding `--help`:

```
flash --help
flash deploy --help
flash env --help
```

## Authentication <a href="#authentication" id="authentication"></a>

Authenticate with Runpod:

```
flash login
```

This command opens your browser to authenticate with Runpod. After you approve the request, your API key is saved locally for future CLI operations. See [`flash login`](login.md) for details. Alternatively, set the `RUNPOD_API_KEY` environment variable:

```
export RUNPOD_API_KEY=your_api_key_here
```

## Using uv <a href="#using-uv" id="using-uv"></a>

If you installed Flash with <a href="https://docs.astral.sh/uv/" target="_blank">uv</a>, prefix all Flash commands with `uv run`:

```
uv run flash login
uv run flash dev
uv run flash deploy
```

## Common workflows <a href="#common-workflows" id="common-workflows"></a>

### Local development <a href="#local-development" id="local-development"></a>

```
# Create a new project
flash init PROJECT_NAME
cd PROJECT_NAME

# Install dependencies
pip install -r requirements.txt

# Add your API key to .env
# Start the development server
flash dev
```

### Deploy to production <a href="#deploy-to-production" id="deploy-to-production"></a>

```
# Build and deploy
flash deploy

# Deploy to a specific environment
flash deploy --env ENVIRONMENT_NAME
```

### Manage deployments <a href="#manage-deployments" id="manage-deployments"></a>

```
# List environments
flash env list

# Check environment status
flash env get ENVIRONMENT_NAME

# Remove an environment
flash env delete ENVIRONMENT_NAME
```

### Clean up endpoints <a href="#clean-up-endpoints" id="clean-up-endpoints"></a>

```
# List deployed endpoints
flash undeploy list

# Remove specific endpoint
flash undeploy ENDPOINT_NAME

# Remove all endpoints
flash undeploy --all
```

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/overview" target="_blank">Raise issue</a>
