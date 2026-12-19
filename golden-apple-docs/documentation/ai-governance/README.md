# AI Governance

Premium

<details open>

<summary>On this page</summary>



</details>

Coder Workspaces already lets teams run AI tools like <a href="https://registry.coder.com/modules/coder/cursor" target="_blank">Cursor</a> and <a href="https://registry.coder.com/modules/coder/claude-code" target="_blank">Claude Code</a> inside their development environments. As adoption grows, many enterprises also need observability, management, and policy controls to support secure and auditable AI rollouts.

AI Governance is included with a Premium license. Each Premium user gets access to a set of features that help organizations safely roll out AI tooling at scale:

* [AI Gateway](ai-gateway/): Large language model (LLM) gateway to audit AI sessions, central Model Context Protocol (MCP) server management, and policy enforcement
* [Agent Firewall](ai-gateway/agent-firewall/): Process-level firewalls for agents, restricting which domains can be accessed by AI agents

{% hint style="info" %}
AI Gateway and Agent Firewall require a Premium license. Community deployments cannot access these features.
{% endhint %}

## Who should use AI Governance <a href="#who-should-use-ai-governance" id="who-should-use-ai-governance"></a>

AI Governance is for teams that want to extend the Coder platform to support AI-powered IDEs and coding agents in a controlled, observable way.

It's a good fit if you're:

* Rolling out AI-powered IDEs like Cursor and AI coding agents like Claude Code across teams
* Looking to centrally observe, audit, and govern AI activity in Coder Workspaces
* Managing AI workflows against sensitive or regulated codebases

If you already use other AI Governance tools, such as third-party LLM gateways or vendor-managed policies, you can continue using them. Coder Workspaces can still serve as the backend for development environments and AI workflows, with or without Coder's AI Governance features.

## Use cases for AI Governance <a href="#use-cases-for-ai-governance" id="use-cases-for-ai-governance"></a>

Organizations adopting AI coding tools at scale often encounter operational and security challenges that traditional developer tooling doesn't address.

### Audit AI activity across teams <a href="#audit-ai-activity-across-teams" id="audit-ai-activity-across-teams"></a>

Without centralized monitoring, teams have no way to understand how AI tools are being used across the organization. AI Gateway provides audit trails of prompts, token usage, and tool invocations, giving administrators insight into AI adoption patterns and potential issues.

### Restrict agent network access <a href="#restrict-agent-network-access" id="restrict-agent-network-access"></a>

AI agents can make arbitrary network requests, potentially accessing unauthorized services or exfiltrating data. Agent Firewall enforces process-level policies that restrict which domains agents can reach and what actions they can perform, preventing unintended data exposure.

### Centralize API key management <a href="#centralize-api-key-management" id="centralize-api-key-management"></a>

Managing individual API keys for AI providers across hundreds of developers creates security risks and administrative overhead. AI Gateway centralizes authentication so users authenticate through Coder, eliminating the need to distribute and rotate provider API keys.

### Standardize MCP tools and servers <a href="#standardize-mcp-tools-and-servers" id="standardize-mcp-tools-and-servers"></a>

Different teams might use different MCP servers and tools with varying security postures. AI Gateway enables centralized MCP administration, allowing organizations to define approved tools and servers that all users can access.

### Measure AI adoption and spend <a href="#measure-ai-adoption-and-spend" id="measure-ai-adoption-and-spend"></a>

Without usage data, it's hard to justify AI tooling investments or identify high-leverage use cases. AI Gateway captures metrics on token spend, adoption rates, and usage patterns to inform decisions about AI strategy.

## GA status and availability <a href="#ga-status-and-availability" id="ga-status-and-availability"></a>

Starting with Coder v2.30 (February 2026), AI Gateway and Agent Firewall are generally available as part of AI Governance.

To learn more about AI Governance, pricing, or trial options, reach out to your <a href="https://coder.com/contact/sales" target="_blank">Coder account team</a>.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/ai-governance/index.md" target="_blank">Edit on GitHub</a>
