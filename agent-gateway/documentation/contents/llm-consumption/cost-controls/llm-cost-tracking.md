# LLM cost tracking

Verified : Automated tests passed for: End-to-end run: Every step ran in a fresh test environment and the results were checked.

Track and monitor LLM costs per request using token usage metrics.

Track and monitor LLM costs per request using token usage metrics.

{% hint style="info" %}
This guide _estimates_ cost from token usage metrics by applying your own pricing model in PromQL. To have agentgateway compute the _realized_ USD cost of each request from a model cost catalog and expose it in logs, traces, metrics, and CEL, see [Model costs](model-costs.md).
{% endhint %}

## About

Cost tracking (also known as spend monitoring or usage tracking) helps you monitor and control expenses from LLM API calls. Agentgateway automatically tracks token consumption for every request and response, which you can turn into cost in two ways.

| Approach                        | What it does                                                                                                                                                                                                     | When to use it                                                                                                                   |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| **Realized cost (recommended)** | agentgateway computes the exact USD cost of each request from a [model cost catalog](model-costs.md) and exposes it in logs, traces, metrics, and CEL as `agw.ai.usage.cost.*`, `llm.cost`, and `llm.costRates`. | You want per-request dollar cost, accurate cache and tiered pricing, and cost available to policies and access logs.             |
| **Estimated cost (this guide)** | You apply your own per-token pricing to the `agentgateway_gen_ai_client_token_usage` metric in PromQL to estimate aggregate cost.                                                                                | You have no catalog configured, or you want ad hoc aggregate cost math and alerts in Prometheus without changing gateway config. |

For most deployments, configure a [model cost catalog](model-costs.md) first so that cost is computed for you. Use the PromQL approach in this guide when you need aggregate spend estimates, dashboards, or alerts on top of the raw token metrics.

You can use the token metrics in this guide to:

* Estimate costs per request, per user, or per model
* Set up budget alerts and spending limits
* Analyze usage patterns to optimize costs
* Generate cost reports for chargeback or showback

This guide shows you how to access token usage data and estimate costs from that data.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Set up access to the OpenAI LLM provider](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c).

## Set up observability

To set up advanced observability with Grafana, Prometheus, and OpenTelemetry for cost dashboards and alerts, see the [OTel stack guide](/broken/pages/4bfa603e198bb67c587591b81598e7ee96dcd499).

## View token usage metrics

Agentgateway exposes the `agentgateway_gen_ai_client_token_usage` Prometheus metric that tracks input and output tokens for each request.

1.  Port-forward the agentgateway proxy on port 15020.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15020 &
    sleep 2
    ```
2. Open the agentgateway <a href="http://localhost:15020/metrics" target="_blank">metrics endpoint</a>.
3.  Look for the `agentgateway_gen_ai_client_token_usage` metric. This histogram includes labels that identify each request:

    * `gen_ai_token_type`: Whether the metric measures `input` or `output` tokens
    * `gen_ai_operation_name`: The operation type, such as `chat` or `embeddings`. For all values, see [Operation names](/broken/pages/dd63e8c7c93bfc86e95b3fac49c7bbec945b3349#operation-names)
    * `gen_ai_system`: The LLM provider, such as `openai` or `anthropic`
    * `gen_ai_request_model`: The model used for the request
    * `gen_ai_response_model`: The model that responded (may differ from requested model)

    Example metric output:

    ```
    agentgateway_gen_ai_client_token_usage_bucket{gen_ai_operation_name="chat",gen_ai_request_model="gpt-4",gen_ai_response_model="gpt-4-0613",gen_ai_system="openai",gen_ai_token_type="input",le="100"} 5
    agentgateway_gen_ai_client_token_usage_sum{gen_ai_operation_name="chat",gen_ai_request_model="gpt-4",gen_ai_response_model="gpt-4-0613",gen_ai_system="openai",gen_ai_token_type="input"} 342
    agentgateway_gen_ai_client_token_usage_count{gen_ai_operation_name="chat",gen_ai_request_model="gpt-4",gen_ai_response_model="gpt-4-0613",gen_ai_system="openai",gen_ai_token_type="input"} 5
    ```

    The `_sum` suffix shows total tokens consumed, and `_count` shows the number of requests.

For more information about the token usage metric, see the <a href="https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-metrics/" target="_blank">Semantic conventions for generative AI metrics</a> in the OpenTelemetry documentation.

## Calculate costs from token metrics

{% hint style="info" %}
This section estimates cost by applying pricing that you maintain by hand. If you configure a [model cost catalog](model-costs.md), agentgateway computes the realized USD cost for you and exposes `agw.ai.usage.cost.total` in access logs and `llm.cost` in CEL, so you do not need the manual formulas below.
{% endhint %}

To estimate costs, multiply token counts by your provider’s pricing. Most LLM providers charge separately for input tokens and output tokens.

### Common pricing models

Check your LLM provider’s pricing page for current rates. Most providers charge separately for input tokens and output tokens, with prices varying by model and usage. Refer to the LLM provider docs.

* <a href="https://openai.com/business/pricing/" target="_blank">OpenAI pricing</a>
* <a href="https://claude.com/pricing" target="_blank">Anthropic pricing</a>
* <a href="https://aistudio.google.com/docs/pricing" target="_blank">Google AI pricing</a>
* <a href="https://aws.amazon.com/bedrock/pricing/" target="_blank">AWS Bedrock pricing</a>
* <a href="https://azure.microsoft.com/en-us/pricing/details/azure-openai/" target="_blank">Azure OpenAI pricing</a>

### Cost calculation formula

Use this formula to calculate the cost per request:

```
cost = (input_tokens / 1,000,000 × input_price) + (output_tokens / 1,000,000 × output_price)
```

Example calculation for a GPT-4 request with 500 input tokens and 1,000 output tokens:

```
cost = (500 / 1,000,000 × $30.00) + (1,000 / 1,000,000 × $60.00)
     = $0.015 + $0.060
     = $0.075
```

### Query costs with PromQL

If you have Prometheus set up, you can query aggregate costs using PromQL. This example calculates total cost for GPT-4 requests over the last hour:

```promql
# Total input cost for GPT-4 (assuming $30 per 1M input tokens)
(sum(rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_request_model="gpt-4",gen_ai_token_type="input"}[1h])) / 1000000) * 30

# Total output cost for GPT-4 (assuming $60 per 1M output tokens)
(sum(rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_request_model="gpt-4",gen_ai_token_type="output"}[1h])) / 1000000) * 60

# Combined total cost per hour
((sum(rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_request_model="gpt-4",gen_ai_token_type="input"}[1h])) / 1000000) * 30) + ((sum(rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_request_model="gpt-4",gen_ai_token_type="output"}[1h])) / 1000000) * 60)
```

## Track costs per user

To track costs per user, combine token metrics with user identification from API keys or JWT claims. For a complete example that integrates API keys, token budgets, and cost tracking, see the [virtual key management guide](virtual-keys.md).

1. Set up API key authentication to identify users. See the [API key management guide](../provider-api-keys.md) for details.
2.  Query metrics filtered by user ID. The `X-User-ID` header value is available in Prometheus labels when you configure rate limiting with user identification.

    Example PromQL query for per-user costs:

    ```promql
    # Cost per user over the last 24 hours
    sum by (user_id) (
      ((rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_token_type="input"}[24h]) / 1000000) * 30) +
      ((rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_token_type="output"}[24h]) / 1000000) * 60)
    )
    ```

## Set up cost alerts

Use Prometheus AlertManager to trigger alerts when costs exceed thresholds.

Example alert rule for daily spending over $100:

```yaml
groups:
- name: llm_cost_alerts
  rules:
  - alert: HighDailyCost
    expr: |
      (
        (sum(rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_token_type="input"}[24h]) * 86400) / 1000000 * 30) +
        (sum(rate(agentgateway_gen_ai_client_token_usage_sum{gen_ai_token_type="output"}[24h]) * 86400) / 1000000 * 60)
      ) > 100
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "Daily LLM costs exceed $100"
      description: "Estimated daily cost is {{ $value | humanize }}. Review usage patterns."
```

## View costs in OpenTelemetry traces

OpenTelemetry traces include token usage as span attributes. You can view per-request token counts in your tracing backend (such as Grafana Tempo, Jaeger, or Langfuse).

1. Set up OpenTelemetry tracing. See the [tracing guide](/broken/pages/ff273a5bc0641cb8acf2f114b4966b3a40030191) for setup instructions.
2. Search for traces with LLM requests. Each trace includes these attributes:
   * `gen_ai.usage.input_tokens`: Number of input tokens, including the tokens read from or written to the prompt cache. For more information, see [Token usage fields](../metrics-and-logs.md#token-usage-fields).
   * `gen_ai.usage.output_tokens`: Number of output tokens
   * `gen_ai.request.model`: Model used
   * `gen_ai.response.model`: Model that responded
3. Calculate costs using the same formula as above, using the token counts from trace attributes.

{% hint style="info" %}
With a [model cost catalog](model-costs.md) configured, traces also include the realized cost breakdown directly (`agw.ai.usage.cost.total`, `agw.ai.usage.cost.input`, `agw.ai.usage.cost.output`, `agw.ai.usage.cost.cache_read`, and so on), so you can view per-request dollar cost in your tracing backend without calculating it.
{% endhint %}

## Enforce spending limits

To enforce per-user spending limits, combine cost tracking with rate limiting:

1. Set up token-based rate limiting with global rate limit descriptors that use `unit: Tokens`, keyed by a per-user value such as the `X-User-ID` header. See the [budget and spend limits guide](budget-and-spend-limits.md). If the budget does not need to be shared across proxy replicas, set `local[].key` instead. This field enforces a claim-level budget with no external rate limit service. See [Claim-level budget limits](../rate-limiting-for-llms.md#claim-level).
2. Configure the daily token limit based on your budget. For example, a $10 daily budget for GPT-4 allows approximately 166,000 input tokens or 166,000 output tokens (assuming mixed usage).
3. Monitor actual spending with the metrics queries shown above to ensure rate limits align with budget goals.

For more information, see the [budget and spend limits guide](budget-and-spend-limits.md).

[Cost dashboard](cost-dashboard.md)[Budget and spend limits](budget-and-spend-limits.md)
