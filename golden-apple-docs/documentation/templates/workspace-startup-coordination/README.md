# Workspace startup coordination

Early Access

<details open>

<summary>On this page</summary>



</details>

We recommend using [declarative script ordering](../extend-templates/order-startup-and-shutdown-scripts.md) instead of `coder exp sync` to order whole startup and shutdown scripts.

As a template author, you can use the experimental `coder exp sync` commands to coordinate named units of work within startup scripts. You can mark a unit complete while its script continues other work.

{% hint style="info" %}
The `coder exp sync` commands are experimental and might change without notice.
{% endhint %}

## Why use this? <a href="#why-use-this" id="why-use-this"></a>

Use `coder exp sync` when another script needs only part of a startup script's work to finish. For example, a script can mark dependency installation complete, then continue building an application. Scripts that need the installed dependencies can proceed while the build runs.

## Quick start <a href="#quick-start" id="quick-start"></a>

For an existing `git-clone` unit that checks out a Node.js project at `~/app`, add these commands to a startup script:

```
set -e

coder exp sync want install-dependencies git-clone
coder exp sync start install-dependencies
cd ~/app
npm ci
coder exp sync complete install-dependencies

npm run build
```

The script waits for `git-clone` to complete before installing dependencies. After installation succeeds, it marks `install-dependencies` complete and continues with `npm run build`. Other scripts that depend on `install-dependencies` can proceed without waiting for the build to finish.

For more information, refer to the [usage documentation](/broken/pages/214aa29d035abb513f960a6ee3e48c8ab122696d), [troubleshooting documentation](/broken/pages/df01f343c872a067a524f48a973f654d2a78bbc5), or view our [examples](workspace-startup-coordination-examples.md).

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/startup-coordination/index.md" target="_blank">Edit on GitHub</a>
