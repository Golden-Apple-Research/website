# Creating templates

<details open>

<summary>On this page</summary>



</details>

Users with the `Template Administrator` role or above can create templates within Coder.

## From a starter template <a href="#from-a-starter-template" id="from-a-starter-template"></a>

In most cases, it is best to start with a starter template.

{% tabs %}
{% tab title="Template builder" %}
The template builder is the recommended way to create templates in Coder. It guides you through selecting a base infrastructure template, adding modules (IDEs, tools, integrations), and configuring your template, all without writing Terraform.

The template builder is enabled by default. When you select **New template** on the **Templates** page, the builder opens automatically for users with the Owner role. Users with the Template Admin role, and not the Owner role, get the starter templates page instead, where selecting a starter template opens that template in the builder.

The builder guides you through up to five steps:

1.  **Select base infrastructure**: Choose a starter template for your target platform (for example, Docker, AWS Elastic Compute Cloud (EC2), Kubernetes).

    Each base template provides a working foundation with the Coder agent pre-configured.

    <img src="https://coder.com/docs/images/templatebuilder_01_bases.png" alt="Select a base infrastructure template in the template builder" height="1248" width="2574">
2.  **Base template parameters** _(optional)_: If the selected base template declares configurable variables, you can supply values for them here.

    If the base template has no parameters, this step is skipped automatically.
3.  **Select modules**: Pick from a curated list of <a href="https://registry.coder.com/" target="_blank">registry modules</a> to add IDEs, AI agents, source control integrations, and other tools.

    Modules are grouped by category and filtered for compatibility with the selected base template's operating system. You can select multiple modules.

    <img src="https://coder.com/docs/images/templatebuilder_02_modules.png" alt="Select modules to add to your template" height="1374" width="2672">
4.  **Module settings** _(optional)_: Configure variables for the modules you selected.

    Required variables without defaults must be filled in before you can proceed. Modules that require secrets (such as API keys) display a notice that developers will be prompted for the value at workspace creation time.

    <img src="https://coder.com/docs/images/templatebuilder_03_module_customization.png" alt="Configure module settings" height="1376" width="2674">
5.  **Template customizations**: Set the template's display name, description, icon, and organization, then select **Create template**.

    <img src="https://coder.com/docs/images/templatebuilder_04_customizations.png" alt="Set template display name, description, and other metadata" height="1378" width="2654">

After you select **Create template**, Coder composes the Terraform configuration server-side, checks it by parsing it and running `terraform init` and `terraform plan`, and creates the template. The generated template is standard Terraform HashiCorp Configuration Language (HCL) that you can edit later through the dashboard or CLI.

{% hint style="info" %}
The template builder requires outbound access to `registry.coder.com` so that `terraform init` can resolve module sources. For air-gapped or restricted-egress deployments, visit [Air-gapped deployments](../install-coder-in-your-infrastructure/prepare-prerequisites/air-gapped-deployments.md#template-builder).
{% endhint %}

If you select modules that are known to conflict with each other, the builder displays a warning. Module conflicts do not block template creation, but you should review the warning before proceeding.

### Turn off the template builder <a href="#turn-off-the-template-builder" id="turn-off-the-template-builder"></a>

Operators can disable the template builder by setting the `CODER_DISABLE_TEMPLATE_BUILDER` environment variable or the `--disable-template-builder` server flag. When disabled, the **New template** button links to the starter templates page instead, and the `/api/v2/templatebuilder/*` endpoints return 404.

Deployments using a self-hosted module registry mirror can set `CODER_TEMPLATE_BUILDER_REGISTRY_URL` to point generated module source paths at the mirror instead of `registry.coder.com`. The value is a bare host, optionally with a port (for example `mirror.internal:8443`). A leading `http(s)://` scheme and trailing slash are stripped, and a path, query, fragment, or credentials is rejected at server start.

### Alternative creation methods <a href="#alternative-creation-methods" id="alternative-creation-methods"></a>

The template builder's first step also links to alternative creation paths:

* **Upload an existing template**: Upload a `.tar.gz` or `.zip` of Terraform files you have authored locally.
* **Start from scratch**: Follow the [template from scratch tutorial](write-a-template-from-scratch.md) to write Terraform by hand.
* **Browse community templates**: Browse the <a href="https://registry.coder.com/templates" target="_blank">Coder Registry</a> for community and official templates.
{% endtab %}

{% tab title="CLI" %}
You can use the [Coder CLI](/broken/pages/8e54795ed05150010824b9193ab347e4691898f1) to manage templates for Coder.

After [logging in](/broken/pages/5f253eb09ef0470d640903e01cefa9e811053a11) to your deployment, create a folder to store your templates:

```
# This snippet applies to macOS and Linux only
mkdir $HOME/coder-templates
cd $HOME/coder-templates
```

Use the [`templates init`](/broken/pages/6f2ddd36c5021e9e8dd9be1cf8728ade11eb51c5) command to pull a starter template:

```
coder templates init
```

After pulling the template to your local machine (for example, `aws-linux`), you can rename it:

```
# This snippet applies to macOS and Linux only
mv aws-linux universal-template
cd universal-template
```

Next, push it to Coder with the [`templates push`](/broken/pages/1bed56b49fa2ab824d5a604d3c25c6c421c5da6b) command:

```
coder templates push
```

If `templates push` fails, it is likely that Coder is not authorized to deploy infrastructure in the given location. Learn how to configure [provisioner authentication](../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

You can edit the metadata of the template such as the display name with the [`templates edit`](/broken/pages/6f82afbc2b7855aad64b69d9e5248861f212cfc0) command:

```
coder templates edit universal-template \
  --display-name "Universal Template" \
  --description "Virtual machine configured with Java, Python, Typescript, IntelliJ IDEA, and Ruby. Use this for starter projects. " \
  --icon "/emojis/2b50.png"
```
{% endtab %}

{% tab title="CI/CD" %}
Follow the [change management](work-with-templates/template-change-management.md) guide to manage templates via GitOps.
{% endtab %}
{% endtabs %}

## From an existing template <a href="#from-an-existing-template" id="from-an-existing-template"></a>

You can duplicate an existing template in your Coder deployment. This copies the template code and metadata, allowing you to make changes without affecting the original template.

{% tabs %}
{% tab title="Web UI" %}
After navigating to the page for a template, use the dropdown menu on the right to `Duplicate`.

<img src="../.gitbook/assets/duplicate menu.png" alt="Duplicate menu" height="837" width="1906">

Give the new template a name, icon, and description.

<img src="https://coder.com/docs/images/admin/templates/duplicate-page.png" alt="Duplicate page" height="1368" width="1902">

Press `Create template`. After the build, you will be taken to the new template page.

<img src="https://coder.com/docs/images/admin/templates/new-duplicate-template.png" alt="New template" height="1464" width="1893">
{% endtab %}

{% tab title="CLI" %}
First, make sure you are logged in to the control plane as a user with permissions to read and write permissions.

```
coder login
```

You can list the available templates with the following CLI invocation.

```
coder templates list
```

After identified the template you'd like to work from, clone it into a directory with a name you'd like to assign to the new modified template.

```
coder templates pull <template-name> ./<new-template-name>
```

Then, you can make modifications to the existing template in this directory and push them to the control plane using the `-d` flag to specify the directory.

```
coder templates push <new-template-name> -d ./<new-template-name>
```

You will then see your new template in the dashboard.
{% endtab %}
{% endtabs %}

## From scratch (advanced) <a href="#from-scratch-advanced" id="from-scratch-advanced"></a>

There might be cases where you want to create a template from scratch. You can use <a href="https://registry.terraform.io/" target="_blank">any Terraform provider</a> with Coder to create templates for additional clouds (for example, Hetzner, Alibaba) or orchestrators (VMware, Proxmox) that we do not provide example templates for.

Refer to the following resources:

* [Tutorial: Create a template from scratch](write-a-template-from-scratch.md)
* [Extending templates](extend-templates/): Features and concepts around templates (agents, parameters, variables, and so on)
* <a href="https://registry.coder.com/templates" target="_blank">Coder Registry</a>: Official and community templates for Coder
* <a href="https://registry.terraform.io/providers/coder/coder" target="_blank">Coder Terraform Provider Reference</a>

### Next steps <a href="#next-steps" id="next-steps"></a>

* [Extending templates](extend-templates/)
* [Managing templates](work-with-templates/)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/creating-templates.md" target="_blank">Edit on GitHub</a>
