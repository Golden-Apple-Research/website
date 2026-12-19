# Dev Containers

<details open>

<summary>On this page</summary>



</details>

Dev containers allow developers to define their development environment as code using the <a href="https://containers.dev/" target="_blank">Dev Container specification</a>. Configuration lives in a `devcontainer.json` file alongside source code, enabling consistent, reproducible environments.

By adopting dev containers, organizations can:

* **Standardize environments**: Eliminate "works on my machine" issues while still allowing developers to customize their tools within approved boundaries.
* **Scale efficiently**: Let developers maintain their own environment definitions, reducing the burden on platform teams.
* **Improve security**: Use hardened base images and controlled package registries to enforce security policies while enabling developer self-service.

Coder supports two approaches for running dev containers. Choose based on your infrastructure and workflow requirements.

{% hint style="success" %}
Nix flakes are an alternate way to handle dependency management. With Nix flakes, developers and template administrators define environments and manage dependencies at a much deeper level, without requiring a container runtime.

To learn how to use them in Coder with or without NixOS, visit the [Nix(OS)](../nix-os.md) page.
{% endhint %}

## Dev Containers Integration <a href="#dev-containers-integration" id="dev-containers-integration"></a>

The Dev Containers Integration uses the standard `@devcontainers/cli` and Docker to run containers inside your workspace. This is the recommended approach for most use cases.

**Best for:**

* Workspaces with Docker available (Docker-in-Docker or mounted socket)
* Dev container management in the Coder dashboard (discovery, status, rebuild)
* Multiple dev containers per workspace

[Configure Dev Containers Integration](configure-a-template-for-dev-containers/)

For user documentation, see the [Dev Containers user guide](../../../user-guides/dev-containers/).

## Envbuilder <a href="#envbuilder" id="envbuilder"></a>

{% hint style="warning" %}
Envbuilder is in **maintenance mode** with no new features planned.

The recommended way to use dev containers in Coder is the built-in [Dev Containers Integration](configure-a-template-for-dev-containers/). To find the best approach for your deployment, join our <a href="https://coder.com/community" target="_blank">community</a> to be guided towards the best approach.
{% endhint %}

Envbuilder transforms the workspace image itself from a `devcontainer.json`, rather than running containers inside the workspace. It does not require a Docker daemon.

**Best for:**

* Environments where Docker is unavailable or restricted
* Infrastructure-level control over image builds, caching, and security scanning
* Kubernetes-native deployments without privileged containers

[Configure Envbuilder](configure-a-template-for-dev-containers/envbuilder.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/integrations/devcontainers/index.md" target="_blank">Edit on GitHub</a>
