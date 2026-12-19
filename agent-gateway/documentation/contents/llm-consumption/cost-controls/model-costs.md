# Model costs

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Price LLM requests with a model cost catalog and expose realized USD costs in logs, traces, and metrics.

Agentgateway computes the realized USD cost of each LLM request from a model cost catalog. For each request that matches a catalog entry, CEL expressions can use `llm.model` to read the resolved model metadata. For each priced request, agentgateway also records the cost in access logs, traces, and metrics, and exposes the values to CEL expressions as `llm.cost` and `llm.costRates`.

Agentgateway ships with a built-in catalog, so requests to common public models are priced without any configuration. The built-in catalog is fixed when your agentgateway version is built. To price newer models, set contracted rates, or add your own models, add catalog sources as described in the following steps.

In Kubernetes mode, you deliver your own catalog as a ConfigMap and reference it from a Gateway-level AgentgatewayParameters resource. For document and optical character recognition (OCR) models that report page usage, such as Mistral OCR on `/v1/ocr`, the catalog can price each processed page. A listener that serves AgentgatewayModel resources detects `/v1/ocr` requests automatically. On an HTTPRoute with an AI backend, map the path to the `Detect` route type in the `spec.backend.ai.routes` field of an AgentgatewayPolicy, such as `"/v1/ocr": "Detect"`. Otherwise, the request is parsed as a chat completion and fails.

## How catalog sources combine

The proxy combines the built-in catalog and your catalog sources into one catalog.

* **Base catalog**: A catalog with a `metadata.generatedAt` timestamp is a complete base catalog. The built-in catalog has this timestamp, and so does every catalog that `agctl catalog import` generates. The proxy uses only the base catalog with the newest timestamp and ignores the others. A freshly imported catalog therefore replaces the built-in catalog.
* **Overlays**: A catalog without `metadata` is an overlay. The proxy applies overlays on top of the base catalog in the order that you list them. A later overlay takes precedence at the model level.

{% hint style="warning" %}
The proxy ignores imported catalogs that are older than its built-in catalog, without a warning. You can remove your imported catalog if the built-in catalog has the rates that you need. To customize rates, omit `metadata` from your catalog. The proxy then applies your catalog as an overlay, regardless of its age.
{% endhint %}

## Step 1: Prepare a catalog

Prepare a catalog by creating your own JSON file or using the `agctl catalog import` command.

### Catalog JSON format

A model catalog is JSON with the following high-level structure. Field names are camelCase, and unknown fields are rejected.

```json
{
  "providers": {
    "<provider-id>": {
      "models": {
        "<model-name>": {
          "rates": {
            "input": "0.0",
            "output": "0.0",
            "cacheRead": "0.0",
            "cacheWrite": "0.0",
            "reasoning": "0.0",
            "inputAudio": "0.0",
            "outputAudio": "0.0"
          },
          "tiers": [
            {
              "contextOver": 200000,
              "rates": {
                "input": "0.0",
                "output": "0.0"
              }
            }
          ],
          "tags": ["<tag>"]
        }
      }
    }
  }
}
```

For page-billed document models, set `perPage` instead of token rates. The following example charges `$0.005` for each page that the Mistral OCR model processes. The provider id must match the provider that serves the model, such as `mistral` for the native Mistral provider.

```json
{
  "providers": {
    "mistral": {
      "models": {
        "mistral-ocr-latest": {
          "rates": { "perPage": "0.005" }
        }
      }
    }
  }
}
```

For audio models that bill by duration, set `perAudioMinute`. The following example charges `$0.006` for each minute of audio that the OpenAI `whisper-1` model transcribes or translates.

```json
{
  "providers": {
    "openai": {
      "models": {
        "whisper-1": {
          "rates": { "perAudioMinute": "0.006" }
        }
      }
    }
  }
}
```

Key points:

* Lookups are by **provider id** (such as `openai`, `anthropic`, or `gcp.gemini`) and **model name** (such as `gpt-4o-mini`).
* Rates are **strings** (exact decimals), in **USD per 1,000,000 tokens**.
* `perPage` is **USD per page** for document or OCR models that report page usage, not USD per 1,000,000 tokens.
* `perAudioMinute` is **USD per minute of audio** for transcription and translation models that report the audio duration, not USD per 1,000,000 tokens.
* If a rate is omitted, the usage falls back to a related rate. Reasoning tokens use the `output` rate, input audio tokens use the `input` rate, and output audio tokens use the `output` rate. Without a `cacheRead` rate, cache-read tokens count as ordinary input at the `input` rate. Without a `cacheWrite` rate, cache-write tokens also count as ordinary input at the `input` rate. Other usage without a rate is not priced.
* `tiers[]` is optional. Each tier selects alternate `rates` when the request context length is **over** the tier’s `contextOver` value. Tiers must be ordered by strictly increasing `contextOver`.
* Set `serviceTier` to `standard`, `flex`, `priority`, `reserved`, `ultrafast`, or `fast` to select rates by served tier. Omit it to match any tier. Omit `contextOver` to apply the rule from zero context tokens. See [Service tiers](model-costs.md#service-tiers) for tier detection. Use `fast` for Anthropic fast mode, which the response reports as `usage.speed: "fast"`.
* Within each `serviceTier` group, `contextOver` values must strictly increase. Entries without `serviceTier` form a separate group. Different groups can reuse `contextOver` values.
* A `serviceTier` tier overlays the rates for the request’s context length. A rate that the `serviceTier` tier omits falls back to the standard rate for that context length.
* To price prompt-cache writes with an extended time to live (TTL) separately, add a `cacheWriteDetails` map beside `cacheWrite` in a model’s `rates` or a tier’s `rates`. The keys are `1h` for Anthropic 1-hour writes and `12h` for OpenAI 12-hour writes, such as `"cacheWriteDetails": {"1h": "10"}`. Writes for a TTL that you omit use the `cacheWrite` rate. For more information, see [Cache writes by TTL](model-costs.md#cache-write-details).
* `tags[]` is optional. Tags describe a model instead of pricing it, so a model entry can carry tags with no rates at all. For more information, see [Model tags](model-costs.md#model-tags).
* A model entry can also carry descriptive metadata. Use `name` for the display name. Use `status` for `alpha`, `beta`, or `deprecated`. If `status` is omitted, the model is generally available.
* Use `released` for a `YYYY-MM-DD` or `YYYY-MM` release date.
* Use `limits` for token limits and `modalities` for accepted input and output types.
* Use `capabilities` for supported features. In `capabilities`, omitted fields are unknown.
* Use `reasoning` for accepted reasoning controls.
* Use `endpoints` for the client endpoint paths that the model serves, such as `"endpoints": ["/embeddings"]`. Model discovery (`/v1/models`) then lists these paths in `preferred_endpoints`, if the provider can serve them. The list replaces the default chat paths, so it can narrow the chat paths or add `/embeddings`, `/rerank`, `/decisions`, `/images/generations`, `/images/edits`, `/audio/speech`, and `/audio/transcriptions`. If you omit `endpoints`, the model is listed with its chat paths. The image and audio paths apply only to `openai` and `custom` providers, and the Vertex AI and Bedrock providers never list `/embeddings` or `/rerank`. The `endpoints` field changes only the discovery response, not how requests are routed.

For example, the following model entry carries pricing and descriptive metadata:

```json
{
  "rates": { "input": "1", "output": "5", "cacheRead": "0.1" },
  "name": "Claude Haiku 4.5",
  "released": "2025-10-15",
  "limits": {
    "context": 200000,
    "output": 64000
  },
  "modalities": {
    "input": ["text", "image", "pdf"],
    "output": ["text"]
  },
  "capabilities": {
    "reasoning": true,
    "structuredOutput": true,
    "toolCall": true,
    "temperature": true
  },
  "reasoning": {
    "budgetTokens": {
      "min": 1024
    }
  }
}
```

The following example adds a Flex tier that applies from zero context tokens, plus a second Flex tier for requests over 200,000 context tokens:

```json
{
  "tiers": [
    {
      "serviceTier": "flex",
      "rates": { "input": "1.0", "output": "6", "cacheRead": "0.1" }
    },
    {
      "contextOver": 200000,
      "serviceTier": "flex",
      "rates": { "input": "2.0", "output": "9", "cacheRead": "0.2" }
    }
  ]
}
```

The following minimal example prices two OpenAI models and one tiered Gemini model:

```json
{
  "providers": {
    "openai": {
      "models": {
        "gpt-4o-mini": {
          "rates": { "input": "0.15", "output": "0.6", "cacheRead": "0.075" }
        }
      }
    },
    "gcp.gemini": {
      "models": {
        "gemini-2.5-pro": {
          "rates": { "input": "1.25", "output": "10", "cacheRead": "0.125" },
          "tiers": [
            {
              "contextOver": 200000,
              "rates": { "input": "2.5", "output": "15", "cacheRead": "0.25" }
            }
          ]
        }
      }
    }
  }
}
```

### Generate a catalog with agctl

Use `agctl catalog import` to generate a catalog JSON file, then load it into a ConfigMap.

1.  Generate a catalog from one or more supported sources. The `--source` flag takes a comma-separated list, and the sources merge in the order that you list them, so a later source overlays an earlier one. By default, `agctl catalog import` imports `models.dev,aws-bedrock-mantle,vertex-pricing`, which prices every provider that the proxy supports, tags the Amazon Bedrock models, and adds Vertex AI service-tier prices. A source is a catalog to import from, not an LLM provider: each source covers one or more providers and contributes rates, tags, or both. To import only a subset of the providers that a source covers, pass a comma-separated list to `--providers`.

    | Source               | What it contributes                                                                                                                                                                                                                                                                                     |
    | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `models.dev`         | Rates for every provider that the proxy supports, from <a href="https://models.dev/" target="_blank">models.dev</a>.                                                                                                                                                                                    |
    | `aws-bedrock-mantle` | Tags for Amazon Bedrock models only, read from the AWS model cards. This source contributes no rates. The tags record which endpoint serves a model, `runtime` or `mantle`, and which request formats the Mantle endpoint accepts.                                                                      |
    | `vertex-pricing`     | Service-tier rates for Vertex AI Gemini models, read from Google Cloud pricing. This source augments models that earlier sources already added.                                                                                                                                                         |
    | `github`             | The curated catalog that the agentgateway project publishes at <a href="https://agentgateway.dev/model-catalog" target="_blank">agentgateway.dev/model-catalog</a>, which covers the models that the agentgateway project tracks rather than everything that models.dev lists. Not imported by default. |

    ```sh
    agctl catalog import --pretty --providers openai,anthropic --out ./catalog.json
    ```

    <div data-gb-custom-block data-tag="hint" data-style="warning" class="hint hint-warning"><p>The <code>--providers</code> flag takes the provider IDs of the source that you import from, and the sources name some providers differently. The <code>models.dev</code> source uses its own IDs, such as <code>google</code> and <code>amazon-bedrock</code>, while the <code>github</code> source uses the agentgateway provider IDs, such as <code>gcp.gemini</code> and <code>aws.bedrock</code>. The sources also handle an unrecognized ID differently. <code>models.dev</code> fails with <code>no providers matched</code>, but <code>github</code> reports <code>imported 0 providers</code> and writes a catalog without that provider. A <code>--providers</code> list that omits Bedrock also makes <code>aws-bedrock-mantle</code> contribute nothing. Check the provider list in the generated file before you load it.</p></div>
2.  Create or update the ConfigMap from the generated file. The `--from-file` syntax sets the data key to `catalog.json`.

    ```sh
    kubectl create configmap my-model-costs \
      --from-file=catalog.json=./catalog.json \
      -n agentgateway-system \
      --dry-run=client -o yaml | kubectl apply -f-
    ```
3.  Review the ConfigMap catalog.

    ```bash
    kubectl describe configmap my-model-costs -n agentgateway-system
    ```

    Example output:

    ```yaml
    Name:         my-model-costs
    Namespace:    agentgateway-system
    Labels:       <none>
    Annotations:  <none>

    Data
    ====
    catalog.json:
    ----
    {
      "providers": {
        "anthropic": {
          "models": {
            "claude-3-5-haiku-latest": {
              "rates": {
                "input": "0.8",
                "output": "4",
                "cacheRead": "0.08",
                "cacheWrite": "1"
              }
            },
    ...   
    ```
4. Reference the ConfigMap from your AgentgatewayParameters resource, as shown in the next section, [Configure a catalog as a ConfigMap](model-costs.md#step-2-configure-a-catalog-as-a-configmap).

### Filter providers and apply import overrides

Use `--exclude-providers` to omit source provider IDs, including when `--providers` selects a broader set. As with `--providers`, use the IDs expected by each source. Exclusions apply during import; a later overlay can add a provider again.

Use `--overlay` to merge a local YAML catalog after all imported sources. For example, save custom tags in `catalog-overrides.yaml`.

```yaml
providers:
  openai:
    models:
      gpt-4o-mini:
        tags: [team-approved]
```

Then generate a catalog with those overrides.

```sh
agctl catalog import \
  --source models.dev \
  --exclude-providers google \
  --overlay ./catalog-overrides.yaml \
  --pretty --out ./catalog.json
```

The overlay can set rates, tiers, or tags. It is merged into the generated output, which still has `metadata.generatedAt` and is loaded as a base catalog. The `--overlay` flag does not produce a separate runtime overlay. To maintain a runtime overlay independently of imported catalog timestamps, load a catalog without `metadata` as a separate source.

For all options, see the [`agctl catalog import`](/broken/pages/d5f9db2fdb774aca8abdccd0367706d84bb309b0) reference.

## Step 2: Configure a catalog as a ConfigMap

1.  Create a ConfigMap that holds the catalog JSON. The ConfigMap must be in the same namespace as the Gateway that references it. By default, the catalog is read from the `catalog.json` data key. If you already created the ConfigMap in [Step 1](model-costs.md#generate-a-catalog-with-agctl), you can skip this step.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: my-model-costs
      namespace: agentgateway-system
    data:
      catalog.json: |
        {
          "providers": {
            "openai": {
              "models": {
                "gpt-4o-mini": {
                  "rates": { "input": "0.15", "output": "0.6", "cacheRead": "0.075" }
                }
              }
            }
          }
        }
    EOF
    ```
2.  Create an AgentgatewayParameters resource that references the ConfigMap as a catalog source. For how multiple sources combine with each other and with the built-in catalog, see [How catalog sources combine](model-costs.md#catalog-precedence).

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayParameters
    metadata:
      name: my-agwp
      namespace: agentgateway-system
    spec:
      modelCatalog:
        sources:
          - configMap:
              name: my-model-costs
              key: catalog.json
    EOF
    ```
3.  Attach the AgentgatewayParameters resource to your Gateway with `infrastructure.parametersRef`. The `key` field is optional and defaults to `catalog.json`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      infrastructure:
        parametersRef:
          name: my-agwp
          group: agentgateway.dev
          kind: AgentgatewayParameters
      listeners:
        - name: http
          port: 80
          protocol: HTTP
          allowedRoutes:
            namespaces:
              from: All
    EOF
    ```

{% hint style="warning" %}
`modelCatalog` is honored only on a **Gateway-level** AgentgatewayParameters resource (attached through `Gateway.spec.infrastructure.parametersRef`). `modelCatalog` is ignored on a GatewayClass-level AgentgatewayParameters resource, because ConfigMap references are resolved from the Gateway’s deployment namespace.
{% endhint %}

## Step 3: Generate traffic

Generate traffic through agentgateway that matches a model entry from the catalog. For example steps, try the [LLM getting started](../../get-started/llm-openai.md).

## Step 4: Use cost data in CEL, logs, traces, and metrics

When a request matches an entry in the catalog, agentgateway populates the following CEL fields:

* `llm.cost`: The realized USD cost of the request. Includes `total` plus per-usage-type components: `input`, `output`, `cacheRead`, `cacheWrite`, `cacheWriteDetails`, `reasoning`, `inputAudio`, `outputAudio`, `pages` for page-billed document models, and `audioDuration` for audio models that bill by duration. Unset when the model cannot be priced.
* `llm.costRates`: The effective USD-per-1,000,000-token rates that were applied, after tier selection. For page-billed document models, `perPage` holds the USD-per-page rate instead. For audio models that bill by duration, `perAudioMinute` holds the USD-per-minute rate. Unset when the model cannot be priced.
* `llm.model`: The resolved model’s catalog metadata, including `id`, `tags`, `limits`, `modalities`, `capabilities`, and `reasoning`. Unset when no catalog entry matches the request provider and model.

`llm.cost.cacheWriteDetails` reports the cost of Anthropic 1-hour and OpenAI 12-hour prompt-cache writes. For more information, see [Cache writes by TTL](model-costs.md#cache-write-details).

For transcription and translation requests, `llm.audioSeconds` holds the audio duration in seconds that the provider reported, even when the model cannot be priced. The audio cost is the duration in minutes multiplied by the `perAudioMinute` rate, so 90 seconds at a rate of `0.006` costs `0.009`. Traces record this cost as `agw.ai.usage.cost.audio_duration`. For an example, see [Audio models](/broken/pages/0eaa608a48ee95666d0bfbe9e3c9d69f5cda36a7#usage-and-cost).

When an Anthropic Messages response reports `usage.iterations`, agentgateway prices each iteration separately and adds the results to get the request cost. If an iteration names a `model` with an exact catalog match, the tokens for that iteration use that model’s catalog entry. Otherwise, the iteration uses the response model.

When a response reports a model, cost lookup uses the response model first. If an Azure response reports a model in the `x-ms-served-model` header, cost lookup can use that header value. Cost lookup lowercases Azure model names and also tries each name without a trailing `-YYYY-MM-DD` or `-YYYYMMDD` version date. If the catalog has no matching entry, lookup uses the request model, then `llm.originalModel`. The lookup order helps a catalog price traffic whose model was rewritten by virtual models, aliases, provider overrides, request body transformations, or Azure responses that report dated model versions.

The request access log includes `agw.ai.usage.cost.total` only for priced LLM requests. When the model cannot be priced, which is a lookup status of `Unpriced` or `Missing` as described in the next step, the access log leaves out the field. For how to view logs and add cost fields, see [Metrics and logs](../metrics-and-logs.md).

### Cache writes by TTL

Anthropic and OpenAI price prompt-cache writes by how long the cache entry lives, its time to live (TTL). Agentgateway prices two extended TTLs separately from other cache writes: Anthropic 1-hour writes (`1h`) and OpenAI Responses API 12-hour writes (`12h`).

The cost data reports these writes separately from other cache writes.

* `llm.cost.cacheWrite` covers only cache writes without an extended TTL, such as Anthropic 5-minute writes.
* `llm.cost.cacheWriteDetails` maps each TTL to its cost. The map contains only TTLs with a non-zero cost, so a request without extended-TTL writes has an empty map.
* `llm.costRates.cacheWriteDetails` maps each TTL to the rate that the catalog sets for it. A TTL that uses the `cacheWrite` rate has no key.
* Traces add `agw.ai.usage.cost.cache_write_details.1h` and `agw.ai.usage.cost.cache_write_details.12h` only when that cost is non-zero.

The keys start with a digit, so read them with index syntax, such as `llm.cost.cacheWriteDetails['1h']`. A lookup of a missing key fails, and the access log leaves out the field. To log `0` instead, check for the key first.

To set the rates and log the cost of 1-hour cache writes, follow these steps.

1.  Add a `cacheWriteDetails` map to a model’s `rates` or to a tier’s `rates` in your catalog JSON. Writes for a TTL that the map omits use the `cacheWrite` rate. The built-in catalog already sets these rates for many Anthropic and OpenAI models.

    ```json
    "claude-opus-5": {
      "rates": {
        "input": "5",
        "output": "25",
        "cacheRead": "0.5",
        "cacheWrite": "6.25",
        "cacheWriteDetails": { "1h": "10" }
      }
    }
    ```
2.  Add the cost of 1-hour cache writes as an access log attribute. The expression checks for the key first, so requests without 1-hour writes log `0`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: cache-write-log
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
      frontend:
        accessLog:
          attributes:
            add:
            - name: cache_write_1h
              expression: "'1h' in llm.cost.cacheWriteDetails ? llm.cost.cacheWriteDetails['1h'] : 0.0"
    EOF
    ```

    Example output:

    ```console
    agentgatewaypolicy.agentgateway.dev/cache-write-log created
    ```
3.  Send a request that writes to the 1-hour cache, and check the proxy logs for the `cache_write_1h` field.

    ```sh
    kubectl logs deployment/agentgateway-proxy -n agentgateway-system | grep cache_write_1h
    ```

    The following log entry is for a request that wrote 400,000 tokens to the 5-minute cache and 600,000 tokens to the 1-hour cache. The 1-hour writes cost `$6`, and the 5-minute writes cost `$2.50`.

    ```console
    ... gen_ai.provider.name=anthropic gen_ai.request.model=claude-opus-5
    gen_ai.usage.cache_creation.input_tokens=1000000 agw.ai.usage.cost.total=8.50075 cache_write_1h=6 ...
    ```

### Service tiers

Agentgateway normalizes the service tier reported in each LLM response to `standard`, `flex`, `priority`, `reserved`, `ultrafast`, or `fast`. CEL expressions access it as `llm.serviceTier`.

Cost calculations match this value to catalog tiers with a `serviceTier` field. Requests without a recorded tier use `standard` rates.

| Provider       | Reported tier and normalized `llm.serviceTier`                                                                                                                                                                              |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI         | `default` becomes `standard`. `flex` stays `flex`. `priority` and `fast` become `priority`. `scale` becomes `reserved`. `ultrafast` stays `ultrafast`.                                                                      |
| Azure          | `default` becomes `standard`. `flex` stays `flex`. `priority` and `fast` become `priority`. `scale` becomes `reserved`.                                                                                                     |
| Anthropic      | `standard` and `priority` stay the same. If the response reports `usage.speed: "fast"`, the tier becomes `fast`.                                                                                                            |
| Amazon Bedrock | `default` and `standard` become `standard`. `flex`, `priority`, `ultrafast`, and `reserved` stay the same.                                                                                                                  |
| Gemini         | `standard`, `flex`, and `priority` stay the same.                                                                                                                                                                           |
| Vertex AI      | `ON_DEMAND` becomes `standard`. `ON_DEMAND_FLEX` becomes `flex`. `ON_DEMAND_PRIORITY` becomes `priority`. `PROVISIONED_THROUGHPUT` becomes `reserved`. Claude models report the Anthropic tiers, `standard` and `priority`. |

OpenAI and Azure `fast` request values map to `priority`. An Anthropic fast-mode response maps to `fast`. The two are different tiers.

Unlisted providers or tiers leave `llm.serviceTier` unset.

Responses from Claude models on Azure AI Foundry follow the Azure row, not the Anthropic row. Because `standard` is not an Azure tier name, a Claude response that reports `standard` leaves `llm.serviceTier` unset. The request still uses `standard` rates.

For Bedrock tier requests and the response header used to detect the tier, see [Service tier](/broken/pages/139599a18611bbc7897163af66f512efd974f2c5#service-tier).

To record the tier in the access log, follow these steps.

1.  Add `llm.serviceTier` as an access log attribute.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: service-tier-log
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
      frontend:
        accessLog:
          attributes:
            add:
            - name: service_tier
              expression: llm.serviceTier
    EOF
    ```

    Example output:

    ```console
    agentgatewaypolicy.agentgateway.dev/service-tier-log created
    ```
2.  Send a chat completion request that asks OpenAI for the priority tier. The request uses the `openai/*` model and the gateway address from the [LLM getting started](../../get-started/llm-openai.md).

    Example output:

    ```console
    "priority"
    ```
3.  Check the proxy logs for the `service_tier` field.

    ```sh
    kubectl logs deployment/agentgateway-proxy -n agentgateway-system | grep service_tier
    ```

    Example output:

    ```console
    ... gen_ai.provider.name=openai gen_ai.request.model=gpt-5.4-nano gen_ai.response.model=gpt-5.4-nano
    agw.ai.original_model=openai/gpt-5.4-nano gen_ai.usage.input_tokens=10 gen_ai.usage.output_tokens=2
    agw.ai.usage.cost.total=0.0000117 service_tier="priority"
    ```

    A request without `service_tier` logs `service_tier="standard"`. A request to a provider that is not in the table has no `service_tier` field.
4.  Optional: Remove the access log policy.

    ```sh
    kubectl delete AgentgatewayPolicy service-tier-log -n agentgateway-system
    ```

    Example output:

    ```console
    agentgatewaypolicy.agentgateway.dev "service-tier-log" deleted from agentgateway-system namespace
    ```

## Step 5: Monitor catalog lookups

Every cost lookup increments the `agentgateway_cost_catalog_lookups_total` counter, labeled with the lookup `status` and the request’s `gen_ai_system` (provider), `gen_ai_request_model`, and `gen_ai_response_model`. Use the lookup to confirm that your catalog prices your traffic.

The `status` label is one of the following values:

| Status      | Meaning                                                                                                                              |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `Exact`     | The provider and model were found in the catalog and priced.                                                                         |
| `Unpriced`  | The model was found, but its catalog entry has no rates, such as an entry with only `tags`.                                          |
| `Missing`   | The provider or model was not found in the catalog.                                                                                  |
| `NoCatalog` | No catalog was available for the lookup. Because the built-in catalog is always loaded, a running proxy does not report this status. |

To view the metric, port-forward the proxy and query the metrics endpoint:

1.  Port-forward the gateway proxy.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15020
    ```
2.  Query the metrics endpoint.

    ```sh
    curl -s http://localhost:15020/metrics | grep agentgateway_cost_catalog_lookups_total
    ```
3.  Review the metrics.

    ```
    agentgateway_cost_catalog_lookups_total{status="NoCatalog",gen_ai_operation_name="chat",gen_ai_system="openai",gen_ai_request_model="gpt-5.4-nano",gen_ai_response_model="gpt-5.4-nano-2026-03-17",bind="80/agentgateway-system/agentgateway-proxy",gateway="agentgateway-system/agentgateway-proxy",listener="http",route="agentgateway-system/openai",route_rule="unknown"} 1
    ```

A rising `Missing` or `Unpriced` count means requests are flowing through models that your catalog does not price. Add the missing providers or models to your catalog and update the ConfigMap.

## Model tags

A tag is a freeform string on a model entry that describes the model rather than pricing it. Tags let one catalog carry model attributes next to cost data, so you can change how agentgateway treats a model by editing the catalog instead of the gateway configuration.

Because tags are independent of pricing, a model entry can carry tags and no rates.

```json
{
  "providers": {
    "copilot": {
      "models": {
        "grok-2": {
          "tags": ["openai_completions"]
        }
      }
    }
  }
}
```

### Chat format tags

Some providers expose different endpoints for different models, so agentgateway keeps a built-in list of accepted request formats per model and converts the client’s request into a format on that list. Tags override that list for a single model, which matters when a provider changes which endpoints a model serves.

| Tag                  | Request format          |
| -------------------- | ----------------------- |
| `openai_completions` | OpenAI Chat Completions |
| `openai_responses`   | OpenAI Responses        |
| `anthropic_messages` | Anthropic Messages      |
| `bedrock_converse`   | Amazon Bedrock Converse |
| `vertex_gemini`      | Google Vertex AI Gemini |

The tags apply as follows.

* A model entry that carries at least one tag from this table replaces the built-in list for that model. Only the formats that you tag are accepted, so list every format that the model serves.
* A model entry with no tags, or with only tags outside this table, keeps the built-in list.
* Agentgateway lowercases the requested model name before it looks up tags. Write model names in the catalog in lowercase; otherwise, the lookup misses, and the built-in list applies.
* A client request in a format that the model does not accept fails with an unsupported conversion error that lists the accepted formats.

These tags apply to the `copilot` provider and to Amazon Bedrock. The `aws-bedrock-mantle` import source sets them on Bedrock models for you.

#### Bedrock

On Bedrock, the tags are narrower than the rules above, because they are read only after the request picks an endpoint.

| Bedrock request                                            | Accepted formats                                                                                                                                                                     |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Resolves to the Runtime endpoint                           | Native OpenAI or Anthropic formats when native support is available. Requests fall back to Bedrock Converse when native support is not available. The chat format tags do not apply. |
| Resolves to the Mantle endpoint, `anthropic.claude*` model | Anthropic Messages only. The chat format tags do not apply.                                                                                                                          |
| Resolves to the Mantle endpoint, any other model           | The formats in the model’s tags, limited to `openai_completions`, `openai_responses`, and `anthropic_messages`. An untagged model falls back to a built-in list.                     |

Under the default endpoint preference, a model tagged both `runtime` and `mantle` resolves to Runtime, so its chat format tags never take effect. For the preference that decides this, see [Bedrock Mantle](/broken/pages/139599a18611bbc7897163af66f512efd974f2c5#bedrock-mantle).

### Bedrock endpoint tags

Two tags record which Amazon Bedrock API surface serves a model. Agentgateway reads them when it picks the endpoint for a chat request, together with the endpoint preference on the Bedrock provider.

| Tag       | Meaning                                                                                                 |
| --------- | ------------------------------------------------------------------------------------------------------- |
| `runtime` | The model is served on the Bedrock Runtime endpoint, which carries the Converse and Invoke APIs.        |
| `mantle`  | The model is served on the Bedrock Mantle endpoint, which carries the native OpenAI and Anthropic APIs. |

A model can carry both tags, which means that either endpoint serves it. Run `agctl catalog import` with the default sources to populate these tags, because `aws-bedrock-mantle` reads them from the AWS model cards. For the preference setting that consumes them, see [Bedrock Mantle](/broken/pages/139599a18611bbc7897163af66f512efd974f2c5#bedrock-mantle).

### Anthropic thinking tags

These tags tell agentgateway which thinking format a model supports when translating a request to Anthropic Messages or Bedrock Converse.

| Tag                 | Meaning                                                                                                                                                             |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `adaptive_thinking` | Supports adaptive thinking with an effort level. When the request asks for reasoning, the translation can use `thinking.type: adaptive` and `output_config.effort`. |
| `legacy_thinking`   | Supports thinking with an explicit token budget. An explicit budget takes precedence when the model supports this format.                                           |

The tags describe model capabilities; adding a tag does not itself request reasoning. For an adaptive-only model, a request with an explicit thinking budget is translated to adaptive thinking, with `high` effort when no effort is supplied. Keep these tags aligned with the model’s actual capabilities.

### Other tags

Tag values that are not listed in the tables above are stored and merged, but agentgateway does not act on them yet.

### How tags merge

Catalog sources are merged in order. Tags merge differently from the pricing fields, so a later source can add a tag without restating the earlier source’s costs.

| Field   | Merge behavior                                                          |
| ------- | ----------------------------------------------------------------------- |
| `rates` | Field by field. A later source overrides only the rates that it sets.   |
| `tiers` | Whole list. A later source that sets `tiers` replaces the earlier list. |
| `tags`  | Union. A later source adds to the earlier tags.                         |

Because tags union, you cannot remove a tag in a later source. To change a model’s tags, edit the source that sets them.

{% hint style="warning" %}
Tag lookup is by model name only, and it ignores the provider. If two providers in your catalog define the same model name and both set tags, only one of the two tag sets is used. Keep tagged model names unique across the providers in your catalog.
{% endhint %}

[Invoice-grade attribution](invoice-grade-attribution.md)[Cost dashboard](cost-dashboard.md)
