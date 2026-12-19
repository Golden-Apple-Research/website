---
description: >-
  Use flash init to create a new Flash project with a ready-to-use structure.
  Review configuration and usage details for Runpod Flash.
---

# Initialize a Flash app project

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

The `flash init` command creates a new Flash project with a complete project structure, including example and , and configuration files. This gives you a working starting point for building Flash applications. Use `flash init` whenever you want to start a new Flash project, fully configured for you to run `flash dev` and `flash deploy`.

## Create a new project <a href="#create-a-new-project" id="create-a-new-project"></a>

Create a new project in a new directory:

```
flash init PROJECT_NAME
cd PROJECT_NAME

# If using uv:
uv run flash init PROJECT_NAME
```

Or initialize in your current directory:

```
flash init .

# If using uv:
uv run flash init .
```

## Project structure <a href="#project-structure" id="project-structure"></a>

`flash init` creates the following structure: PROJECT\_NAMElb\_worker.pygpu\_worker.pycpu\_worker.py.env.example.gitignorepyproject.tomlrequirements.txtREADME.md

### Key files <a href="#key-files" id="key-files"></a>

**lb\_worker.py**: An example load-balanced worker with HTTP routes. Contains `@Endpoint` functions with custom HTTP methods and paths (e.g., `POST /process`, `GET /health`). Creates one endpoint when deployed. **gpu\_worker.py**: An example GPU queue-based worker. Contains `@Endpoint` functions that run on GPU hardware. Provides `/runsync` route for job submission. Creates one endpoint when deployed. **cpu\_worker.py**: An example CPU queue-based worker. Contains `@Endpoint` functions that run on CPU-only instances. Provides `/runsync` route for job submission. Creates one endpoint when deployed. Each worker file defines a resource configuration and its associated functions. When you deploy, Flash creates one Serverless endpoint per unique resource configuration.

## Set up the project <a href="#set-up-the-project" id="set-up-the-project"></a>

After initialization, complete the setup:

```
# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Add your API key to .env
# RUNPOD_API_KEY=your_api_key_here
```

## Handle existing files <a href="#handle-existing-files" id="handle-existing-files"></a>

If you run `flash init` in a directory with existing files, Flash detects conflicts and prompts for confirmation:

```
File Conflicts Detected

Warning: The following files will be overwritten:
  • requirements.txt
  • gpu_worker.py
  • README.md
  • lb_worker.py
  • cpu_worker.py

Continue and overwrite these files? [y/N]:
```

Use `--force` to skip the prompt and overwrite files:

```
flash init . --force

# If using uv:
uv run flash init . --force
```

## Start developing <a href="#start-developing" id="start-developing"></a>

Once your project is set up:

```
# Start the development server
flash dev

# Open the API explorer
# http://localhost:8888/docs

# If using uv:
uv run flash dev
```

Make changes to your worker files, and the server reloads automatically. When you’re ready, deploy with:

```
flash deploy

# If using uv:
uv run flash deploy
```

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Customize your app](customize-your-flash-app.md) to add endpoints and modify configurations.
* [Test locally](test-flash-apps-locally.md) with `flash dev`.
* [Deploy to production](deploy-flash-apps-to-runpod.md) with `flash deploy`.
* [View the flash init reference](cli/init.md) for all options.

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/apps/initialize-project.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/apps/initialize-project" target="_blank">Raise issue</a>
