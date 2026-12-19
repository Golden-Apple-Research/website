# Cost controls

Attribute, observe, enforce, and optimize LLM spend through agentgateway.

Control LLM spend end to end, in stages:

* **Attribute**: Tie usage to teams and keys with [virtual keys](virtual-keys.md), and carry the attribution value onto the cloud provider’s own bill with [invoice-grade attribution](invoice-grade-attribution.md).
* **Observe**: Compute the realized USD cost of every request with a [model cost catalog](model-costs.md), see spend by model, provider, and user in the built-in [cost dashboard](cost-dashboard.md), or estimate it from token metrics with [LLM cost tracking](llm-cost-tracking.md).
* **Enforce**: Set per-key and per-route spend caps with [budget and spend limits](budget-and-spend-limits.md), built on [rate limiting](../rate-limiting-for-llms.md).

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Virtual keys</strong></td><td>Protect provider credentials with virtual keys, then add optional token budgets and usage tracking.</td><td><a href="virtual-keys.md">virtual-keys.md</a></td></tr><tr><td><strong>Invoice-grade attribution</strong></td><td>Carry a validated caller identity into AWS and Google Cloud billing records, so LLM spend is …</td><td><a href="invoice-grade-attribution.md">invoice-grade-attribution.md</a></td></tr><tr><td><strong>Model costs</strong></td><td>Price LLM requests with a model cost catalog and expose realized USD costs in logs, traces, and …</td><td><a href="model-costs.md">model-costs.md</a></td></tr><tr><td><strong>Cost dashboard</strong></td><td>View LLM spend, tokens, and traffic in the built-in UI when running agentgateway on Kubernetes.</td><td><a href="cost-dashboard.md">cost-dashboard.md</a></td></tr><tr><td><strong>LLM cost tracking</strong></td><td>Track and monitor LLM costs per request using token usage metrics.</td><td><a href="llm-cost-tracking.md">llm-cost-tracking.md</a></td></tr><tr><td><strong>Budget and spend limits</strong></td><td>Control LLM spending by enforcing token budget limits per API key or user.</td><td><a href="budget-and-spend-limits.md">budget-and-spend-limits.md</a></td></tr></tbody></table>

[Provider API keys](../provider-api-keys.md)[Load balancing](../load-balancing.md)
