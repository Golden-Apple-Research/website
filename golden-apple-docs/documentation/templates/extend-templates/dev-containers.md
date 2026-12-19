# Dev Containers

Dev containers extend your template with containerized development environments, allowing developers to work in consistent, reproducible setups defined by `devcontainer.json` files.

Coder's Dev Containers Integration uses the standard `@devcontainers/cli` and Docker to run containers inside workspaces.

For setup instructions, see [Dev Containers Integration](../../administration/integrations/dev-containers/configure-a-template-for-dev-containers/).

{% hint style="success" %}
Nix flakes are an alternate way to handle dependency management. With Nix flakes, developers and template administrators define environments and manage dependencies at a much deeper level, without requiring a container runtime.

To use them in Coder with or without NixOS, consult the [Nix(OS)](../../administration/integrations/nix-os.md) page.
{% endhint %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/extending-templates/devcontainers.md" target="_blank">Edit on GitHub</a>
