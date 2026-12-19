# Version 1.8.x

Use agentgateway in a Kubernetes environment.

Welcome to the documentation for using agentgateway on Kubernetes!

<br>

Agentgateway is an AI-first, open-source, cloud-native gateway control plane and proxy data plane, that was originally donated to <a href="https://www.linuxfoundation.org/press/linux-foundation-welcomes-agentgateway-project-to-accelerate-ai-agent-adoption-while-maintaining-security-observability-and-governance" target="_blank">the Linux Foundation in 2025</a> and was accepted as an <a href="https://aaif.io/blog/agentgateway-joins-aaif-as-an-open-gateway-for-agentic-ai-infrastructure" target="_blank">Agentic AI Foundation (AAIF) project in 2026</a>.

It is a general-purpose HTTP and gRPC data plane with load balancing, timeouts, retries, TLS, rate limits, authorization, and traffic policies. You can also front ordinary APIs and microservices with the same proxy that you use for LLM inference, MCP tool servers, and A2A agent traffic. This way, you do not need to operate separate “regular” and “AI” gateways. On that foundation, it focuses on implementing the missing pieces <a href="https://www.solo.io/blog/why-do-we-need-a-new-gateway-for-ai-agents" target="_blank">not found in traditional API gateways</a> to support MCP and agentic workloads at scale. The project emphasizes enterprise-grade security, observability, resiliency, reliability, and multi-tenancy features. Agentgateway is built to be the most performant, reliable, and mature LLM/MCP agentic gateway on the market.

Read on to learn how agentgateway addresses the unique demands of agent traffic.

{% hint style="info" %}
**New to agentgateway?** Get started in minutes with the [Quickstart guide](contents/get-started/)!
{% endhint %}

<figure><img src="https://agentgateway.dev/img/architecture.svg" alt=""><figcaption><p>Figure: agentgateway works across compute environments to provide connectivity to various agentic tools, including MCP servers, agents, and OpenAPI endpoints.</p></figcaption></figure>

<figure><img src="https://agentgateway.dev/img/architecture-dark.svg" alt=""><figcaption><p>Figure: agentgateway works across compute environments to provide connectivity to various agentic tools, including MCP servers, agents, and OpenAPI endpoints.</p></figcaption></figure>

## Why agentgateway?

Agentgateway is an open source, agentic-native full HTTP and gRPC proxy, not just an “AI sidecar.” You can put microservice APIs and agentic traffic behind one gateway with shared policies, security, and observability.

Traditional API gateways and reverse proxies route HTTP/gRPC well for many cases, but they are not purpose-built for MCP and A2A, and adapting them is not straightforward. These systems are often optimized for stateless, REST-style interactions—one request in, pick a backend, one response out—with no session context or ongoing connection state.

MCP and A2A are fundamentally different, as outlined in the following table.

| Traditional API Gateway       | Agentgateway                                                        |
| ----------------------------- | ------------------------------------------------------------------- |
| Stateless request/response    | **Stateful JSON-RPC sessions** with long-lived connections          |
| One request → one backend     | **Session fan-out** across multiple MCP servers                     |
| Client-initiated only         | **Bidirectional**: servers can push events (SSE) to clients         |
| Simple routing by path/header | **Protocol-aware routing** that understands JSON-RPC message bodies |
| Static backend mapping        | **Dynamic tool virtualization** on a per-client basis               |

### Challenges traditional gateways can’t solve

* **Multiplexing & fan-out**: A single client request like “list available tools” needs to fan out across multiple backend MCP servers, aggregate responses, and return a unified result.
* **Server-initiated events**: MCP servers can push real-time updates via Server-Sent Events (SSE) that must be properly routed back through the client session.
* **Protocol negotiation**: Graceful handling of protocol upgrades and fallbacks as MCP/A2A specs evolve.
* **Per-session authorization**: Different clients may have access to different tools, requiring dynamic adjustment of what gets exposed.
* **Tool poisoning protection**: Defense against direct tampering, shadowing, and rug-pull attacks on tools.

### Built for performance

Agentgateway is built in **Rust** because performance and memory safety are non-negotiable for stateful, long-lived connections and fan-out patterns. Every millisecond and megabyte counts when managing concurrent sessions across multiple backend servers.

## Features

Agentgateway is a unified data plane built in Rust for high performance and reliability. It handles HTTP and gRPC routing and policies for everyday APIs, adds first-class support for agent protocols including MCP and A2A, and provides a unified interface for LLM consumption—all in one deployment.

### LLM Gateway

Route traffic to major LLM providers through a **unified OpenAI-compatible API**. Seamlessly switch between providers without changing your application code.

Review the following table to compare agentgateway’s support of different LLM provider APIs.

| Provider                                                                                                                                           | Chat Completions | Responses | Messages | Embeddings | Realtime | Count Tokens | Rerank |
| -------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | --------- | -------- | ---------- | -------- | ------------ | ------ |
| <p><img src="https://agentgateway.dev/integrations/providers/openai.svg" alt="" data-size="original"></p><p> OpenAI</p>                            | ✅                | ✅         | ✅¹       | ✅          | ✅        | ✅²           | ⚠️³    |
| <p><img src="https://agentgateway.dev/integrations/providers/anthropic.svg" alt="" data-size="original"></p><p> Anthropic</p>                      | ✅¹               | ◇         | ✅        | -          | -        | ✅            | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/bedrock.svg" alt="" data-size="original"></p><p> Bedrock</p>                          | ✅⁴               | ✅⁴        | ✅⁴       | ✅¹         | -        | ✅⁴           | ✅¹     |
| <p><img src="https://agentgateway.dev/integrations/providers/azure.svg" alt="" data-size="original"></p><p> Azure</p>                              | ✅⁴               | ✅⁴        | ✅⁴       | ✅          | -        | ✅⁴           | ⚠️³    |
| <p><img src="https://agentgateway.dev/integrations/providers/gemini.svg" alt="" data-size="original"></p><p> Gemini</p>                            | ✅¹               | ✅¹        | ✅¹       | ✅          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/vertex.svg" alt="" data-size="original"></p><p> Vertex AI</p>                         | ✅⁴               | ✅⁴        | ✅⁴       | ✅¹         | -        | ✅⁴           | ✅¹     |
| <p><img src="https://agentgateway.dev/integrations/providers/copilot.svg" alt="" data-size="original"></p><p> Copilot</p>                          | ✅⁴               | ✅⁴        | ✅⁴       | ✅          | -        | ✅²           | ⚠️³    |
| <p><img src="https://agentgateway.dev/integrations/providers/cohere.svg" alt="" data-size="original"></p><p> Cohere</p>                            | ✅                | ✅¹        | ✅¹       | ✅          | -        | ✅²           | ✅      |
| <p><img src="https://agentgateway.dev/integrations/providers/ollama.svg" alt="" data-size="original"></p><p> Ollama</p>                            | ✅                | ✅         | ✅¹       | ✅          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/baseten.svg" alt="" data-size="original"></p><p> Baseten</p>                          | ✅                | ✅¹        | ✅        | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/cerebras.svg" alt="" data-size="original"></p><p> Cerebras</p>                        | ✅                | ✅¹        | ✅¹       | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/coreweave.svg" alt="" data-size="original"></p><p> CoreWeave Serverless Inference</p> | ✅                | ✅¹        | ✅¹       | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/deepinfra.svg" alt="" data-size="original"></p><p> Deepinfra</p>                      | ✅                | ✅¹        | ✅        | ✅          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/deepseek.svg" alt="" data-size="original"></p><p> DeepSeek</p>                        | ✅                | ✅         | ✅        | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/groq.svg" alt="" data-size="original"></p><p> Groq</p>                                | ✅                | ✅         | ✅¹       | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/huggingface.svg" alt="" data-size="original"></p><p> Hugging Face</p>                 | ✅                | ✅         | ✅¹       | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/mistral.svg" alt="" data-size="original"></p><p> Mistral</p>                          | ✅                | ✅¹        | ✅¹       | ✅          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/nebius.svg" alt="" data-size="original"></p><p> Nebius Token Factory</p>              | ✅                | ✅¹        | ✅¹       | ✅          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/openrouter.svg" alt="" data-size="original"></p><p> OpenRouter</p>                    | ✅                | ✅         | ✅        | ✅          | -        | ✅²           | ✅      |
| <p><img src="https://agentgateway.dev/integrations/providers/perplexity.svg" alt="" data-size="original"></p><p> Perplexity</p>                    | ◇                | ✅         | ✅¹       | -          | -        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/togetherai.svg" alt="" data-size="original"></p><p> Together AI</p>                   | ✅                | ✅¹        | ✅¹       | ✅          | -        | ✅²           | ✅      |
| <p><img src="https://agentgateway.dev/integrations/providers/xai.svg" alt="" data-size="original"></p><p> xAI</p>                                  | ✅                | ✅         | ✅¹       | -          | ✅        | ✅²           | -      |
| <p><img src="https://agentgateway.dev/integrations/providers/fireworks.svg" alt="" data-size="original"></p><p> Fireworks</p>                      | ✅                | ✅         | ✅        | ✅          | -        | ✅²           | ✅      |
| <p><img src="https://agentgateway.dev/integrations/providers/meta.svg" alt="" data-size="original"></p><p> Meta</p>                                | ✅                | ✅         | ✅        | ◇          | ◇        | ✅²           | ◇      |

Legend:

| Symbol | Meaning                                                                        |
| ------ | ------------------------------------------------------------------------------ |
| ✅      | Supported natively                                                             |
| ✅¹     | Supported via Agentgateway translation                                         |
| ✅²     | Supported by a local estimate by Agentgateway                                  |
| ⚠️³    | Passthrough/provider-dependent; works only with a compatible upstream endpoint |
| ✅⁴     | Supported, but behavior depends on model family or provider route              |
| ◇      | Not currently implemented in Agentgateway                                      |
| -      | Provider does not offer this capability                                        |

For the providers that accept OpenAI Decisions and TypeSafe SystemOne requests, and how agentgateway translates between the two formats, see [Decisions](contents/llm-consumption/api-types/decisions-and-systemone.md#supported-providers).

#### OpenAI-compatible providers

Don’t see your provider? Many LLMs expose OpenAI-compatible APIs. Agentgateway can route to **any provider** that supports the OpenAI API format, including:

* **Cohere**, **CoreWeave Serverless Inference**, **Fireworks**, **Groq**, **Meta**, **Mistral**, **Nebius Token Factory**, **Perplexity**, **Together AI**
* **Ollama**, **LM Studio**, **vLLM**, **llama.cpp** (local models)
* Any custom or self-hosted endpoint with OpenAI-compatible `/v1/chat/completions`

For more information, see the [OpenAI compatible](contents/llm/providers/openai-compatible-providers.md) docs.

#### Self-hosted models & Inference routing

Running your own models on GPU infrastructure? Agentgateway implements the <a href="https://gateway-api-inference-extension.sigs.k8s.io/" target="_blank">Kubernetes Inference Gateway</a> extensions for intelligent routing to local LLM workloads. Route based on:

* **GPU & KV cache utilization** — Send requests to the least-loaded model
* **Prompt criticality** — Prioritize high-priority requests
* **LoRA adapters** — Route to models with specific fine-tuned adapters
* **Work queue depth** — Avoid overloaded inference servers

### MCP Gateway

Connect LLMs to tools and external data sources using the <a href="https://modelcontextprotocol.io/docs/getting-started/intro" target="_blank">Model Context Protocol (MCP)</a>. Agentgateway provides:

* **Tool federation**: Aggregate multiple MCP servers behind a single endpoint
* **Protocol support**: stdio, HTTP/SSE, and Streamable HTTP transports
* **OpenAPI integration**: Expose existing REST APIs as MCP-native tools
* **Authentication & authorization**: Built-in MCP auth spec compliance with OAuth providers (Auth0, Keycloak)

### A2A Gateway

Enable secure communication between AI agents using the <a href="https://github.com/a2aproject/A2A" target="_blank">Agent-to-Agent (A2A)</a> protocol. Agents can:

* Discover each other’s capabilities
* Negotiate interaction modalities (text, forms, media)
* Collaborate on long-running tasks
* Operate without exposing internal state or tools

### Security & Observability

* **Authentication**: JWT, API keys, basic auth, MCP auth spec
* **Authorization**: Fine-grained RBAC with <a href="https://cel.dev/" target="_blank">CEL policy engine</a>
* **Traffic policies**: Rate limiting, CORS, TLS, external authz
* **Observability**: Built-in <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a> metrics, logs, and distributed tracing

### Platform Agnostic

Run agentgateway anywhere—bare metal, VMs, containers, or Kubernetes. Conformant to the <a href="https://gateway-api.sigs.k8s.io/" target="_blank">Kubernetes Gateway API</a> with support for HTTPRoute, GRPCRoute, TCPRoute, and TLSRoute.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Documentation</strong></td><td>How-to guides and concepts for running the agentgateway controller and proxy on Kubernetes.</td><td><a href="contents/documentation.md">documentation.md</a></td></tr><tr><td><strong>Integrations</strong></td><td>Integrate and connect with third-party tools and platforms.</td><td><a href="contents/integrations.md">integrations.md</a></td></tr><tr><td><strong>Reference</strong></td><td>Review reference docs for the agentgateway API, Helm charts, version support, and more.</td><td><a href="contents/reference.md">reference.md</a></td></tr><tr><td><strong>Release notes</strong></td><td>Review what changed in each release, and which versions are supported.</td><td><a href="contents/release-notes.md">release-notes.md</a></td></tr></tbody></table>

[Main (in dev)](https://agentgateway.dev/docs/kubernetes/main/)
