---
description: >-
  Initialize a Flash project with a FastAPI server, example GPU and CPU workers,
  configuration files, and a ready-to-run directory structure.
---

# init

{% hint style="warning" %}
The Flash CLI is now part of the `rp` CLI that ships with the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `flash` command from the `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](../overview.md). For new projects, use the [`rp` CLI](https://docs.runpod.io/sdk/cli). To see how `flash` commands map to `rp flash`, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash#step-2-update-your-cli-commands).
{% endhint %}

Create a new Flash project with a ready-to-use template structure including a FastAPI server, example GPU and CPU workers, and configuration files.

```
flash init PROJECT_NAME [OPTIONS]
```

## Example <a href="#example" id="example"></a>

Create a new project directory:

```
flash init PROJECT_NAME
cd PROJECT_NAME
pip install -r requirements.txt
flash dev
```

Initialize in the current directory:

```
flash init .
```

## Arguments <a href="#arguments" id="arguments"></a>

Name of the project directory to create. Use `.` to initialize in the current directory.

## Flags <a href="#flags" id="flags"></a>

Overwrite existing files if they already exist in the target directory.

## What it creates <a href="#what-it-creates" id="what-it-creates"></a>

The command creates the following project structure: PROJECT\_NAMElb\_worker.pygpu\_worker.pycpu\_worker.py.env.example.gitignorepyproject.tomlrequirements.txtREADME.mdAGENTS.mdCLAUDE.md

### Template contents <a href="#template-contents" id="template-contents"></a>

* **lb\_worker.py**: load-balanced endpoint with HTTP routes. Contains `@Endpoint` functions with custom HTTP methods and paths (e.g., `POST /process`, `GET /health`). Multiple routes can share the same endpoint.
* **gpu\_worker.py**: GPU queue-based endpoint. Contains an `@Endpoint` function that runs on GPU hardware. Provides `/run` or `/runsync` routes for job submission. Creates one Serverless endpoint when deployed.
* **cpu\_worker.py**: CPU queue-based endpoint. Contains an `@Endpoint` function that runs on CPU-only instances. Provides `/run` or `/runsync` routes for job submission. Creates one Serverless endpoint when deployed.
* **.env**: Template for environment variables including `RUNPOD_API_KEY`.

### AI coding agent files <a href="#ai-coding-agent-files" id="ai-coding-agent-files"></a>

Flash generates context files that help AI coding assistants (Claude Code, Cursor, GitHub Copilot, Codex, Aider, and others) use Flash correctly. These files tell agents to use Flash CLI commands instead of raw Runpod API calls.

| File        | Purpose                                                                            |
| ----------- | ---------------------------------------------------------------------------------- |
| `AGENTS.md` | CLI-first rules for AI coding tools (Cursor, Codex, Aider, Amp, Jules, and others) |
| `CLAUDE.md` | Symlink to `AGENTS.md` so Claude Code picks up the same rules                      |

Flash writes these files only when they don’t already exist. If you have your own `AGENTS.md` or `CLAUDE.md`, Flash leaves them alone.

{% hint style="success" %}
**Tools using other conventions:** GitHub Copilot reads `.github/copilot-instructions.md` and Cursor (legacy) reads `.cursorrules`. If you use those, symlink or copy `AGENTS.md`:

```
ln -s ../AGENTS.md .github/copilot-instructions.md
ln -s AGENTS.md .cursorrules
```
{% endhint %}

### Add agent files to existing projects <a href="#add-agent-files-to-existing-projects" id="add-agent-files-to-existing-projects"></a>

If you’ve already run `flash init`, add the agent files with:

```
python -c "from runpod_flash.rules import install_agent_files; from pathlib import Path; install_agent_files(Path.cwd())"
```

### Opt out <a href="#opt-out" id="opt-out"></a>

Delete `AGENTS.md`. Flash won’t re-create it.

## Next steps <a href="#next-steps" id="next-steps"></a>

After initialization:

1. Copy `.env.example` to `.env` (if needed) and add your `RUNPOD_API_KEY`.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the development server: `flash dev`
4. Open <a href="http://localhost:8888/docs" target="_blank">http://localhost:8888/docs</a> to explore the API.
5. Customize the workers for your use case.
6. Deploy with `flash deploy` when ready.

{% hint style="info" %}
This command only creates local files. It doesn’t interact with Runpod or create any cloud resources. Cloud resources are created when you run `flash dev` or `flash deploy`.
{% endhint %}

## Related commands <a href="#related-commands" id="related-commands"></a>

* [`flash dev`](dev.md) - Start the development server
* [`flash deploy`](deploy.md) - Build and deploy to Runpod

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/cli/init.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/cli/init" target="_blank">Raise issue</a>
