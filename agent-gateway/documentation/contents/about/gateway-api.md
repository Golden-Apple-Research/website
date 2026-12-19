# Gateway API

Learn how agentgateway implements and extends the Kubernetes Gateway API standard.

Agentgateway is based on the <a href="https://gateway-api.sigs.k8s.io/" target="_blank">Kubernetes Gateway API</a>. Gateway API is an official Kubernetes project that focuses on managing L4 and L7 traffic routing in Kubernetes environments. Along with core functionality, Gateway API provides a rich set of extension points for advanced use cases. Agentgateway uses these extension points to provide functionality beyond what is provided by the core Kubernetes API.

## Conformance

Unlike other implementations of Gateway API, agentgateway is the only data plane designed from the ground up for Kubernetes. As a result, agentgateway offers some of the most comprehensive support for the Gateway API.

You can review the conformance test results by version in the <a href="https://gateway-api.sigs.k8s.io/docs/implementations/list/#conformance-levels" target="_blank">Gateway API docs</a>. For example, see the <a href="https://github.com/kubernetes-sigs/gateway-api/tree/main/conformance/reports/v1.7/agentgateway-agentgateway" target="_blank">agentgateway report for Gateway API v1.7</a>.

Gateway API features can graduate from the experimental channel to the standard channel independently of agentgateway releases. The following table distinguishes agentgateway support from upstream channel status. Features marked standard still require experimental CRDs when used with Gateway API versions before their graduation.

| Feature                                                                   | GEP                                                                                   | Status                                  | Gateway API channel |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------- | ------------------- |
| Client Certificate Validation for TLS terminating at the Gateway Listener | <a href="https://gateway-api.sigs.k8s.io/geps/gep-91" target="_blank">GEP-91</a>      | ✅ Supported                             | Standard since 1.5  |
| HTTP Auth                                                                 | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1494" target="_blank">GEP-1494</a>  | ✅ Supported                             | Experimental        |
| Session Persistence                                                       | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1619" target="_blank">GEP-1619</a>  | ❌ Unsupported                           | Experimental        |
| ListenerSets                                                              | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1713/" target="_blank">GEP-1713</a> | ✅ Supported                             | Standard since 1.5  |
| HTTPRoute Retries                                                         | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1731" target="_blank">GEP-1731</a>  | ✅ Supported                             | Standard since 1.7  |
| Gateway API Interaction with Multi-Cluster Services                       | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1748" target="_blank">GEP-1748</a>  | ❌ Unsupported                           | Experimental        |
| CORS Filter                                                               | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1767" target="_blank">GEP-1767</a>  | ✅ Supported                             | Standard since 1.5  |
| TLS based passthrough Route / TLSRoute                                    | <a href="https://gateway-api.sigs.k8s.io/geps/gep-2643" target="_blank">GEP-2643</a>  | ✅ Supported                             | Standard since 1.5  |
| Complete Backend mutual TLS Configuration                                 | <a href="https://gateway-api.sigs.k8s.io/geps/gep-3155" target="_blank">GEP-3155</a>  | ❌ Unsupported (supported via extension) | Standard since 1.5  |
| Retry Budgets                                                             | <a href="https://gateway-api.sigs.k8s.io/geps/gep-3388" target="_blank">GEP-3388</a>  | ❌ Unsupported                           | Experimental        |
| Gateway TLS Updates for HTTP/2 Connection Coalescing                      | <a href="https://gateway-api.sigs.k8s.io/geps/gep-3567" target="_blank">GEP-3567</a>  | ✅ Supported                             | Standard since 1.5  |
| Telemetry API (`XTelemetryPolicy`)                                        | <a href="https://gateway-api.sigs.k8s.io/geps/gep-4768" target="_blank">GEP-4768</a>  | ❌ Unsupported                           | Experimental        |
| Gateway Address Routability                                               | <a href="https://gateway-api.sigs.k8s.io/geps/gep-5093" target="_blank">GEP-5093</a>  | ✅ Supported (`Cluster` only)            | Experimental        |
| Pre-Routing Filters (listener `filters`)                                  | <a href="https://gateway-api.sigs.k8s.io/geps/gep-5224" target="_blank">GEP-5224</a>  | ✅ Supported (`ExternalAuth` only)       | Experimental        |

Address routability and listener filters require the experimental channel of Gateway API 1.7 or later. For more information, see [Request a cluster-only address on the Gateway](../gateway-setup/customize-the-gateway/example-configs.md#routability) and [Listener ExternalAuth filter](/broken/pages/66117ebfe495199ec9449b785fa38dca22b3485c#listener-filter).

## Extensions

To add functionality that is missing in the core Gateway API, agentgateway provides a number of extensions. Some of these add completely novel functionality, such as support for the MCP protocol, while others provide more rich functionality for existing features.

This section describes the extensions that overlap with the core Gateway API. For a full list of extensions, refer to the rest of the documentation.

When a feature is implemented in both the core Gateway API and an extension, you have the choice to use either API.

* If you value building on the portable standard and do not require the additional functionality, then use the core Gateway API.
* If you require the additional functionality, or want the ability to expand to use additional functionality in the future without requiring a migration, then use the agentgateway extension.

| Feature                     | Gateway API                                                                                                                               | Agentgateway extension                         | Differences                                                                                                                                                                                           |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Originating TLS to backends | <a href="https://gateway-api.sigs.k8s.io/reference/api-types/policy/backendtlspolicy/" target="_blank">BackendTLSPolicy</a>               | `AgentgatewayPolicy` `.backend.tls`            | Agentgateway supports mutual TLS (mTLS), automatic SNI and SAN validation, ALPN customization, and the ability to (optionally) disable TLS verification.                                              |
| Header manipulation         | <a href="https://gateway-api.sigs.k8s.io/reference/api-types/httproute/#filters-optional" target="_blank">HTTPRoute header modifier</a>   | `AgentgatewayPolicy` `.traffic.transformation` | Agentgateway supports setting headers based on CEL expressions, rather than just static values.                                                                                                       |
| External Authorization      | <a href="https://gateway-api.sigs.k8s.io/geps/gep-1494/" target="_blank">HTTPRoute ExternalAuth filter</a>                                | `AgentgatewayPolicy` `.traffic.extAuth`        | Agentgateway supports more advanced configuration, such as automatic redirects (to sign-in pages), and more control over request and response processing.                                             |
| HTTP Filters                | <a href="https://gateway-api.sigs.k8s.io/reference/api-types/httproute/#filters-optional" target="_blank">Filters inline in HTTPRoute</a> | `AgentgatewayPolicy` `.traffic`                | Agentgateway allows all policies to be either configured as inline HTTPRoute filters, or as standalone policies attached to objects like Gateway and HTTPRoute, allowing more flexibility and re-use. |

## Comparison with other implementations

The Kubernetes Gateway API has more than 40 <a href="https://gateway-api.sigs.k8s.io/docs/implementations/list/" target="_blank">implementations</a> at the time of this writing. If you are in the process of evaluating a Gateway API implementation, consider the following factors:

**Conformance level**: Is the implementation up to date? The Gateway API docs <a href="https://gateway-api.sigs.k8s.io/docs/implementations/list/#conformance-levels" target="_blank">set three levels of conformance</a>, depending on the level of commitment to the Gateway API by version.

* Prefer conformant implementations that pass tests for the past two releases of the Gateway API, such as kgateway with agentgateway.
* Review the release version-specific conformance reports. If an implementation is not listed, then it might be stale. Many implementations have not been updated for years, making them incompatible with the latest API.
* Confirm that the implementation is generally available. Some implementations might be in beta or alpha, and not yet ready for production use.

**Feature coverage**: Is the implementation correctly implementing the Gateway API specification for features that you use?

* Evaluate each implementation’s conformance report for the version that you want to use. Unlike other conformance programs, Gateway API conformance **does not require passing all (or any) tests**, and instead lets implementations skip features.
* Confirm that basic functionality like HTTP Method matching, request timeouts, and so forth are supported by the implementation. Remember that because implementations can skip features, even a “passing” conformance report does not indicate basic functionality.

**Real-world performance**: Does the implementation behave well in real world scenarios?

* Consider that the conformance reports evaluate the correctness of an implementation in a simple environment. They do not test whether the implementation can scale up to thousands of routes, handle rapidly changing configuration, or gracefully handle changes without downtime.
* Review the unofficial <a href="https://github.com/howardjohn/gateway-api-bench" target="_blank">Gateway API Benchmarks</a> as a starting point for evaluating the behavior of a Gateway API implementation. Agentgateway is featured in <a href="https://github.com/howardjohn/gateway-api-bench/blob/main/README-v2.md" target="_blank">Part 2</a>!

[Architecture](architecture.md)[Policies](policies/)
