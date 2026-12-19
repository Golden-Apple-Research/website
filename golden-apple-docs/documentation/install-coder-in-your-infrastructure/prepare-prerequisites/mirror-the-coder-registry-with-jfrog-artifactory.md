# Mirror the Coder Registry with JFrog Artifactory

<details>

<summary>On this page</summary>



</details>

This guide shows you how to use JFrog Artifactory to mirror the <a href="https://registry.coder.com/" target="_blank">Coder Registry</a> for air-gapped or restricted network deployments.

By configuring Artifactory as a Remote Terraform Repository, you can:

* **Proxy and cache** all Coder modules automatically
* **Keep modules updated** without manual synchronization
* **Support offline access** once modules are cached

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* JFrog Artifactory instance (Cloud or self-hosted)
* Admin access to create repositories
* Artifactory user token for Terraform authentication

## Create the Remote Terraform Repository <a href="#step-1-create-the-remote-terraform-repository" id="step-1-create-the-remote-terraform-repository"></a>

1. In Artifactory, go to **Administration > Repositories > Remote**
2. Select **New Remote Repository** and select **Terraform** as the package type
3.  Configure the repository with these settings:

    | Setting                | Value                        |
    | ---------------------- | ---------------------------- |
    | Repository Key         | `coder-registry`             |
    | URL                    | `https://registry.coder.com` |
    | Terraform Registry URL | `https://registry.coder.com` |
4. Select **Create Remote Repository**

## Verify the Repository Configuration <a href="#step-2-verify-the-repository-configuration" id="step-2-verify-the-repository-configuration"></a>

Test that Artifactory can proxy the Coder registry by querying the module versions API:

```
curl -u '<username>:<token>' \
  'https://<your-artifactory-host>/artifactory/api/terraform/coder-registry/v1/modules/coder/code-server/coder/versions'
```

You should see a JSON response listing all available versions of the `code-server` module.

## Configure Terraform CLI <a href="#step-3-configure-terraform-cli" id="step-3-configure-terraform-cli"></a>

Create or update your Terraform CLI configuration file to use Artifactory.

On Linux/macOS, create `~/.terraformrc`. On Windows, create `%APPDATA%\terraform.rc`.

```
host "<your-artifactory-host>" {
  services = {
    "modules.v1" = "https://<your-artifactory-host>/artifactory/api/terraform/coder-registry/v1/modules/"
  }
}

credentials "<your-artifactory-host>" {
  token = "<your-artifactory-token>"
}
```

Replace:

* `<your-artifactory-host>` with your Artifactory hostname (for example, `artifactory.example.com` or `mycompany.jfrog.io`)
* `<your-artifactory-token>` with your Artifactory access token with read permissions to the `coder-registry` repository

{% hint style="info" %}
The `host` block with `services` is required because Artifactory's global service discovery endpoint doesn't include the repository name in the modules path. This explicitly tells Terraform where to find modules in your specific repository.
{% endhint %}

## Update Template Module Sources <a href="#step-4-update-template-module-sources" id="step-4-update-template-module-sources"></a>

Update your Coder templates to use Artifactory instead of the public registry:

```
# Before: Direct from Coder registry
module "code-server" {
  source   = "registry.coder.com/coder/code-server/coder"
  version  = "1.4.2"
  agent_id = coder_agent.main.id
}

# After: Through Artifactory mirror
module "code-server" {
  source   = "https://<your-artifactory-host>/coder/code-server/coder"
  version  = "1.4.2"
  agent_id = coder_agent.main.id
}
```

## Configure the control plane or provisioners <a href="#step-5-configure-the-control-plane-or-provisioners" id="step-5-configure-the-control-plane-or-provisioners"></a>

For Coder to use the Artifactory mirror, configure the Terraform CLI on your control plane or external provisioners.

{% tabs %}
{% tab title="Kubernetes Deployment" %}
Create a secret with the Terraform configuration:

```
kubectl create secret generic terraform-config \
  --from-file=.terraformrc=./terraformrc \
  -n coder
```

Update your Helm values:

```
coder:
  volumes:
    - name: terraform-config
      secret:
        secretName: terraform-config
  volumeMounts:
    - name: terraform-config
      mountPath: /home/coder/.terraformrc
      subPath: .terraformrc
      readOnly: true
  env:
    - name: TF_CLI_CONFIG_FILE
      value: /home/coder/.terraformrc
```
{% endtab %}

{% tab title="Docker Deployment" %}
Mount the `.terraformrc` file into the Coder container:

```
# docker-compose.yaml
services:
  coder:
    volumes:
      - ./terraformrc:/home/coder/.terraformrc:ro
    environment:
      TF_CLI_CONFIG_FILE: /home/coder/.terraformrc
```
{% endtab %}
{% endtabs %}

## Point the template builder at your mirror <a href="#step-6-point-the-template-builder-at-your-mirror" id="step-6-point-the-template-builder-at-your-mirror"></a>

The [template builder](../../templates/creating-templates.md) resolves module sources against `registry.coder.com` by default. To make it generate module source paths that point at your Artifactory mirror instead, set the `CODER_TEMPLATE_BUILDER_REGISTRY_URL` environment variable on your control plane:

```
CODER_TEMPLATE_BUILDER_REGISTRY_URL=<your-artifactory-host>
```

The value is a bare host, optionally with a port (for example, `artifactory.example.com` or `mycompany.jfrog.io:8443`). A leading `http(s)://` scheme and trailing slash are stripped, and a path, query, fragment, or credentials is rejected at server start.

Without this variable, the template builder still requires outbound access to `registry.coder.com`. For fully air-gapped deployments that cannot set a mirror, disable the builder instead with `CODER_DISABLE_TEMPLATE_BUILDER=true`. See [Air-gapped Deployments](air-gapped-deployments.md#template-builder) for details.

## Caching Behavior <a href="#caching-behavior" id="caching-behavior"></a>

Artifactory uses **lazy caching**, meaning modules are cached on first request. For fully air-gapped deployments, pre-warm the cache while connected to the internet:

1. Create a test template that references all modules you need
2. Run `terraform init` to trigger downloads
3. Verify modules appear in Artifactory under `coder-registry-cache`

Once cached, modules remain available even without internet connectivity.

## Supported Namespaces <a href="#supported-namespaces" id="supported-namespaces"></a>

The Artifactory mirror supports all namespaces from the Coder registry:

| Namespace    | Description               | Example Module                     |
| ------------ | ------------------------- | ---------------------------------- |
| `coder`      | Official Coder modules    | `code-server`, `jetbrains-gateway` |
| `coder-labs` | Experimental modules      | `cursor-cli`, `copilot`            |
| Community    | Third-party contributions | Various                            |

All modules use the same source format:

```
source = "<your-artifactory-host>/<namespace>/<module>/coder"
```

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Module not found errors <a href="#module-not-found-errors" id="module-not-found-errors"></a>

Verify your `.terraformrc` includes both the `host` block with `services` and the `credentials` block. The `host.services` configuration is required for Artifactory.

### 401 Unauthorized errors <a href="#id-401-unauthorized-errors" id="id-401-unauthorized-errors"></a>

Check that your Artifactory token is valid and has read access to the `coder-registry` repository.

### Modules not caching <a href="#modules-not-caching" id="modules-not-caching"></a>

Make sure the remote repository URL is set to `https://registry.coder.com` and not other paths.

## Next Steps <a href="#next-steps" id="next-steps"></a>

* <a href="https://registry.coder.com/modules" target="_blank">Coder Module Registry</a>
* <a href="https://jfrog.com/help/r/jfrog-artifactory-documentation/terraform-opentofu-and-terraform-backend-repositories" target="_blank">JFrog Terraform Registry Documentation</a>
* [Air-gapped Deployments](air-gapped-deployments.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/prepare/registry-mirror.md" target="_blank">Edit on GitHub</a>
