# Manage workspaces

<details>

<summary>On this page</summary>



</details>

A workspace is the environment where a developer or a coding agent works. Developers and agents in a team each work from their own workspace and can use [multiple IDEs](access-your-workspace/).

A developer creates a workspace from a [shared template](../templates/). This lets an entire team work in environments that are identically configured and provisioned with the same resources.

## Create workspaces <a href="#create-workspaces" id="create-workspaces"></a>

You can create a workspace in the UI. Log in to your Coder instance, go to the **Templates** tab, find the template you need, and select **Create workspace**.

<img src="https://coder.com/docs/images/creating-workspace-ui.png" alt="Creating a workspace in the UI" height="700" width="984">

When you create a workspace, you will be prompted to give it a name. You might also be prompted to set some parameters that the template provides.

You can manage your existing templates in the **Workspaces** tab.

You can also create a workspace from the command line:

Each Coder user has their own workspaces created from [templates](../templates/):

```
# create a workspace from the template; specify any variables
coder create --template="<templateName>" <workspaceName>

# show the resources behind the workspace and how to connect
coder show <workspace-name>
```

### Workspace name rules and restrictions <a href="#workspace-name-rules-and-restrictions" id="workspace-name-rules-and-restrictions"></a>

| Constraint       | Rule                                       |
| ---------------- | ------------------------------------------ |
| Start/end with   | Must start and end with a letter or number |
| Character types  | Letters, numbers, and hyphens only         |
| Length           | 1-32 characters                            |
| Case sensitivity | Case-insensitive (lowercase recommended)   |
| Reserved names   | Cannot use `new` or `create`               |
| Uniqueness       | Must be unique within your workspaces      |

Renaming a workspace after you create it is off by default. A template admin can allow it per template. Refer to [Workspace renaming](../templates/work-with-templates/#workspace-renaming).

## Workspace filtering <a href="#workspace-filtering" id="workspace-filtering"></a>

In the Coder UI, you can filter your workspaces using pre-defined filters or Coder's filter query. Filters follow the pattern `[filter name]:[filter text]` and multiple filters can be specified separated by a space, that is, `owner:me status:running`

The following filters are supported:

* `owner` - Represents the `username` of the owner. You can also use `me` as a convenient alias for the logged-in user, for example, `owner:me`
* `user` - Workspaces a user owns, plus workspaces shared with them directly or through a group they belong to. Accepts a `username`, user ID, or `me`, for example, `user:me`
* `name` - Name of the workspace.
* `template` - Name of the template.
* `status` - Indicates the status of the workspace, for example, `status:failed` For a list of supported statuses, see <a href="https://pkg.go.dev/github.com/coder/coder/codersdk#WorkspaceStatus" target="_blank">WorkspaceStatus documentation</a>.
* `outdated` - Filters workspaces using an outdated template version, for example, `outdated:true`
* `dormant` - Filters workspaces based on the dormant state, for example, `dormant:true`
* `has-agent` - Only applicable for workspaces in "start" transition. Stopped and deleted workspaces don't have agents. List of supported values `connecting|connected|timeout|disconnected`, for example, `has-agent:connecting`
* `id` - Workspace universally unique identifier (UUID)
* `healthy` - Only applicable for workspaces in "start" transition. `healthy:false` is an alias for `has-agent:timeout,disconnected`, `healthy:true` is an alias for `has-agent:connected`.
* `include_agent_metadata` - Not a filter: expands each agent in the API response with the named agent metadata keys, for example, `include_agent_metadata:cpu_usage`. Repeat the key to request multiple metadata items. Keys match case-insensitively.

## Update workspaces <a href="#update-workspaces" id="update-workspaces"></a>

After updating the default version of the template that a workspace was created from, you can update the workspace.

<img src="https://coder.com/docs/images/workspace-update.png" alt="Updating a workspace" height="105" width="967">

If the workspace is running, Coder stops it, updates it, then starts the workspace again.

### Update with the CLI <a href="#update-with-the-cli" id="update-with-the-cli"></a>

Update a workspace through the command line:

```
coder update <workspace-name>
```

If the workspace is running, `coder update` asks for confirmation before it stops and updates the workspace. To skip the prompt in scripts and other non-interactive use, add `-y`:

```
coder update -y <workspace-name>
```

By default, `coder update` stops the workspace with its current template version and starts it on the active version. To start on a specific version instead, use `--template-version` with the version name or ID. To stop with a different version than the workspace's current one, use `--stop-template-version`:

```
coder update <workspace-name> --template-version <version-name>
coder update <workspace-name> --stop-template-version <version-name> --template-version <version-name>
```

`--stop-template-version` only applies when `coder update` stops a started workspace. To stop a workspace with a specific version on its own, use `coder stop --template-version`.

`coder start` and `coder stop` also accept `--template-version`. Template permissions still apply, so if a template requires the active version, only template admins can start a workspace on another version.

### Automatic updates <a href="#automatic-updates" id="automatic-updates"></a>

It can be tedious to manually update a workspace everytime an update is pushed to a template. Users can choose to opt-in to automatic updates to update to the active template version whenever the workspace is started.

Note: If a template is updated such that new parameter inputs are required from the user, autostart will be disabled for the workspace until the user has manually updated the workspace.

<img src="https://coder.com/docs/images/workspace-automatic-updates.png" alt="Automatic updates" height="774" width="1626">

## Bulk operations <a href="#bulk-operations" id="bulk-operations"></a>

Admins can apply bulk operations (update, delete, start, stop) in the **Workspaces** tab. Select the workspaces you'd like to modify with the checkboxes on the left, then use the top-right **Actions** dropdown to apply the operation.

The start and stop operations can be applied even when the selected workspaces are not all in the same state. Bulk start will only apply to selected workspaces that are currently stopped, and bulk stop will only apply to selected workspaces that are currently running. For update, delete, and stop, the admin applying the operation is prompted for confirmation before any action is taken. The owners of the selected workspaces are not prompted.

<img src="https://coder.com/docs/images/user-guides/workspace-bulk-actions.png" alt="Bulk workspace actions" height="1460" width="2880">

To use bulk update to roll out a patched image to every workspace of a template, refer to [Roll out a security update to every workspace](../templates/work-with-templates/roll-out-a-security-update-to-every-workspace.md).

## Start and stop workspaces <a href="#start-and-stop-workspaces" id="start-and-stop-workspaces"></a>

By default, you manually start and stop workspaces as you need. You can also schedule a workspace to start and stop automatically.

To set a workspace's schedule, go to the workspace, then **Settings** > **Schedule**.

<img src="https://coder.com/docs/images/schedule.png" alt="Scheduling UI" height="172" width="240">

Coder might also stop a workspace automatically if there is a [template update](../templates/work-with-templates/#update-templates) available.

Learn more about [workspace lifecycle](workspace-lifecycle.md) and our [scheduling features](manage-workspace-schedules.md).

## Workspace resources <a href="#workspace-resources" id="workspace-resources"></a>

Workspaces in Coder are started and stopped, often based on whether there was any activity or if there was a [template update](../templates/) available.

Resources are often destroyed and re-created when a workspace is restarted, though the exact behavior depends on the template. For more information, see [Resource Persistence](../templates/extend-templates/resource-persistence.md).

## Repair workspaces <a href="#repair-workspaces" id="repair-workspaces"></a>

Use the following command to re-enter template input variables in an existing workspace. This command is useful when a workspace fails to build because its state is out of sync with the template.

```
coder update <your workspace name> --always-prompt
```

First, try re-entering parameters from a workspace. In the Coder UI, you can filter your workspaces using pre-defined filters or employing the Coder's filter query. Take a look at the following examples to understand how to use the Coder's filter query:

* To find the workspaces that you own, use the filter `owner:me`.
* To find workspaces that are currently running, use the filter `status:running`.

<img src="https://coder.com/docs/images/templates/template-variables.png" alt="Re-entering template variables" height="1304" width="2527">

You can also do this in the CLI with the following command:

```
coder update <your workspace name> --always-prompt
```

If that does not work, a Coder admin can manually push and pull the Terraform state for a given workspace. This can lead to state corruption or deleted resources if you do not know what you are doing.

```
coder state pull <username>/<workspace name>
# Make changes
coder state push <username>/<workspace name>
```

## Logging <a href="#logging" id="logging"></a>

Coder stores macOS and Linux logs at the following locations:

| Service           | Location                         |
| ----------------- | -------------------------------- |
| `startup_script`  | `/tmp/coder-startup-script.log`  |
| `shutdown_script` | `/tmp/coder-shutdown-script.log` |
| Agent             | `/tmp/coder-agent.log`           |

{% hint style="info" %}
The agent log rotates when it reaches 5 MB in size, and Coder keeps up to 19 rotated files. The startup and shutdown script log files in the workspace have no size limit.
{% endhint %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/workspace-management.md" target="_blank">Edit on GitHub</a>
