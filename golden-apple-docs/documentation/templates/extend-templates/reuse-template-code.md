# Reuse template code

<details open>

<summary>On this page</summary>



</details>

To reuse code across different Coder templates, such as common scripts or resource definitions, we suggest using <a href="https://developer.hashicorp.com/terraform/language/modules" target="_blank">Terraform Modules</a>.

You can store these modules externally from your Coder deployment, like in a git repository or a Terraform registry. This example shows how to reference a module from your template:

```
data "coder_workspace" "me" {}

module "coder-base" {
  source = "github.com/my-organization/coder-base"

  # Modules take in variables and can provision infrastructure
  vpc_name            = "devex-3"
  subnet_tags         = { "name": data.coder_workspace.me.name }
  code_server_version = "4.14.1"
}

resource "coder_agent" "dev" {
  # Modules can provide outputs, such as helper scripts
  startup_script=<<EOF
  #!/bin/sh
  ${module.coder-base.code_server_install_command}
  EOF
}
```

Learn more about <a href="https://developer.hashicorp.com/terraform/language/modules" target="_blank">creating modules</a> and <a href="https://developer.hashicorp.com/terraform/language/modules/sources" target="_blank">module sources</a> in the Terraform documentation.

## Coder modules <a href="#coder-modules" id="coder-modules"></a>

Coder publishes plenty of modules that can be used to simplify some common tasks across templates. Some of the modules we publish are,

1. <a href="https://registry.coder.com/modules/coder/code-server" target="_blank">`code-server`</a> and <a href="https://registry.coder.com/modules/coder/vscode-web" target="_blank">`vscode-web`</a>
2. <a href="https://registry.coder.com/modules/coder/git-clone" target="_blank">`git-clone`</a>
3. <a href="https://registry.coder.com/modules/coder/dotfiles" target="_blank">`dotfiles`</a>
4. <a href="https://registry.coder.com/modules/coder/jetbrains" target="_blank">`jetbrains`</a>
5. <a href="https://registry.coder.com/modules/coder/jfrog-oauth" target="_blank">`jfrog-oauth`</a> and <a href="https://registry.coder.com/modules/coder/jfrog-token" target="_blank">`jfrog-token`</a>
6. <a href="https://registry.coder.com/modules/coder/vault-github" target="_blank">`vault-github`</a>

For a full list of available modules, check <a href="https://registry.coder.com/modules" target="_blank">Coder module registry</a>.

## AI agent modules <a href="#ai-agent-modules" id="ai-agent-modules"></a>

A template can install a terminal-based coding agent, such as Claude Code or Codex, in every workspace it creates. In the [template builder](../creating-templates.md#template-builder), filter the **Select modules** step by the **AI Agent** category and select the agent. To add an agent to a template you edit by hand, add the agent's module to the template's Terraform:

```
module "claude-code" {
  source   = "registry.coder.com/coder/claude-code/coder"
  version  = "~> 5.2"
  agent_id = coder_agent.main.id
}
```

Each agent module accepts its own authentication and configuration variables. Visit the module's page in the <a href="https://registry.coder.com/modules" target="_blank">Coder Registry</a> for the full list. To let developers use a Claude subscription with Claude Code, refer to [Sign in to Claude Code with a Claude subscription](../../user-guides/access-your-workspace/sign-in-to-claude-code-with-a-claude-subscription.md).

To delegate work to an agent that runs in the Coder control plane instead of in the workspace, use [Coder Agents](../../coder-agents/).

## Module caching <a href="#module-caching" id="module-caching"></a>

Module caching is enabled by default for all templates. When you publish a new template version, Coder runs `terraform init` to resolve every module the template references, then archives the resulting `.terraform/modules` directory and stores it alongside that template version. On every subsequent workspace build, Coder provisioners reuse this cached archive instead of re-fetching modules from their original sources (a git repository, the Coder registry, or another Terraform registry). This avoids redundant network and disk I/O on each build and prevents build failures caused by a module source being slow or temporarily unavailable.

Coder limits cached module archives to 20 MB per template version. If your modules exceed this limit, some are skipped and unavailable for [parameter](parameters/troubleshoot-parameters.md#module-not-loaded-errors) evaluation, though builds still fetch the skipped modules directly. Template versions published before Coder started archiving modules have no cache at all, which produces the same ["Module not loaded"](parameters/troubleshoot-parameters.md#module-not-loaded-errors) warnings for every module in the workspace creation form. Publishing a new template version fixes this.

To force Coder to re-download modules on every workspace build instead of using the cached archive, select **Disable Terraform module caching** in a template's **Settings** > **General** page, or set `disable_module_cache` to `true` with the [templates API](/broken/pages/248d46495df2a1cc2a9cdea942d9f0f03ac96d91#update-template-settings-by-id).

{% hint style="warning" %}
Disabling module caching makes workspace builds slower and less predictable, since Terraform re-resolves and downloads every module on each build. Builds also stop reusing the [provider lock file](../../user-guides/speed-up-your-coder-templates-and-workspaces.md#template-lock-file) that Coder keeps when you publish the template version. This isn't recommended for production templates.
{% endhint %}

## Offline installations <a href="#offline-installations" id="offline-installations"></a>

In offline and restricted deployments, there are three ways to fetch modules.

1. Artifactory Remote Terraform Repository (Recommended)
2. Artifactory Local Repository (manual publishing)
3. Private git repository

### Artifactory Remote Terraform Repository (Recommended) <a href="#artifactory-remote-terraform-repository-recommended" id="artifactory-remote-terraform-repository-recommended"></a>

Configure Artifactory as a **Remote Terraform Repository** that proxies and caches the Coder registry. This approach provides automatic updates and requires no manual synchronization.

See [Mirror the Coder Registry with JFrog Artifactory](../../install-coder-in-your-infrastructure/prepare-prerequisites/mirror-the-coder-registry-with-jfrog-artifactory.md) for complete setup instructions.

### Artifactory Local Repository <a href="#artifactory-local-repository" id="artifactory-local-repository"></a>

Air-gapped users can clone the <a href="https://github.com/coder/registry/" target="_blank">coder/registry</a> repo and publish a <a href="https://jfrog.com/help/r/jfrog-artifactory-documentation/terraform-opentofu-and-terraform-backend-repositories" target="_blank">local terraform module repository</a> to resolve modules via <a href="https://jfrog.com/artifactory/" target="_blank">Artifactory</a>.

1. Create a local-terraform-repository with name `coder-modules-local`
2. Create a virtual repository with name `tf`
3.  Follow the below instructions to publish coder modules to Artifactory

    ```
    git clone https://github.com/coder/registry
    cd registry/registry/coder/modules
    jf tfc
    jf tf p --namespace="coder" --provider="coder" --tag="1.0.0"
    ```
4. Generate a token with access to the `tf` repo and set an `ENV` variable `TF_TOKEN_example.jfrog.io="XXXXXXXXXXXXXXX"` on the Coder provisioner.
5.  Create a file `.terraformrc` with following content and mount at `/home/coder/.terraformrc` within the Coder provisioner.

    ```
    provider_installation {
      direct {
          exclude = ["registry.terraform.io/*/*"]
      }
      network_mirror {
          url = "https://example.jfrog.io/artifactory/api/terraform/tf/providers/"
      }
    }
    ```
6.  Update module source as:

    ```
    module "module-name" {
      source = "example.jfrog.io/tf__coder/module-name/coder"
      version = "1.0.0"
      agent_id = coder_agent.example.id
      ...
    }
    ```

    Replace `example.jfrog.io` with your Artifactory URL

Based on the instructions <a href="https://jfrog.com/blog/tour-terraform-registries-in-artifactory/" target="_blank">here</a>.

#### Example template <a href="#example-template" id="example-template"></a>

We have an example template <a href="https://github.com/coder/coder/blob/release/2.40/examples/jfrog/remote/main.tf" target="_blank">here</a> that uses our <a href="https://github.com/coder/coder/blob/release/2.40/examples/jfrog/docker/main.tf" target="_blank">JFrog Docker</a> template as the underlying module.

### Private git repository <a href="#private-git-repository" id="private-git-repository"></a>

If you are importing a module from a private git repository, the control plane or [provisioner](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md) needs git credentials. Since this token will only be used for cloning your repositories with modules, it is best to create a token with access limited to the repository and no extra permissions. In GitHub, you can generate a <a href="https://docs.github.com/en/rest/overview/permissions-required-for-fine-grained-personal-access-tokens?apiVersion=2022-11-28" target="_blank">fine-grained token</a> with read only access to the necessary repos.

If you are running Coder on a VM, make sure that you have `git` installed and the `coder` user has access to the following files:

```
# /home/coder/.gitconfig
[credential]
  helper = store
```

```
# /home/coder/.git-credentials

# GitHub example:
https://your-github-username:your-github-pat@github.com
```

If you are running Coder on Docker or Kubernetes, `git` is pre-installed in the Coder image. However, you still need to mount credentials. This can be done via a Docker volume mount or Kubernetes secrets.

#### Pass git credentials in Kubernetes <a href="#pass-git-credentials-in-kubernetes" id="pass-git-credentials-in-kubernetes"></a>

First, create a `.gitconfig` and `.git-credentials` file on your local machine. You might want to do this in a temporary directory to avoid conflicting with your own git credentials.

Next, create the secret in Kubernetes. Be sure to do this in the same namespace that Coder is installed in.

```
export NAMESPACE=coder
kubectl apply -f - <<EOF
apiVersion: v1
kind: Secret
metadata:
  name: git-secrets
  namespace: $NAMESPACE
type: Opaque
data:
  .gitconfig: $(cat .gitconfig | base64 | tr -d '\n')
  .git-credentials: $(cat .git-credentials | base64 | tr -d '\n')
EOF
```

Then, modify Coder's Helm values to mount the secret.

```
coder:
  volumes:
    - name: git-secrets
      secret:
        secretName: git-secrets
  volumeMounts:
    - name: git-secrets
      mountPath: "/home/coder/.gitconfig"
      subPath: .gitconfig
      readOnly: true
    - name: git-secrets
      mountPath: "/home/coder/.git-credentials"
      subPath: .git-credentials
      readOnly: true
```

### Next steps <a href="#next-steps" id="next-steps"></a>

* JFrog's <a href="https://jfrog.com/help/r/jfrog-artifactory-documentation/terraform-opentofu-and-terraform-backend-repositories" target="_blank">Terraform Registry support</a>
* [Configuring the JFrog toolchain inside a workspace](/broken/pages/d63f653f3a9922869c1da4dc4427ce63555de3d3)
* <a href="https://registry.coder.com/modules" target="_blank">Coder Module Registry</a>

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/extending-templates/modules.md" target="_blank">Edit on GitHub</a>
