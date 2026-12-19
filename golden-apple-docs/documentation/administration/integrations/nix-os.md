# Nix(OS)

Early Access

<details open>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Nix(OS) support is in alpha as an [early access](../../reference/feature-stages.md#early-access-features) feature. Expect breaking changes, and report issues on <a href="https://github.com/coder/registry/issues" target="_blank">GitHub</a>.
{% endhint %}

<a href="https://nixos.org/" target="_blank">Nix</a> defines development environments as code via <a href="https://nix.dev/concepts/flakes" target="_blank">flakes</a> committed to Git. Flakes declare the tools a project needs and their configuration, and a flake's `flake.lock` pins every dependency. On NixOS, flakes can even set OS-level settings, so every workspace builds the same environment.

Nix and NixOS solve different problems, and you can use either or both, in containers or VMs:

* **Nix develop shells for each repository's tech stack**: **developers** declare the languages and tools a project needs in a dev shell in the project's repository. Nix runs on your existing base image, such as Debian or Ubuntu, so the template doesn't change when a project's stack does. This is the closest equivalent to a `devcontainer.json`.
* **NixOS for the template's base image**: **template administrators** define the workspace operating system, including system packages, services, and users, in a flake instead of maintaining an image.

The two can combine: a NixOS template can also open each repository's dev shell.

## Why Nix instead of Dev Containers <a href="#why-nix-instead-of-dev-containers" id="why-nix-instead-of-dev-containers"></a>

* **Reproducible**: `flake.lock` pins every package, so workspaces resolve identical versions.
* **Flexible**: environments come from the flake and work in VMs, containers, or even locally, unlike Dev Containers, which require container-based workflows.
* **Configurability**: package options and settings live in your flake, so you can declaratively manage more than dependencies (for example, kernel versions and modules, partition schemes, VS Code settings and extensions, and desktop environment configuration).
* **Fast updates**: packages come from centralized binary caches (such as `cache.nixos.org`), and the Nix store can persist across workspace restarts.
* **Safe changes (NixOS)**: a configuration that fails to build leaves the running system unchanged, and you can roll back to a previous generation.

## Nix develop shells (repository/project level, for developers) <a href="#nix-develop-shells-repositoryproject-level-for-developers" id="nix-develop-shells-repositoryproject-level-for-developers"></a>

Add the <a href="https://registry.coder.com/modules/coder-labs/nix" target="_blank">Nix(OS) module</a> to any template whose image already has Nix installed. It adds a **Nix Develop** app and prebuilds the project's dev shell at workspace startup:

```
module "nix" {
  source   = "registry.coder.com/coder-labs/nix/coder"
  version  = "1.0.0"
  agent_id = coder_agent.main.id

  # This is the important Nix Develop-specific part
  develop  = { enabled = true, path = "~/project" }
}
```

{% hint style="warning" %}
The module does not install Nix and assumes it is available in the `PATH`. If you aren't running NixOS, include it in your image.

To install the `nix` CLI, you can use the official <a href="https://nixos.org/download/" target="_blank">Nix</a> installer, or the installer for the <a href="https://lix.systems/install/" target="_blank">Lix</a> Nix fork, for a more modern experience.
{% endhint %}

## NixOS (template level, for administrators) <a href="#nixos-template-level-for-administrators" id="nixos-template-level-for-administrators"></a>

A NixOS template boots each workspace from a NixOS VM image and applies the provided flake (`nixos.flake_ref`) via `nixos-rebuild switch` before the Coder agent starts. It works on any infrastructure that can boot NixOS and run a script as root at boot, for example through cloud-init or instance user data. Specifics depend on your cloud provider.

To build a NixOS template:

1.  Write or modify your existing flake with a specific `nixosConfigurations` entry for your Coder workspaces. The <a href="https://github.com/coder/nixos-example-flake" target="_blank">example flake</a> is a good starting point.

    If you are building your own flake, import <a href="https://github.com/coder/nixos-modules" target="_blank">`github:coder/nixos-modules`</a>, which runs the Coder agent as a systemd unit and creates the workspace user, then add your platform's hardware configuration.
2.  Add the <a href="https://registry.coder.com/modules/coder-labs/nix" target="_blank">Nix(OS) module</a> to your template and point it at your flake:

    ```
    module "nix" {
      source   = "registry.coder.com/coder-labs/nix/coder"
      version  = "1.0.0"
      agent_id = coder_agent.main.id

      # This is the important NixOS-specific part
      nixos = {
        flake_ref  = "https://github.com/example-org/workspace-flake"
        flake_attr = "my-workspace"
      }
    }
    ```
3. Pass the module's `boot_script` output (for example, `module.nix.boot_script`) to your platform's boot hook (for example, cloud-init) so it runs as root before the agent starts. The boot hook must also hand the agent token to the agent unit, as described in <a href="https://github.com/coder/nixos-modules#the-agent-handoff" target="_blank">the agent handoff</a>.

Rebuild logs are written to `/var/log/coder-nixos/rebuild-latest.log` in the workspace.

{% hint style="success" %}
This can be tricky for new Coder administrators. If you're stuck or want to share feedback, join our <a href="https://coder.com/community" target="_blank">community</a> for help.
{% endhint %}

### Ready-made templates <a href="#ready-made-templates" id="ready-made-templates"></a>

These registry templates wire up NixOS for a specific platform. Use them directly, or as a reference for your own template.

The Coder team is actively working on adding new templates to the registry, but feel free to <a href="https://github.com/coder/registry" target="_blank">contribute</a>.

#### AWS EC2 <a href="#aws-ec2" id="aws-ec2"></a>

The <a href="https://registry.coder.com/templates/coder-labs/aws-nixos" target="_blank">AWS Elastic Compute Cloud (EC2) NixOS</a> template runs each workspace as a NixOS virtual machine on EC2. Rebuild progress streams to the **NixOS** log in the workspace dashboard. Its `flake_attr` supports `$ARCH`, which the template replaces with `x86_64` or `aarch64` to match the instance type.

1. Fork the <a href="https://github.com/coder/nixos-example-flake" target="_blank">example flake</a>, edit `configuration.nix`, and commit your changes with `flake.lock`.
2. Create a template from <a href="https://registry.coder.com/templates/coder-labs/aws-nixos" target="_blank">AWS EC2 (NixOS)</a> and set `flake_ref` to your fork's Git URL.
3. Create a workspace.

See the template README for prerequisites and limitations.

## Caching <a href="#caching" id="caching"></a>

### Binary caches <a href="#binary-caches" id="binary-caches"></a>

Nix downloads prebuilt packages from binary caches (`cache.nixos.org` by default) instead of building them in the workspace. Public caches are shared infrastructure and don't have every package, so some packages still build locally. We recommend setting up your own cache server in each region where you are deploying workspaces to make sure you get the fastest download speeds possible.

To add your own cache, set `extra-substituters` and `extra-trusted-public-keys` in the module's <a href="https://registry.coder.com/modules/coder-labs/nix#nix-settings" target="_blank">Nix settings</a>. To replace the default caches instead, set `substituters` and `trusted-public-keys`.

On NixOS, also set these options in your flake's `nix.settings` so they apply beyond the boot rebuild.

To host your own cache for faster download speeds and full coverage of packages, follow the nix.dev <a href="https://nix.dev/tutorials/nixos/binary-cache-setup.html" target="_blank">binary cache tutorial</a>. Its <a href="https://nix.dev/tutorials/nixos/binary-cache-setup.html#alternatives" target="_blank">Alternatives</a> section lists ready-made options, such as hosted and S3-backed caches.

### Other <a href="#other" id="other"></a>

Other caching methods are available, such as prebuilding your Nix image in continuous integration (CI) (if you use containers) or using a base disk that you refresh frequently.

If you are looking for the most time-efficient way to improve startup times, set up a local binary cache server first, then combine it with other improvements later.

In most cases, having a binary cache server is preferable either way, because users will still be fetching their own packages (through `nix develop` or otherwise).

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/integrations/nix.md" target="_blank">Edit on GitHub</a>
