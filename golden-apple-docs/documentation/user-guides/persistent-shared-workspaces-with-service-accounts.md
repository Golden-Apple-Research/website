# Persistent shared workspaces with service accounts

Premium

<details>

<summary>On this page</summary>



</details>

{% hint style="info" %}
This guide requires a <a href="https://coder.com/pricing#compare-plans" target="_blank">Premium license</a> because service accounts are a Premium feature. For more details, <a href="https://coder.com/contact" target="_blank">contact your account team</a>.
{% endhint %}

This guide walks through setting up a long-lived workspace that is owned by a service account and shared with a rotating set of users. Because no single person owns the workspace, it persists across team changes and every user authenticates as themselves.

This pattern is useful for any scenario where a workspace outlives the people who use it:

* **On-call rotations**: Engineers share a workspace pre-loaded with runbooks, dashboards, and monitoring tools. Access rotates with the shift schedule.
* **Shared staging or QA**: A team workspace hosts a persistent staging environment. Quality assurance (QA) testers and reviewers are added and removed as sprints change.
* **Pair programming**: A service-account-owned workspace gives two or more developers a shared environment without either one owning (and accidentally deleting) it.
* **Contractor onboarding**: An external team gets scoped access to a workspace for the duration of an engagement, then access is revoked.

The steps below use an on-call site reliability engineering (SRE) workspace as a running example, but the same commands apply to any of the scenarios above. Substitute the usernames, group names, and template to match your use case.

## Prerequisites <a href="#prerequisites" id="prerequisites"></a>

* A running Coder deployment (v2.32+) with workspace sharing enabled. Sharing is on by default for open source software (OSS). Premium deployments might require [admin configuration](shared-workspaces.md#policies).
* The [Coder CLI](../install-coder-in-your-infrastructure/) installed and authenticated.
* An account with the `Owner` or `User Admin` role.
* [OpenID Connect (OIDC) authentication](../administration/users/openid-connect/) configured so shared users log in with their corporate single sign-on (SSO) identity. Configure [refresh tokens](../administration/users/openid-connect/configure-oidc-refresh-tokens.md) to prevent session timeouts during long work sessions.
* A [wildcard access URL](/broken/pages/6da2d5d3c71e83f6effc81dd3d96b600bd395f21) configured (for example, `*.coder.example.com`) so that shared users can access workspace apps without a 404.
* (Recommended) [IdP Group Sync](../administration/users/idp-sync.md#group-sync) configured if your identity provider manages group membership for the teams that will share the workspace.

## Create a service account <a href="#id-1-create-a-service-account" id="id-1-create-a-service-account"></a>

Create a dedicated service account that will own the shared workspace. Service accounts are non-human accounts intended for automation and shared ownership. Because no individual user owns the workspace, there are no personal credentials to expose and the shared environment is not affected when any user leaves the team or the organization.

```
# On-call example — substitute a name that fits your use case
coder users create \
  --username oncall-sre \
  --service-account
```

Git in the workspace uses the service account's identity and credentials for every shared user. To set up repository access and let users commit as themselves, refer to [Git identity and credentials](shared-workspaces.md#git-identity-and-credentials).

## Generate an API token for the service account <a href="#id-2-generate-an-api-token-for-the-service-account" id="id-2-generate-an-api-token-for-the-service-account"></a>

Generate a long-lived API token so you can create and manage workspaces on behalf of the service account:

```
coder tokens create \
  --user oncall-sre \
  --name oncall-automation \
  --lifetime 8760h
```

Store this token securely (for example, in a secrets manager like Vault or AWS Secrets Manager).

{% hint style="warning" %}
Never distribute this token to end users. The token is for workspace administration only. Shared users authenticate as themselves and reach the workspace through sharing.
{% endhint %}

## Create the workspace <a href="#id-3-create-the-workspace" id="id-3-create-the-workspace"></a>

Authenticate as the service account and create the workspace:

```
export CODER_SESSION_TOKEN="<token-from-step-2>"

coder create oncall-sre/oncall-workspace \
  --template your-oncall-template \
  --use-parameter-defaults \
  --yes
```

{% hint style="success" %}
Design a dedicated template for the workspace with the tools your team needs pre-installed (for example, monitoring dashboards for on-call, test runners for QA). Set `subdomain = true` on workspace apps so that shared users can access web-based tools without a 404. See [Access workspace apps in shared workspaces](shared-workspaces.md#access-workspace-apps-in-shared-workspaces).
{% endhint %}

## Share the workspace <a href="#id-4-share-the-workspace" id="id-4-share-the-workspace"></a>

Use `coder sharing share` to grant access to users who need the workspace:

```
coder sharing share oncall-sre/oncall-workspace --user alice
```

This gives `alice` the default `use` role, which allows connection via SSH and workspace apps, starting and stopping the workspace, and viewing logs and stats.

To grant `admin` permissions (which includes all `use` permissions as well as renaming, updating, and inviting others to join with the `use` role):

```
coder sharing share oncall-sre/oncall-workspace --user alice:admin
```

To share with multiple users at once:

```
coder sharing share oncall-sre/oncall-workspace --user alice:admin,bob
```

To share with an entire Coder group:

```
coder sharing share oncall-sre/oncall-workspace --group sre-oncall
```

{% hint style="info" %}
Groups can be synced from your identity provider using [IdP Sync](../administration/users/idp-sync.md#group-sync). If your IdP already manages team membership, sharing with a group is the simplest approach.
{% endhint %}

## Rotate access <a href="#id-5-rotate-access" id="id-5-rotate-access"></a>

When team membership changes, remove outgoing users and add incoming ones:

```
# Remove outgoing user
coder sharing remove oncall-sre/oncall-workspace --user alice

# Add incoming user
coder sharing share oncall-sre/oncall-workspace --user carol
```

{% hint style="warning" %}
The workspace must be restarted for user removal to take effect.
{% endhint %}

Verify current sharing status at any time:

```
coder sharing status oncall-sre/oncall-workspace
```

For every subcommand and flag, see the [`coder sharing` reference](/broken/pages/864f086022155f6355c8d5e47731e4222b995035).

## Automate access changes (optional) <a href="#id-6-automate-access-changes-optional" id="id-6-automate-access-changes-optional"></a>

For use cases with frequent rotation (such as on-call shifts), you can integrate the share/remove commands into external tooling like PagerDuty, Opsgenie, or a cron job.

### Rotation script <a href="#rotation-script" id="rotation-script"></a>

```
#!/bin/bash
# rotate-access.sh
# Usage: ./rotate-access.sh <outgoing-user> <incoming-user>

WORKSPACE="oncall-sre/oncall-workspace"
OUTGOING="$1"
INCOMING="$2"

if [ -n "$OUTGOING" ]; then
  echo "Removing access for $OUTGOING..."
  coder sharing remove "$WORKSPACE" --user "$OUTGOING"
fi

echo "Granting access to $INCOMING..."
coder sharing share "$WORKSPACE" --user "$INCOMING"

echo "Restarting workspace to apply changes..."
coder restart "$WORKSPACE" --yes

echo "Current sharing status:"
coder sharing status "$WORKSPACE"
```

### Group-based rotation with IdP Sync <a href="#group-based-rotation-with-idp-sync" id="group-based-rotation-with-idp-sync"></a>

If your identity provider manages group membership (for example, an `sre-oncall` group in Okta or Azure Active Directory (AD)), you can skip manual share/remove commands entirely:

1. Configure [Group Sync](../administration/users/idp-sync.md#group-sync) to synchronize the group from your IdP to Coder.
2.  Share the workspace with the group once:

    ```
    coder sharing share oncall-sre/oncall-workspace --group sre-oncall
    ```
3.  When your IdP rotates group membership, Coder group membership updates on next login.

    All current members have access. Removed members lose access after a workspace restart.

## Find shared workspaces <a href="#find-shared-workspaces" id="find-shared-workspaces"></a>

Shared users can find workspaces shared with them:

```
# List all shared workspaces you can access, including your own
coder list --search shared:true

# List workspaces shared with you
coder list --search shared_with_user:me

# List workspaces shared with a specific user
coder list --search shared_with_user:alice

# List workspaces shared with a specific group
coder list --search shared_with_group:sre-oncall
```

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Shared user sees 404 on workspace apps <a href="#shared-user-sees-404-on-workspace-apps" id="shared-user-sees-404-on-workspace-apps"></a>

Workspace apps using path-based routing block non-owners by default. Configure a [wildcard access URL](/broken/pages/6da2d5d3c71e83f6effc81dd3d96b600bd395f21) and set `subdomain = true` on the workspace app in your template.

### Removed user still has access <a href="#removed-user-still-has-access" id="removed-user-still-has-access"></a>

Access removal requires a workspace restart. Run `coder restart <workspace>` after removing a user or group.

### Group sync not updating membership <a href="#group-sync-not-updating-membership" id="group-sync-not-updating-membership"></a>

Group membership changes in your IdP are not reflected until the user logs out and back in. Group sync runs at login time, not on a polling schedule. Check the logs from `coderd`, the process that runs the control plane, with `CODER_LOG_FILTER=".*userauth.*|.*groups returned.*"` for details. See [Troubleshooting group sync](../administration/users/idp-sync.md#troubleshooting-grouproleorganization-sync) for more information.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Shared Workspaces](shared-workspaces.md): full reference for workspace sharing features and UI
* [IdP Sync](../administration/users/idp-sync.md): group, role, and organization sync configuration
* [Configuring Okta](../administration/users/openid-connect/configure-custom-claims-scopes-with-okta-for-group-role.md): Okta-specific OIDC setup with custom claims and scopes
* [Security Best Practices](/broken/pages/0d45ebe5fc6c5c08ac5c24a7a9eb8ba4edc80466): deployment-wide security hardening
* [Sessions and Tokens](../administration/users/api-and-session-tokens.md): API token management and scoping

<a href="https://github.com/coder/coder/blob/release/2.40/docs/workspaces/persistent-shared-workspaces.md" target="_blank">Edit on GitHub</a>
