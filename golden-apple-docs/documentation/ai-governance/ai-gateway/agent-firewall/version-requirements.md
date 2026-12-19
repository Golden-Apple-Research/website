# Version requirements

<details open>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Agent Firewall is part of [AI Governance](../../), which is included with a Premium license.
{% endhint %}

## Recommended Versions <a href="#recommended-versions" id="recommended-versions"></a>

It's recommended to use **Coder v2.30.0 or newer** and **Claude Code module v4.7.0 or newer**.

### Coder v2.30.0 to v2.34 <a href="#coder-v2300-to-v234" id="coder-v2300-to-v234"></a>

Since Coder v2.30.0, Agent Firewall is embedded inside the Coder binary, and you don't need to install it separately. In these versions, the subcommand is `coder boundary`.

### Coder v2.35.0+ <a href="#coder-v2350" id="coder-v2350"></a>

The `coder agent-firewall` subcommand is available directly from the Coder CLI. The `coder boundary` name still works as a deprecated alias.

### Claude Code Module v4.7.0+ <a href="#claude-code-module-v470" id="claude-code-module-v470"></a>

Since Claude Code module v4.7.0, the embedded `coder agent-firewall` subcommand is used by default. This means you don't need to set `boundary_version`. The boundary version is tied to your Coder version.

## Compatibility with Older Versions <a href="#compatibility-with-older-versions" id="compatibility-with-older-versions"></a>

### Coder before v2.30.0 with Claude Code module v4.7.0+ <a href="#coder-before-v2300-with-claude-code-module-v470" id="coder-before-v2300-with-claude-code-module-v470"></a>

If you're using Coder before v2.30.0 with Claude Code module v4.7.0 or newer, the `coder agent-firewall` subcommand isn't available in your Coder installation. In this case, you need to:

1. Set `use_boundary_directly = true` in your Terraform module configuration
2. Explicitly set `boundary_version` to specify which Agent Firewall version to install

Example configuration:

```
module "claude-code" {
  source              = "dev.registry.coder.com/coder/claude-code/coder"
  version             = "4.7.0"
  enable_boundary     = true
  use_boundary_directly = true
  boundary_version    = "0.6.0"
}
```

### Claude Code module before v4.7.0 <a href="#claude-code-module-before-v470" id="claude-code-module-before-v470"></a>

If you're using Claude Code module before v4.7.0, the module expects to use Agent Firewall directly. You need to explicitly set `boundary_version` in your Terraform configuration:

```
module "claude-code" {
  source              = "dev.registry.coder.com/coder/claude-code/coder"
  version             = "4.6.0"
  enable_boundary     = true
  boundary_version    = "0.6.0"
}
```

## Summary <a href="#summary" id="summary"></a>

| Coder Version | Claude Code Module Version | Configuration Required                                |
| ------------- | -------------------------- | ----------------------------------------------------- |
| v2.30.0+      | v4.7.0+                    | No additional configuration needed                    |
| < v2.30.0     | v4.7.0+                    | `use_boundary_directly = true` and `boundary_version` |
| Any           | < v4.7.0                   | `boundary_version`                                    |

<a href="https://github.com/coder/coder/blob/release/2.40/docs/ai-governance/agent-firewall/version.md" target="_blank">Edit on GitHub</a>
