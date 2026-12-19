---
description: >-
  Learn how Runpod SDK apps and environments organize deployments, and manage
  them with the rp flash app and rp flash env commands.
---

# Apps and environments

Deployments in the Runpod SDK are organized in two levels: **apps** and **environments**.

## Apps <a href="#apps" id="apps"></a>

An app is a named group of resources, declared in code with `runpod.App`:

```
import runpod

app = runpod.App("inference")
```

Every resource you attach with `@app.queue`, `@app.api`, or `@app.task` belongs to that app. Resource names come from the function or class name unless you pass `name=`, and they must be unique within the app. The app is registered on Runpod the first time you deploy it. A project can define more than one app; `rp flash deploy` deploys every app it finds.

## Environments <a href="#environments" id="environments"></a>

An environment is an isolated deployment of an app, such as `dev`, `staging`, or `production`. Each environment has its own endpoints and runs its own build, so deploying to `staging` doesn’t affect `production`. Every app has a `default` environment. To deploy somewhere else, pass `--env`:

```
rp flash deploy                    # Deploys to the default environment
rp flash deploy --env staging      # Deploys to staging
rp flash deploy --env production   # Deploys to production
```

You can also set an app’s default environment in code with `runpod.App("inference", env="production")`.

### Common patterns <a href="#common-patterns" id="common-patterns"></a>

* **Single environment**: Deploy everything to `default`. Simple, with no separation between testing and production.
* **Multiple environments**: Deploy to `dev` while you work, `staging` for review, and `production` for users.

## Builds <a href="#builds" id="builds"></a>

Each deployment uploads a build: an artifact containing your code, its dependencies, and a manifest describing every resource. The environment then runs that build. Undeploying an environment removes its endpoints but keeps the app’s build history. See [Deploy an app](deploy-an-app.md#what-goes-into-a-build).

## Manage apps <a href="#manage-apps" id="manage-apps"></a>

```
rp flash app list              # List your apps
rp flash app get APP_NAME      # Show an app's details
rp flash app delete APP_NAME   # Delete an app
```

Add `--yes` to `delete` to skip the confirmation prompt.

## Manage environments <a href="#manage-environments" id="manage-environments"></a>

```
rp flash env list                     # List environments
rp flash env get ENVIRONMENT_NAME     # Show an environment
rp flash env add ENVIRONMENT_NAME     # Create an environment
rp flash env delete ENVIRONMENT_NAME  # Delete an environment
```

These commands use the app defined in the current directory. If the directory has more than one app, or none, pass `--app APP_NAME`. To remove an environment’s endpoints:

```
rp flash undeploy --env staging
```

`undeploy` deletes the environment’s endpoints and the environment itself. The app and its build history remain. If you leave out `--env`, it undeploys the `default` environment.

{% hint style="warning" %}
Deleting an app or environment can’t be undone. Volumes aren’t deleted and keep incurring storage charges. See [Storage](storage.md#billing).
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Deploy an app](deploy-an-app.md).
* [See the full CLI reference](rp-cli-reference.md).

Last modified on October 15, 2026<a href="https://github.com/runpod/docs/edit/main/sdk/apps/apps-and-environments.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/sdk/apps/apps-and-environments" target="_blank">Raise issue</a>
