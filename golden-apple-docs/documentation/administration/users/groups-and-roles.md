# Groups and roles

Premium

<details open>

<summary>On this page</summary>



</details>

Groups and roles can be manually assigned in Coder. For production deployments, these can also be [managed and synced by the identity provider](idp-sync.md).

## Groups <a href="#groups" id="groups"></a>

{% hint style="info" %}
Groups require a <a href="https://coder.com/pricing#compare-plans" target="_blank">Premium license</a>. For more details, <a href="https://coder.com/contact" target="_blank">contact your account team</a>.
{% endhint %}

Groups are logical segmentations of users in Coder and can be used to control which templates developers can use. For example:

* Users within the `devops` group can access the `AWS-VM` template
* Users within the `data-science` group can access the `Jupyter-Kubernetes` template

## Roles <a href="#roles" id="roles"></a>

Roles determine which actions users can take within the platform. The roles in the following table apply across the whole deployment. Organizations have their own roles. Refer to [Organization roles](groups-and-roles.md#organization-roles) for more information.

| Permission                                                                                                            | Auditor | User Admin | Template Admin | Owner |
| --------------------------------------------------------------------------------------------------------------------- | ------- | ---------- | -------------- | ----- |
| Add and remove Users                                                                                                  |         | Yes        |                | Yes   |
| Manage groups (premium)                                                                                               |         | Yes        |                | Yes   |
| Change User roles                                                                                                     |         |            |                | Yes   |
| Manage **ALL** Templates                                                                                              |         |            | Yes            | Yes   |
| View **ALL** Workspaces                                                                                               |         |            | Yes            | Yes   |
| Update and delete **ALL** Workspaces                                                                                  |         |            |                | Yes   |
| Run [external provisioners](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md) |         |            | Yes            | Yes   |
| Execute and use **ALL** Workspaces                                                                                    |         |            |                | Yes   |
| View all user operation [Audit Logs](../security/audit-logs.md)                                                       | Yes     |            |                | Yes   |

A user can have one or more roles. Every user also holds an implicit Member role that covers their own account, such as reading their profile and managing their tokens.

The Member role doesn't grant workspace access on its own. The ability to create and use workspaces comes from the organization's default member roles, which include Organization Workspace Access by default. Refer to [Default member roles](organizations.md#default-member-roles) for how to remove workspace operations from the default member set.

The preceding table describes a default deployment. A deployment that sets `CODER_DISABLE_OWNER_WORKSPACE_ACCESS` removes the Owner role's SSH, application, and terminal access to other users' workspaces. Owners keep that access to workspaces they own. Refer to [`--disable-owner-workspace-access`](../../reference/command-line/coder-server.md#--disable-owner-workspace-access) for the flag, environment variable, and YAML forms.

## Organization roles <a href="#organization-roles" id="organization-roles"></a>

Organization roles apply inside a single [organization](organizations.md) rather than across the deployment. A user who belongs to more than one organization can hold different organization roles in each one. Assign organization roles from **Admin settings** > **Organizations** > **Members**, or sync them from your identity provider with [IdP sync](idp-sync.md).

Coder ships the following organization roles:

* **Organization Admin**: manages the organization's templates, provisioners, groups, members, and organization role assignments.
* **Organization User Admin**: manages the organization's members, groups, and role assignments, including its IdP sync settings.
* **Organization Template Admin**: manages the organization's templates and provisioners, and reads its workspaces.
* **Organization Auditor**: reads the organization's audit logs and connection logs, along with the resources those logs reference.
* **Organization Workspace Access**: creates and operates the user's own workspaces in the organization.
* **Organization Workspace Creation Ban**: blocks creating and deleting workspaces in the organization, and overrides any role that would otherwise allow it.
* **Coder Agents User**: uses [Coder Agents](../../coder-agents/) in the organization. Members other than service accounts hold this role through the organization's [default member roles](organizations.md#default-member-roles) unless an administrator removes it.

Organization Admin doesn't include SSH, application, or terminal access to workspaces other members own. A user with that role can read, build, stop, and delete those workspaces. Connecting to one requires access granted through [workspace sharing](../../user-guides/shared-workspaces.md).

Every member of an organization also holds an implicit organization membership role that the dashboard doesn't display. That role carries the smallest permission set a member needs, such as reading the organization and their own membership record. Service accounts hold an equivalent implicit role.

## Custom roles <a href="#custom-roles" id="custom-roles"></a>

{% hint style="info" %}
Custom roles are a Premium feature. <a href="https://coder.com/pricing#compare-plans" target="_blank">Learn more</a>.
{% endhint %}

Starting in v2.16.0, Premium Coder deployments can configure custom roles on the [Organization](organizations.md) level. You can create and assign custom roles in the dashboard under **Organizations** -> **My Organization** -> **Roles**.

<img src="https://coder.com/docs/images/admin/users/roles/custom-roles.PNG" alt="Custom roles" height="1029" width="1566">

### Example roles <a href="#example-roles" id="example-roles"></a>

* The `Banking Compliance Auditor` custom role cannot create workspaces, but can read template source code and view audit logs
* The `Organization Lead` role can access user workspaces for troubleshooting purposes, but cannot edit templates
* The `Platform Member` role cannot edit or create workspaces as they are created via a third-party system

Custom roles can also be applied to [headless user accounts](headless-authentication.md):

* A `Health Check` role can view deployment status but cannot create workspaces, manage templates, or view users
* A `CI` role can update manage templates but cannot create workspaces or view users

### Create custom roles <a href="#create-custom-roles" id="create-custom-roles"></a>

Selecting "Create custom role" opens a UI to select the desired permissions for a given persona.

<img src="https://coder.com/docs/images/admin/users/roles/creating-custom-role.PNG" alt="Creating a custom role" height="1291" width="1266">

From there, you can assign the custom role to any user in the organization under the **Users** settings in the dashboard.

<img src="https://coder.com/docs/images/admin/users/roles/assigning-custom-role.PNG" alt="Assigning a custom role" height="741" width="1164">

Note that these permissions only apply to the scope of an [organization](organizations.md), not across the deployment.

### Security notes <a href="#security-notes" id="security-notes"></a>

A malicious Template Admin could write a template that executes commands on the host (or `coder server` container), which potentially escalates their privileges or shuts down the control plane. To avoid this, run [external provisioners](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md).

In low-trust environments, we do not recommend giving users direct access to edit templates. Instead, use [continuous integration and continuous delivery (CI/CD) pipelines to update templates](../../templates/work-with-templates/template-change-management.md) with proper security scans and code reviews in place.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/users/groups-roles.md" target="_blank">Edit on GitHub</a>
