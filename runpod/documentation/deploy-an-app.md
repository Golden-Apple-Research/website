---
description: >-
  Deploy a Runpod SDK app with rp flash deploy: what goes into the build, ignore
  rules, size limits, Python versions, and how to call deployed resources.
---

# Deploy an app

When your app works in a [dev session](dev-sessions.md), deploy it to create long-running endpoints:

```
rp flash deploy
```

The command finds every app in the current directory, builds an artifact for each one, uploads it, and creates or updates the endpoints in the target environment. When it finishes, it lists every resource in the app. Queue and API resources show a link to their endpoint. Tasks show as registered, because each task call provisions its own Pod. To deploy a different directory, pass it as an argument: `rp flash deploy path/to/project`.

## Options <a href="#options" id="options"></a>

| Flag               | Description                                                                                                                                                             |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--env`, `-e`      | The environment to deploy to. Defaults to the app’s environment, which is `default` unless you set `env=` on `runpod.App`.                                              |
| `--python-version` | The worker Python version used to pick dependency wheels: 3.11 to 3.14. Defaults to the Python running the CLI.                                                         |
| `--exclude`        | A comma-separated list of packages to leave out of the artifact, for example `--exclude scipy,pandas`. Excluded packages must already be installed in the worker image. |
| `--build-only`     | Builds the artifact without deploying it, and writes `APP_NAME-artifact.tar.gz` to the current directory. Use it to check what’s included.                              |

## What goes into a build <a href="#what-goes-into-a-build" id="what-goes-into-a-build"></a>

Each build artifact contains:

* **Your project’s source files**, filtered by the [ignore rules](deploy-an-app.md#ignore-rules).
* **Your dependencies**, collected from the project’s `requirements.txt` and every resource’s `dependencies` list, and installed for Linux x86\_64 workers.
* **A manifest** describing every resource and its configuration.

You don’t build container images. Resources run on Runpod’s runtime images, which unpack the artifact and run your code. On the built-in GPU images, `torch`, `torchvision`, `torchaudio`, and `triton` are already installed, so they’re left out of the artifact automatically. If you use a custom `image`, every dependency is included unless you exclude it.

### Size limit <a href="#size-limit" id="size-limit"></a>

The artifact can be up to 1,500 MB. If it’s larger, the build fails. To shrink it, exclude large packages that your worker image already provides with `--exclude`, or leave out project files with `.runpodignore`.

## Ignore rules <a href="#ignore-rules" id="ignore-rules"></a>

The SDK uses Git-style ignore patterns to decide which project files go into the artifact. It applies them in this order, with later rules taking precedence:

1. **Default exclusions** for virtual environments (`.venv/`, `venv/`, `env/`), caches (`__pycache__/`, `*.pyc`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`), `node_modules/`, `.DS_Store`, `*.tar.gz` archives, and tests (`tests/`, `test/`, `test_*.py`, `*_test.py`).
2. **Your project’s `.gitignore` files.** A `.gitignore` in a subdirectory overrides its parents for that subtree. Global and parent-directory Git ignores aren’t read.
3. **A `.runpodignore` file** at the project root.

To include a file that an earlier rule excludes, add a negation pattern such as `!data/sample.csv`. If a parent directory is excluded, re-include the directory before its files. Symlinks are never included.

### Files that are always excluded <a href="#files-that-are-always-excluded" id="files-that-are-always-excluded"></a>

These paths are left out of every artifact, and negation patterns can’t re-include them:

* `.env` files and variants such as `.env.local` and `prod.env`.
* Keys and certificates: `*.pem`, `*.key`, and SSH private keys such as `id_rsa` and `id_ed25519`.
* Credential directories and files: `.ssh`, `.aws`, `.azure`, `.kube`, `.docker/config.json`, `.netrc`, `.npmrc`, `.pypirc`, `.git-credentials`, `.boto`, and `service-account*.json`.
* Internal paths: `.git`, `.runpod`, `.flash`, and the root `env/` directory.

{% hint style="warning" %}
These safeguards match file names. They don’t scan file contents for secrets. Review a `--build-only` artifact before deploying, and pass credentials to workers with `env` and `runpod.Secret`.
{% endhint %}

## Call deployed resources <a href="#call-deployed-resources" id="call-deployed-resources"></a>

From another codebase, use `runpod.Queue`, `runpod.Api`, and `runpod.Task` to call resources in a deployed app by name:

```
import runpod

transcribe = runpod.Queue(app="media", name="transcribe")
result = transcribe.remote(audio_url="https://example.com/audio.mp3")

inference = runpod.Api(app="media", name="inference")
response = inference.post("/generate", {"prompt": "hi"})

train = runpod.Task(app="media", name="train")
job = train.spawn(steps=500)  # Use train.remote(...) to wait for the result
```

Each stub targets the `default` environment unless you pass `env=`. Arguments and results must be JSON-compatible. See [Arguments and return values](dev-sessions.md#arguments-and-return-values). From your machine, these calls use your account credentials from `rp login` or `RUNPOD_API_KEY`, so they can reach any app that your API key has permission to call.

### Calls from deployed workers <a href="#calls-from-deployed-workers" id="calls-from-deployed-workers"></a>

Deployed workers don’t receive your API key. Runpod issues each endpoint and task Pod its own runtime credentials, and the SDK uses them for calls the worker makes to other resources. With these credentials, a deployed worker can call only resources in its own app and environment. This applies to `.remote()` calls on your resources and to `runpod.Queue`, `runpod.Api`, and `runpod.Task` stubs. A call to another app or environment fails. Because Runpod sets these credentials, your resources can’t use some environment variable names. See [env](resource-parameters.md#env). You can also call a deployed queue endpoint by ID with the [endpoint client](runpod-python-sdk.md#endpoint-client), or send HTTP requests to it directly. See [Send API requests](https://docs.runpod.io/serverless/endpoints/send-requests).

## If a deployment fails <a href="#if-a-deployment-fails" id="if-a-deployment-fails"></a>

A deployment that fails partway through doesn’t leave your environment half updated. After it uploads the build, `rp flash deploy` saves the current settings of every endpoint it’s about to update. If activating the build or deploying an endpoint fails after that, the command rolls back what it already changed and then stops:

* It restores the environment’s previous build.
* It restores updated endpoints to their saved settings.
* It deletes endpoints it created during this run.
* If the run created the environment, it deletes the environment.

The output names the step that failed and the error, for example:

```
Error: Couldn't deploy 'transcribe': quota exceeded
Best-effort rollback completed.
```

Pressing Ctrl-C during the deployment also rolls back. Let the rollback finish: pressing Ctrl-C again stops it, and the command lists what it restored before it stopped. Network volumes and global volumes that the run created aren’t deleted, because they may hold data that other resources share. The output lists them under `New storage retained:`. Check them in the Runpod console and delete only the ones you don’t use, because they keep incurring storage charges. A rollback can be incomplete if one of its steps fails or another deployment changed the environment in the meantime. The output then shows `Rollback incomplete:` and lists each endpoint or build it couldn’t restore. Inspect the environment and fix any remaining endpoints, because their workers can still incur charges:

```
rp flash env get ENVIRONMENT_NAME --app APP_NAME
```

## Update and remove a deployment <a href="#update-and-remove-a-deployment" id="update-and-remove-a-deployment"></a>

To deploy new code, run `rp flash deploy` again with the same environment. If you removed a resource from your app, the command deletes its endpoint after the new deployment succeeds. If that deletion fails, the new deployment stays in place, and the error names the endpoint that wasn’t removed. To remove an environment’s endpoints, run:

```
rp flash undeploy --env ENVIRONMENT_NAME
```

See [Apps and environments](apps-and-environments.md).

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Organize deployments with environments](apps-and-environments.md).
* [See every rp flash deploy option](rp-cli-reference.md#rp-flash-deploy).

Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/sdk/apps/deploy.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/sdk/apps/deploy" target="_blank">Raise issue</a>
