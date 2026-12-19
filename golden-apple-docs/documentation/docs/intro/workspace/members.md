# Members

Owners and admins manage people in **Team › Members**. If you’re the only member, open **Members** directly in the sidebar.

## Invite members <a href="#invite-members" id="invite-members"></a>

1. On **Members**, click **Invite**.
2. Add one or more email addresses. Separate them with spaces, commas, or semicolons, or paste a list.
3. Choose **Member** or **Admin** under **Role**. For your first invitation, review the team name and spend limit.
4. Click the invite button. For example, with two addresses it reads **Invite 2 people**.

Each person receives an email titled **Join Acme Inc. on OpenCode** with a **Join workspace** button.

Invitations expire after 7 days. To make someone an owner, [change their role](members.md#change-a-role) after they join.

**Note**

On Go and Go Plus, people you invite use free models or the workspace balance. To give everyone their own Go limits, upgrade to [Go Teams](../go.md#how-it-works).

Members can also join automatically:

* [SSO](sso.md#automatic-membership) adds people on your verified email domains when they first sign in.
* [Directory sync](directory-sync.md) adds and removes people as you assign them in your identity provider.

## Accept an invitation <a href="#accept-an-invitation" id="accept-an-invitation"></a>

The invitee must sign in with the email address the invitation was sent to. There are two ways to accept:

* Click **Join workspace** in the invitation email, then sign in or create an account.
* Sign in to the Console, open the workspace menu, and click **Join** under **Pending invitations**.

If they are signed in with a different account, Console asks them to **Sign out and continue** with the invited email.

## Manage pending invitations <a href="#manage-pending-invitations" id="manage-pending-invitations"></a>

Look for **Pending** on **Members**. Expired and revoked invitations are listed separately.

| Action | How                                                                                       |
| ------ | ----------------------------------------------------------------------------------------- |
| Resend | **⋯ › Resend invitation**. Sends a new link valid for 7 days; the old link stops working. |
| Revoke | **⋯ › Remove**. The link stops working immediately.                                       |

## Change a role <a href="#change-a-role" id="change-a-role"></a>

Open the role menu in a member’s row and pick **Member**, **Admin**, or **Owner**.

You can only grant roles up to your own, and the workspace always keeps at least one owner. See [Roles](basics.md#roles).

## Remove a member <a href="#remove-a-member" id="remove-a-member"></a>

1. Click **⋯ › Remove…** in the member’s row.
2. Confirm with **Remove member**.

Access is revoked immediately, and you can invite them again later. Their past usage stays in the workspace’s reports.

Removing a member revokes their personal API keys in the workspace. Service account keys they created stay unless you choose to revoke them when removing the member; service accounts themselves and keys other people created keep working. See [Revocation](../api/api-overview.md#revocation).

## Member details <a href="#member-details" id="member-details"></a>

Click a member to see their usage, recent requests, API keys, and rules. From here you can set their [spend limit](budgets.md#member-budgets) or click **Export usage** to download a CSV.
