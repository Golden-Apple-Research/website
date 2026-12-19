# Envbuilder

<details open>

<summary>On this page</summary>



</details>

{% hint style="warning" %}
Envbuilder is in **maintenance mode** with no new features planned.

The recommended way to use dev containers in Coder is the built-in [Dev Containers Integration](./). To find the best approach for your deployment, join our <a href="https://coder.com/community" target="_blank">community</a> to be guided towards the best approach.
{% endhint %}

Envbuilder is an open-source tool that builds development environments from <a href="https://containers.dev/implementors/spec/" target="_blank">dev container</a> configuration files. Unlike the [Dev Containers integration](./), Envbuilder transforms the workspace image itself rather than running containers inside the workspace.

Envbuilder is well-suited for Kubernetes-native deployments without privileged containers, environments where Docker is unavailable or restricted, and workflows where administrators need infrastructure-level control over image builds, caching, and security scanning. For workspaces with Docker available, the [Dev Containers Integration](./) offers container management with dashboard visibility and multi-container support.

Dev containers provide developers with increased autonomy and control over their Coder cloud development environments.

By using dev containers, developers can customize their workspaces with tools pre-approved by platform teams in registries like [JFrog Artifactory](/broken/pages/d63f653f3a9922869c1da4dc4427ce63555de3d3). This simplifies workflows, reduces the need for tickets and approvals, and promotes greater independence for developers.

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

An administrator should construct or choose a base image and create a template that includes a `devcontainer_builder` image before a developer team configures dev containers.

## Devcontainer Features <a href="#devcontainer-features" id="devcontainer-features"></a>

<a href="https://containers.dev/implementors/features/" target="_blank">Dev container Features</a> allow owners of a project to specify self-contained units of code and runtime configuration that can be composed together on top of an existing base image. This is a good place to install project-specific tools, such as language-specific runtimes and compilers.

## Coder Envbuilder <a href="#coder-envbuilder" id="coder-envbuilder"></a>

<a href="https://github.com/coder/envbuilder/" target="_blank">Envbuilder</a> is an open-source project maintained by Coder that runs dev containers via Coder templates and your underlying infrastructure. Envbuilder can run on Docker or Kubernetes.

It is independently packaged and versioned from the centralized Coder open-source project. This means that Envbuilder can be used with Coder, but it is not required. It also means that dev container builds can scale independently of the Coder control plane and even run within a continuous integration and continuous delivery (CI/CD) pipeline.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Add an Envbuilder template](/broken/pages/231e4320b13ff4b7133acbb891000cf079f48f85)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/integrations/devcontainers/envbuilder/index.md" target="_blank">Edit on GitHub</a>
