# AI Gateway

<details open>

<summary>On this page</summary>



</details>

<img src="../../.gitbook/assets/aibridge_diagram.png" alt="AI Gateway diagram" height="740" width="1810">

AI Gateway is a smart gateway for AI. It acts as an intermediary between your users' coding agents / IDEs and providers like OpenAI and Anthropic. By intercepting all the AI traffic between these clients and the upstream APIs, AI Gateway can record user prompts, token usage, and tool invocations. AI Gateway supports clients running inside or outside Coder workspaces. You can run the gateway inside the Coder control plane (`coderd`) or as a [standalone service](/broken/pages/b0668693160a9d89ea974fae65c52208eaf07da5).

AI Gateway solves 3 key problems:

1.  **Centralized authn/z management**: no more issuing & managing API tokens for OpenAI/Anthropic usage.

    Users use their Coder session or API tokens to authenticate with `coderd`, and `coderd` securely communicates with the upstream APIs on their behalf.
2. **Auditing and attribution**: all interactions with AI services, whether autonomous or human-initiated, are audited and attributed back to a user.
3. **Centralized MCP administration**: define a set of approved Model Context Protocol (MCP) servers and tools which your users can use.

{% hint style="info" %}
AI Gateway is part of [AI Governance](../), which is included with a Premium license.

AI Gateway was previously known as "AI Bridge". Visit [Rebranding Migration](/broken/pages/aa3b5beba7efd4ab497a9dc1161e5f9b49a9d791) for details.
{% endhint %}

## When to use AI Gateway <a href="#when-to-use-ai-gateway" id="when-to-use-ai-gateway"></a>

As large language model (LLM) adoption grows, administrators need centralized auditing, monitoring, and token management. AI Gateway enables organizations to manage AI tooling access for thousands of engineers from a single control plane.

If you are an administrator or devops leader looking to:

* Measure AI tooling adoption across teams or projects
* Establish an audit trail of prompts, issues, and tools invoked
* Manage token spend in a central dashboard
* Investigate opportunities for AI automation
* Uncover high-leverage use cases last

AI Gateway is best suited for organizations facing these centralized management and observability challenges.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Set up AI Gateway](/broken/pages/e16f81ada4d7892b4178a69781d4d88b6d3ce1cf) on your Coder deployment
* Optionally, [deploy AI Gateway as a standalone service](/broken/pages/b0668693160a9d89ea974fae65c52208eaf07da5)
* [Configure AI clients](/broken/pages/7ab005609542d06176a5b1399b65a7bcce2bbf04) to use AI Gateway
* [Configure MCP servers](/broken/pages/502eff244d4a15d97c2d81234737fb7379b58d93) for tool access
* [Audit AI sessions](/broken/pages/babf1d9e6ed94877573c89ab59e4a774e0bb3045)
* [Monitor usage and metrics](/broken/pages/f4962c553c0658cf49e05946e958587db979d00e) and [configure data retention](/broken/pages/e16f81ada4d7892b4178a69781d4d88b6d3ce1cf#data-retention)
* [Reference documentation](/broken/pages/8d28d0dc313382ca33e86609fff18da875121c92)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/ai-governance/ai-gateway/index.md" target="_blank">Edit on GitHub</a>
