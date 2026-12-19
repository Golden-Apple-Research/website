# Work with templates

<details>

<summary>On this page</summary>



</details>

You create and edit Coder templates as <a href="https://developer.hashicorp.com/terraform/intro" target="_blank">Terraform</a> configuration files (`.tf`) and any supporting files, like a README or configuration files for other services.

## Who creates templates? <a href="#who-creates-templates" id="who-creates-templates"></a>

The [Template Admin](../../administration/users/groups-and-roles.md#roles) role (and above) can create templates. End users, like developers, create workspaces from them. Templates can also be [managed with git](template-change-management.md), allowing any developer to propose changes to a template.

You can give different users and groups access to templates with [role-based access control](../permissions.md).

## Create templates <a href="#create-templates" id="create-templates"></a>

The [template builder](../creating-templates.md#template-builder) is the recommended way to create templates. It guides you through selecting a base infrastructure template, adding modules (IDEs, tools, integrations), and configuring template settings without writing Terraform.

Starter templates for common cloud providers (AWS, Azure) and orchestrators (Kubernetes, Docker) are available as base templates within the builder. You can modify the generated template to use your own images, Amazon Virtual Private Cloud (VPC), cloud credentials, and so on. Coder supports all Terraform resources and properties.

If you prefer to use Coder on the [command line](../../reference/command-line/), use `coder templates init` to pull a starter template, then `coder templates push` to upload it.

Coder starter templates are also available on our <a href="https://github.com/coder/coder/blob/release/2.40/examples/templates" target="_blank">GitHub repo</a>.

## Community Templates <a href="#community-templates" id="community-templates"></a>

As well as Coder's starter templates, you can see a list of community templates by our users <a href="https://github.com/coder/coder/blob/release/2.40/examples/templates/community-templates.md" target="_blank">here</a>.

## Edit templates <a href="#edit-templates" id="edit-templates"></a>

Our templates are meant to be modified for your use cases. You can edit any template's files directly in the Coder dashboard.

<img src="https://coder.com/docs/images/templates/choosing-edit-template.gif" alt="Editing a template" height="910" width="1590">

If you'd prefer to use the CLI, use `coder templates pull`, edit the template files, then `coder templates push`.

{% hint style="success" %}
Even if you are a Terraform expert, we suggest reading our [guided tour of a template](../write-a-template-from-scratch.md).
{% endhint %}

## Update templates <a href="#update-templates" id="update-templates"></a>

Coder tracks a template's versions, keeping all developer workspaces up-to-date. When you publish a new version, developers are notified to get the latest infrastructure, software, or security patches. Learn more about [change management](template-change-management.md).

<img src="../../.gitbook/assets/update.png" alt="Updating a template" height="361" width="1202">

### Template update policies <a href="#template-update-policies" id="template-update-policies"></a>

{% hint style="info" %}
Template update policies are a Premium feature. <a href="https://coder.com/pricing#compare-plans" target="_blank">Learn more</a>.
{% endhint %}

Licensed template admins might want workspaces to always remain on the latest version of their parent template. To do so, enable **Template Update Policies** in the template's general settings. All non-admin users of the template will be forced to update their workspaces before starting them once the setting is applied. Workspaces which leverage autostart or start-on-connect will be automatically updated on the next startup.

<img src="https://coder.com/docs/images/templates/update-policies.png" alt="Template update policies" height="370" width="1548">

## Refresh template data <a href="#refresh-template-data" id="refresh-template-data"></a>

Coder reads Terraform `data` sources once, when it imports a template version. Every workspace built from that version reuses those stored results.

Refreshing imports the active version's source files again and publishes the result as the new active version. Use it to pick up changes to a `data` source, or to give an older version the metadata that the [parameter form](../extend-templates/parameters/#how-coder-evaluates-parameters) needs.

To refresh a template's data:

1. Navigate to the template, then select **Settings** > **Parameters**.
2. Select **Refresh template data**, then confirm.

The **Template data** section on that page shows which version is active and when Coder last imported it.

New workspaces use the refreshed version as soon as the import finishes. Workspaces that are already running stay on their current version until you update them.

Refreshing a template's data requires permission to update the template, which the [Template Admin](../../administration/users/groups-and-roles.md#roles) role and above have.

## Workspace renaming <a href="#workspace-renaming" id="workspace-renaming"></a>

Workspace renaming is disabled by default on every template. Enable it per template, once you have confirmed that a rename won't destroy anything.

Terraform exposes the workspace name as `data.coder_workspace.me.name`. If a template uses that value in an attribute Terraform can't change in place, renaming the workspace makes Terraform destroy the resource and create a new one on the next build. When that resource is the home volume, the developer loses their data.

Other uses of the name are harmless. A Kubernetes label or an environment variable changes without replacing anything. Coder can't tell the two cases apart, so the decision stays with the template admin.

### Check whether your template is safe to rename <a href="#check-whether-your-template-is-safe-to-rename" id="check-whether-your-template-is-safe-to-rename"></a>

Search the template for uses of the workspace name:

```
grep -rn 'coder_workspace\.[a-z_]*\.name' .
```

For each result, ask whether Terraform would replace the resource if that value changed. Attributes such as a volume name, a disk name, or an instance name usually force replacement. Labels, tags, and environment variables usually don't.

If a resource would be replaced, reference an immutable identifier instead, such as `data.coder_workspace.me.id`. Refer to [Resource persistence](../extend-templates/resource-persistence.md) for the full set of practices.

### Enable renaming for a template <a href="#enable-renaming-for-a-template" id="enable-renaming-for-a-template"></a>

1. Go to the template, then select **Settings**.
2. On the **General** page, under **Operations**, select **Allow users to rename their workspaces**.
3. Select **Save**.

Developers can then rename a workspace from the workspace's **Settings** page, or with `coder rename`.

While the setting is off, the workspace name field is disabled and the API rejects renames.

{% hint style="warning" %}
The deployment-wide `CODER_ALLOW_WORKSPACE_RENAMES` option is deprecated. While it is set, renaming is enabled for every template in the deployment, and the per-template setting can't turn it off. Unset it, then enable renaming on the templates that need it.
{% endhint %}

## Delete templates <a href="#delete-templates" id="delete-templates"></a>

You can delete a template using both the coder CLI and UI. Only [template admins and owners](../../administration/users/groups-and-roles.md#roles) can delete a template, and the template must have no remaining workspaces associated with it, in any state. Prebuilt workspaces don't block deletion.

In the UI, navigate to the template you want to delete, and select the dropdown in the right-hand corner of the page to delete the template.

<img src="https://coder.com/docs/images/delete-template.png" alt="delete-template" height="1024" width="1792">

Using the CLI, login to Coder and run the following command to delete a template:

```
coder templates delete <template-name>
```

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Image management](image-management.md)
* [Dev Containers CLI integration](../../administration/integrations/dev-containers/configure-a-template-for-dev-containers/)
* [Nix(OS)](../../administration/integrations/nix-os.md) (more flexible alternative to Dev Containers using Nix flakes)
* [Change management](template-change-management.md)

{% hint style="success" %}
If you're unsure about which dependency management technology to use, join the <a href="https://coder.com/community" target="_blank">Coder community</a> to be guided towards the best approach.
{% endhint %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/managing-templates/index.md" target="_blank">Edit on GitHub</a>
