# Templates

<details open>

<summary>On this page</summary>



</details>

Templates are written in <a href="https://developer.hashicorp.com/terraform/intro" target="_blank">Terraform</a> and define the underlying infrastructure that all Coder workspaces run on.

The [template builder](creating-templates.md#template-builder) is the recommended way to create templates. It guides you through selecting base infrastructure, adding modules, and configuring your template without writing Terraform.

## Learn the concepts <a href="#learn-the-concepts" id="learn-the-concepts"></a>

While templates are written in standard Terraform, it's important to learn the Coder-specific concepts behind templates. The best way to learn the concepts is by [creating a basic template from scratch](write-a-template-from-scratch.md). If you are unfamiliar with Terraform, see <a href="https://developer.hashicorp.com/terraform/tutorials" target="_blank">HashiCorp's Tutorials</a> for common cloud providers.

## Create a template <a href="#create-a-template" id="create-a-template"></a>

The fastest way to get started is with the [template builder](creating-templates.md#template-builder), which composes a working template from a base infrastructure template and optional registry modules. Starter templates for popular platforms (AWS, Kubernetes, Docker, and others) are available as base templates in the builder, or through the [CLI](creating-templates.md#cli).

## Extend templates <a href="#extend-templates" id="extend-templates"></a>

It's often necessary to extend the template to make it generally useful to end users. Common modifications are:

* Your image(s) (for example, a Docker image with languages and tools installed). Docs: [Image management](work-with-templates/image-management.md).
* Additional parameters (for example, disk size, instance type, or region). Docs: [Template parameters](extend-templates/parameters/).
* Additional IDEs (for example, JetBrains) or features (for example, dotfiles, Remote Desktop Protocol (RDP)). Docs: [Adding IDEs and features](extend-templates/).

Learn more about the various ways you can [extend your templates](extend-templates/).

## Best Practices <a href="#best-practices" id="best-practices"></a>

We recommend starting with a universal template that can be used for basic tasks. As your Coder deployment grows, you can create more templates to meet the needs of different teams.

* [Image management](work-with-templates/image-management.md): Learn how to create and publish images for use within Coder workspaces & templates.
* [Dev Containers integration](../administration/integrations/dev-containers/configure-a-template-for-dev-containers/): Enable native dev containers support using `@devcontainers/cli` and Docker.
* [Envbuilder](../administration/integrations/dev-containers/configure-a-template-for-dev-containers/envbuilder.md): Alternative approach for environments without Docker access.
* [Nix(OS)](../administration/integrations/nix-os.md): Define environments with Nix flakes, with or without NixOS.
* [Template hardening](extend-templates/resource-persistence.md#-bulletproofing): Configure your template to prevent certain resources from being destroyed (for example, user disks).
* [Manage templates with Ci/Cd pipelines](work-with-templates/template-change-management.md): Learn how to source control your templates and use GitOps to make sure template changes are reviewed and tested.
* [Permissions and Policies](permissions.md): Control who can access and modify your template.
* [External Workspaces](work-with-templates/external-workspaces.md): Learn how to connect your existing infrastructure to Coder workspaces.

{% hint style="warning" %}
Envbuilder is in **maintenance mode** with no new features planned.

The recommended way to use dev containers in Coder is the built-in [Dev Containers Integration](../administration/integrations/dev-containers/configure-a-template-for-dev-containers/). To find the best approach for your deployment, join the <a href="https://coder.com/community" target="_blank">Coder community</a> to be guided towards the best approach.
{% endhint %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/index.md" target="_blank">Edit on GitHub</a>
