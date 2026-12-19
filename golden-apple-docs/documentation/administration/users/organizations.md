# Organizations

Premium

<details>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Organizations requires a <a href="https://coder.com/pricing#compare-plans" target="_blank">Premium license</a>. For more details, <a href="https://coder.com/contact" target="_blank">contact your account team</a>.
{% endhint %}

Organizations can be used to segment and isolate resources inside a Coder deployment for different user groups or projects.

## Example <a href="#example" id="example"></a>

Here is an example of how one could use organizations to run a Coder deployment with multiple platform teams, all with unique resources:

<img src="https://coder.com/docs/images/admin/users/organizations/diagram.png" alt="Organizations Example" height="1796" width="2829">

For more information about how to use organizations, visit the [organizations best practices](organizations-best-practices.md) guide.

## The default organization <a href="#the-default-organization" id="the-default-organization"></a>

All Coder deployments start with one organization called `coder`. All new users are added to this organization by default.

To edit the organization details, select **Admin settings** from the top bar, then **Organizations**:

<img src="https://coder.com/docs/images/admin/users/organizations/admin-settings-orgs.png" alt="Organizations Menu" height="255">

From there, you can manage the name, icon, description, users, and groups:

<img src="https://coder.com/docs/images/admin/users/organizations/default-organization-settings.png" alt="Organization Settings" height="688" width="852">

## Additional organizations <a href="#additional-organizations" id="additional-organizations"></a>

Any additional organizations have unique admins, users, templates, provisioners, groups, and workspaces. Each organization must have at least one dedicated [provisioner](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md) since the built-in provisioners only apply to the default organization.

You can configure [organization/role/group sync](idp-sync.md) from your identity provider to avoid manually assigning users to organizations.

## How to create an organization <a href="#how-to-create-an-organization" id="how-to-create-an-organization"></a>

### Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* Coder v2.16+ deployment with Premium license and Organizations enabled (<a href="https://coder.com/contact" target="_blank">contact your account team</a>) for more details.
* User with `Owner` role

### Create the organization <a href="#id-1-create-the-organization" id="id-1-create-the-organization"></a>

To create a new organization:

1. Select **Admin settings** from the top bar, then **Organizations**.
2.  Select the current organization to expand the organizations dropdown, then select **Create organization**:

    <img src="https://coder.com/docs/images/admin/users/organizations/org-dropdown-create.png" alt="Organizations dropdown and Create organization" height="212">
3.  Enter the details and select **Save** to continue:

    <img src="https://coder.com/docs/images/admin/users/organizations/new-organization.png" alt="New organization" height="579">

In this example, we'll create the `data-platform` org.

Next deploy a provisioner and template for this organization.

### Deploy a provisioner <a href="#id-2-deploy-a-provisioner" id="id-2-deploy-a-provisioner"></a>

[Provisioners](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md) are organization-scoped and are responsible for executing Terraform/OpenTofu to provision the infrastructure for workspaces and testing templates. Before creating templates, we must deploy at least one provisioner as the built-in provisioners are scoped to the default organization.

1.  Using Coder CLI, run the following command to create a key that will be used to authenticate the provisioner:

    ```
    coder provisioner keys create data-cluster-key --org data-platform
    Successfully created provisioner key data-cluster! Save this authentication token, it will not be shown again.

    < key omitted >
    ```
2.  Start the provisioner with the key on your desired platform.

    In this example, start the provisioner using the Coder CLI on a host with Docker. For instructions on using other platforms like Kubernetes, see our [provisioner documentation](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

    ```
    export CODER_URL=https://<your-coder-url>
    export CODER_PROVISIONER_DAEMON_KEY=<key>
    coder provisionerd start --org <org-name>
    ```

### Create a template <a href="#id-3-create-a-template" id="id-3-create-a-template"></a>

Once you've started a provisioner, you can create a template. You'll notice the **Create template** screen now has an organization dropdown:

<img src="https://coder.com/docs/images/admin/users/organizations/template-org-picker.png" alt="Template Org Picker" height="844" width="1095">

### Add members <a href="#id-4-add-members" id="id-4-add-members"></a>

From **Admin settings**, select **Organizations**, then **Members** to add members to your organization. Once added, members will be able to see the organization-specific templates.

<img src="https://coder.com/docs/images/admin/users/organizations/organization-members.png" alt="Add members" height="365">

### Create a workspace <a href="#id-5-create-a-workspace" id="id-5-create-a-workspace"></a>

Now, users in the data platform organization will see the templates related to their organization. Users can be in multiple organizations.

<img src="https://coder.com/docs/images/admin/users/organizations/workspace-list.png" alt="Workspace List" height="403" width="1259">

## Default member roles <a href="#default-member-roles" id="default-member-roles"></a>

{% hint style="info" %}
Editing default member roles requires a Premium license. (<a href="https://coder.com/pricing#compare-plans" target="_blank">learn more</a>).
{% endhint %}

Each organization carries a `default_org_member_roles` list of built-in role names. Coder unions this list into every member's effective roles at request time, so changes propagate to all current and future members on their next request without re-issuing tokens or editing per-user role assignments.

The default value is `["organization-workspace-access", "agents-access"]`. With that default, every organization member can read, build, ssh into, and execute commands in workspaces they own, and can use Coder Agents. Removing `organization-workspace-access` from the list creates organization members that cannot create or use workspaces unless the role is assigned to them directly, which is useful for restricted accounts that should only hold the minimal member permissions. Removing `agents-access` limits Coder Agents to members who hold the role directly. Refer to [Control who can use Coder Agents](../../coder-agents/getting-started.md#control-who-can-use-coder-agents).

Service accounts don't inherit `agents-access` from this list. Assign the role to a service account directly to let it use Coder Agents.

To edit the default roles in the dashboard, go to **Admin settings** > **Organizations** > **Roles** > **Default roles**.

From the CLI, use `coder organizations edit`:

```
coder organizations edit --org <organization> \
  --default-org-member-roles organization-workspace-access,agents-access,organization-template-admin
```

The flag replaces the current list rather than adding to it, and accepts a comma-separated list of built-in role names. Pass an empty value to remove every role. Removing a role prompts for confirmation unless you pass `--yes`.

You can also set `default_org_member_roles` via `PATCH /organizations/{organization}`.

### Limitations <a href="#limitations" id="limitations"></a>

* `default_org_member_roles` accepts built-in role names only. Custom organization roles are rejected. Assign them directly to members instead.
* Removing a role from the list removes it from every member that does not hold the role through a direct assignment, including existing members. Review the per-organization [audit log](../security/audit-logs.md) if you need to trace who changed the defaults.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Organizations - best practices](organizations-best-practices.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/users/organizations.md" target="_blank">Edit on GitHub</a>
