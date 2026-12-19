# API types

LLM API endpoint types and the route types that serve them.

Serve clients that send a particular LLM API format.

Clients reach a model through a specific API endpoint, such as the OpenAI Chat Completions endpoint or the native Gemini `models/{model}:generateContent` endpoint. Each endpoint has a matching route type that you set in the `policies.ai.routes` field of an AgentgatewayBackend resource. Requests default to the `Completions` route type, so an endpoint in another format must be mapped explicitly.

This section covers the API types that take configuration of their own. For the full list of route types, and to map several endpoints on the same AgentgatewayBackend, see [Multiple endpoints](/broken/pages/777da9a1070186c9655b5132bb93955b152aee08).

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Gemini</strong></td><td>Send requests through agentgateway in the native Gemini wire format, including streaming and token …</td><td><a href="gemini.md">gemini.md</a></td></tr><tr><td><strong>Decisions and SystemOne</strong></td><td>Route OpenAI Decisions and TypeSafe SystemOne requests through agentgateway and track token usage.</td><td><a href="decisions-and-systemone.md">decisions-and-systemone.md</a></td></tr></tbody></table>

[About](../about.md)[Models](../models/)
