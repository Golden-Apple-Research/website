# Overview

Learn about the different policy sections.

The AgentgatewayPolicy custom resource lets you apply traffic management, security, observability, and backend connection policies to your agentgateway resources.

## Policy sections

Each AgentgatewayPolicy has three top-level sections in the `spec` field that control different stages of request processing. You can include one or more of these sections in a single policy.

| Section    | Description                                                                                                                             | Available fields                                                                                                                                                                                                                            |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `frontend` | Controls how the gateway accepts incoming connections. Applies at the gateway level before routing decisions.                           | `tcp`, `tls`, `http`, `networkAuthorization`, `accessLog`, `tracing`                                                                                                                                                                        |
| `traffic`  | Controls how agentgateway processes traffic. Applies at the listener, route, or route rule level. Fields are listed in execution order. | `cors`, `jwtAuthentication`, `basicAuthentication`, `apiKeyAuthentication`, `extAuth`, `authorization`, `rateLimit`, `extProc`, `transformation`, `csrf`, `headerModifiers`, `hostRewrite`, `directResponse`, `buffer`, `timeouts`, `retry` |
| `backend`  | Controls how agentgateway connects to destination backends. Applies at the backend, service, route, or gateway level.                   | `tcp`, `tls`, `http`, `tunnel`, `transformation`, `auth`, `authorization`, `extAuth`, `health`, `ai`, `mcp`                                                                                                                                 |

### Backend policy fields

A `traffic` policy processes a request as it passes through a Gateway listener or route. A `backend` policy applies to the destination that agentgateway selects for that request, and each field configures one aspect of the connection to it.

Combine fields in one policy when they share a target and a lifecycle. For the resources that each field can attach to, and for how two policies that set the same field merge, see [Targeting and merging](targeting-and-merging.md).

| Field                    | Purpose                                                                               | Guide                                                                                                                                                  |
| ------------------------ | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `backend.tcp`            | Set the connection timeout and TCP keepalive probes.                                  | [Backend timeouts](../../resiliency/timeouts/backend-timeouts.md) and [HTTP connection settings](../../resiliency/http-connection-settings.md#backend) |
| `backend.http`           | Select the upstream HTTP version and set the backend response deadline.               | [Backend timeouts](../../resiliency/timeouts/backend-timeouts.md) and [HTTP connection settings](../../resiliency/http-connection-settings.md#backend) |
| `backend.tls`            | Originate TLS or mutual TLS (mTLS) and configure certificate validation.              | [Backend TLS](../../security/backendtls.md)                                                                                                            |
| `backend.tunnel`         | Reach the destination through an HTTP CONNECT proxy.                                  | [Policy API reference](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80)                                                                         |
| `backend.auth`           | Add credentials or exchange, sign, or pass through tokens for the destination.        | [Backend authentication](../../security/backend-authentication/)                                                                                       |
| `backend.authorization`  | Authorize requests after agentgateway selects the destination backend.                | [Authorization](/broken/pages/6ace62767ffe536e8dc64289140a3d895398b2e4)                                                                                |
| `backend.extAuth`        | Run external authorization after agentgateway selects the destination.                | [Bring your own external authorization service](/broken/pages/66117ebfe495199ec9449b785fa38dca22b3485c)                                                |
| `backend.transformation` | Transform requests sent to the destination and responses returned from it.            | [Transformations](../../traffic-management/transformations/)                                                                                           |
| `backend.health`         | Detect unhealthy endpoints, evict them, and restore them after recovery.              | [Backend health](../../resiliency/backend-health.md)                                                                                                   |
| `backend.ai`             | Configure prompt guards, routing, transformations, and other AI-specific behavior.    | [LLM features](../../llm-consumption/)                                                                                                                 |
| `backend.mcp`            | Configure Model Context Protocol (MCP) authorization, authentication, and guardrails. | [MCP features](../../mcp-connectivity/)                                                                                                                |

## Example guides

Check out the following sections for policy examples.

[Security ](../../security/)[Traffic management ](../../traffic-management/)[Resiliency](../../resiliency/)[Policy processing order](policy-processing-order.md)
