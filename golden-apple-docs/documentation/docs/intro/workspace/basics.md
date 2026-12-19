# Basics

A workspace holds everything in the [Console](https://opencode.ai/console): members, credits, budgets, providers, policies, and service accounts. Usage and billing are tracked per workspace.

A workspace can have a single member. You can use credits, [your own providers](../console-providers.md), budgets, and [Go](../go.md) on your own, and [invite members](members.md) only when you need to.

## Your first workspace <a href="#your-first-workspace" id="your-first-workspace"></a>

Console creates a workspace named **Personal** when you sign up, with you as its owner and only member. If you sign up from an invitation, you join the inviting workspace instead and no Personal workspace is created.

## Create a workspace <a href="#create-a-workspace" id="create-a-workspace"></a>

1. Open the workspace menu at the top of the sidebar.
2. Click **Create a team…**.
3. Enter a **Team name** and click **Create**.

You become the owner of the new workspace.

## Switch workspaces <a href="#switch-workspaces" id="switch-workspaces"></a>

Pick another workspace from the workspace menu. Console keeps you on the same page when it’s available. For example, switching from **Team › Members** opens the other workspace’s member list.

Pending invitations appear at the top of the same menu. See [Members](members.md#accept-an-invitation).

## Connect OpenCode <a href="#connect-opencode" id="connect-opencode"></a>

Run `/connect` in OpenCode and choose the workspace in the browser. OpenCode then uses that workspace’s models, policies, and budgets.

```
/connect
```

Run `/connect` again to switch OpenCode to another workspace. Workspace [policies](../../configure/policies.md#console) are replaced with the new workspace’s, and cleared when you disconnect.

## Roles <a href="#roles" id="roles"></a>

Each person has one role. Invitations default to **Member**.

| Role   | Can do                                                                                                               |
| ------ | -------------------------------------------------------------------------------------------------------------------- |
| Member | Use OpenCode, see their own usage, logs, and budget.                                                                 |
| Admin  | Everything a member can, plus manage members, billing, budgets, providers, policies, service accounts, and settings. |
| Owner  | Everything an admin can, plus manage SSO and directory sync, grant the Owner role, and delete the workspace.         |

* Open **Usage › My usage** for your own spending. If it’s the only page in the group, select **Usage** directly.
* Open **Logs › Requests** for individual requests or **Logs › Batches** for [batch jobs](../api/batch-api.md).
* **Usage › Leaderboard** appears for members when the workspace shares it with them.
* On [Go Teams](../go.md), members can check their own limits under **Go subscription**.
* Owners and admins can review workspace changes in **Logs › Audit**.

### Role rules <a href="#role-rules" id="role-rules"></a>

* A workspace can have several owners, and always keeps at least one.
* You cannot assign a role higher than your own, so only owners can make someone an owner.
* You cannot change your own role.

### Transfer ownership <a href="#transfer-ownership" id="transfer-ownership"></a>

1. As an owner, open **Team › Members** and set the new owner’s role to **Owner**.
2. Ask the new owner to change your role to **Admin** or **Member**.

## Delete a workspace <a href="#delete-a-workspace" id="delete-a-workspace"></a>

Only owners can delete a workspace, and only when they belong to at least one other workspace.

1. Open **Settings › Workspace** and click **Delete workspace**.
2. Review what will be deleted. If prompted, click **Continue** and type the workspace name.
3. Click **Delete workspace** to confirm.

Deletion is immediate and cannot be undone:

* Members lose access right away.
* All service account API keys and pending invitations are revoked.
* Automatic top-ups stop.
* An active Go subscription ends.
* Any remaining credit balance is forfeited.

**Warning**Deletion is blocked while a payment is processing. Try again in a few minutes.

## Leave a workspace <a href="#leave-a-workspace" id="leave-a-workspace"></a>

1. Open **Account** from the sidebar. Owners and admins find it under **Settings › Account**.
2. Under **Connected workspaces**, click **Leave** beside the workspace.
3. Confirm with **Leave workspace**.

The last owner can’t leave; make another member an owner first. In workspaces with SSO or directory sync, your identity provider manages membership, so you can’t leave from Console. To rejoin after leaving, ask for a new invitation.
