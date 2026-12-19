# Console intro

The [OpenCode Console](https://opencode.ai/console) is an optional service that provides additional benefits to using OpenCode, on your own or as a team.

* [Workspaces](https://opencode.ai/console/workspaces) for sharing access with your [team](https://opencode.ai/console/members)
* [Inference](https://opencode.ai/console/models) for both proprietary and open source models
* [Providers](https://opencode.ai/console/providers) for connecting your own provider accounts through the Console gateway
* Usage tracking and [budget](https://opencode.ai/console/budgets) controls
* Deploy team-wide policies to control OpenCode behavior
* [Web search](https://opencode.ai/console/websearch)
* [Harnesses](https://opencode.ai/console/harnesses) for using Console models from Claude Code, Codex, and other agents
* [OpenCode Go, Go Plus, and Go Teams](https://opencode.ai/console/go), $10, $40, and $20/member monthly subscriptions for open source model access

## Get started

You can use the Console on your own. Unless you sign up through an invitation, you start in a [personal workspace](https://opencode.ai/console/workspaces#your-first-workspace).

1. Sign in to the [Console](https://opencode.ai/console).
2. In the sidebar, open **Go subscription** to [subscribe](https://opencode.ai/console/go), **Billing** to [add credits](https://opencode.ai/console/billing#add-credits), or **API › BYOK** to [connect a provider](https://opencode.ai/console/providers).
3. Run `/connect` in OpenCode and choose the workspace.
4. Optionally, [invite](https://opencode.ai/console/members#invite-members) your team.

```
/connect
```

## Policies

Owners and admins manage provider and tool access in **Rules**. Connected clients receive the rules that apply to them as [policy statements](https://opencode.ai/policies#console) within about a minute. These override user and project settings. Managed preferences and the system configuration file still outrank the workspace. See [precedence](https://opencode.ai/policies#precedence).
