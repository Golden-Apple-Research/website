# Provider authentication

<details open>

<summary>On this page</summary>



</details>

{% hint style="warning" %}
Do not store secrets in templates. Assume every user has cleartext access to every template.
{% endhint %}

The control plane's <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/data-sources/provisioner" target="_blank">provisioner</a> process needs to authenticate with other provider APIs to provision workspaces. There are two approaches to do this:

* Pass credentials to the provisioner as parameters.
* Preferred: Run the control plane in an environment that is authenticated with the provider.

We encourage the latter approach where supported:

* Simplifies the template.
* Keeps provider credentials out of Coder's database, making it a less valuable target for attackers.
* Compatible with agent-based authentication schemes, which handle credential rotation or guarantee the credentials are not written to disk.

Generally, you can set up an environment to provide credentials to Coder in these ways:

* A well-known location on disk. For example, `~/.aws/credentials` for AWS on Portable Operating System Interface (POSIX) systems.
* Environment variables.

It is usually sufficient to authenticate using the CLI or SDK for the provider before running Coder, but check the Terraform provider's documentation for details.

These platforms have Terraform providers that support authenticated environments:

* <a href="https://registry.terraform.io/providers/hashicorp/google/latest/docs" target="_blank">Google Cloud</a>
* <a href="https://registry.terraform.io/providers/hashicorp/aws/latest/docs" target="_blank">Amazon Web Services</a>
* <a href="https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs" target="_blank">Microsoft Azure</a>
* <a href="https://registry.terraform.io/providers/hashicorp/kubernetes/latest/docs" target="_blank">Kubernetes</a>
* <a href="https://registry.terraform.io/providers/kreuzwerker/docker/latest/docs" target="_blank">Docker</a>

## Use a remote Docker host for authentication <a href="#use-a-remote-docker-host-for-authentication" id="use-a-remote-docker-host-for-authentication"></a>

There are two ways to use a remote Docker host for authentication:

* Configure the Docker provider to use a <a href="https://registry.terraform.io/providers/kreuzwerker/docker/latest/docs#remote-hosts" target="_blank">remote host over SSH or Transmission Control Protocol (TCP)</a>.
* Run an [external provisioner](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md) on the remote docker host.

Other providers might also support authenticated environments. Check the <a href="https://registry.terraform.io/browse/providers" target="_blank">documentation of the Terraform provider</a> for details.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/extending-templates/provider-authentication.md" target="_blank">Edit on GitHub</a>
