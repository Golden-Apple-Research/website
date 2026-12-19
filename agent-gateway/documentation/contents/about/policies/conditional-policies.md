# Conditional policies

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas.

Run different variants of a policy on the same route based on a CEL expression evaluated against the request.

## Conditional policies

A policy normally applies the same configuration to every request on the route it attaches to. Conditional execution lets you nest a list of policy variants under a `conditional` field. Each variant has a CEL**CEL (Common Expression Language)**&#x41; simple expression language used throughout agentgateway to enable flexible configuration. CEL expressions can access request context, JWT claims, and other variables to make dynamic decisions. expression that determines whether it applies. For each request, agentgateway evaluates the entries in order and runs the first variant whose expression returns `true`.

A common use case is choosing between two external authorization servers based on the request. For example, you might send admin paths to a stricter authorization server and route everything else to a standard one.

The following policies support conditional execution:

* External authorization (`extAuth`)
* External processing (`extProc`)
* Rate limiting (`rateLimit`)
* Transformations (`transformation`)
* Direct response (`directResponse`)

For details on how to write the CEL expressions that go in each `condition` field, see the [CEL expressions reference](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0).

### How conditional execution works

* **First match wins.** Agentgateway evaluates each `conditional` entry in the order you list them and runs the first variant whose `condition` evaluates to `true`. Subsequent entries are not evaluated.
* **Optional fallback.** An entry without a `condition` is the unconditional fallback. It must be the last entry in the list, and you can have at most one. If no condition matches and there is no fallback, the policy does not run for that request.
* **Mutually exclusive with the inline form.** For a given policy, set either the top-level fields or the `conditional` list, not both.
* **Limits.** A `conditional` list can have between 1 and 16 entries.

### Examples

Review the following examples to see how conditional policies work. Conditional execution works the same way for every supported policy. The following examples show one configuration per policy type.

#### Multiple ext auth servers

Route to one of two external authorization servers based on the request path. Requests to a path that starts with `/admin` go to a stricter authorization server. The fallback entry handles every other request.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: conditional-extauth
  namespace: default
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: my-route
  traffic:
    extAuth:
      conditional:
      # Admin paths go to the stricter authorization server.
      - condition: request.path.startsWith("/admin")
        policy:
          backendRef:
            name: auth-strict
            port: 9000
          grpc: {}
          failureMode: FailClosed
      # Fallback for every other request. No condition, must be last.
      - policy:
          backendRef:
            name: auth-standard
            port: 9000
          grpc: {}
          failureMode: FailClosed
```

#### Different rate limits

Apply a stricter rate limit to write requests and a looser limit to all other traffic.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: conditional-ratelimit
  namespace: default
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: my-route
  traffic:
    rateLimit:
      conditional:
      - condition: request.method == "POST" || request.method == "PUT" || request.method == "DELETE"
        policy:
          local:
          - requests: 10
            unit: Minutes
      - policy:
          local:
          - requests: 100
            unit: Minutes
```

#### Transform internal traffic

Add a tracing header when the request includes an `x-internal: true` header. With no fallback entry, agentgateway skips the transformation on every other request.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: conditional-transform
  namespace: default
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: my-route
  traffic:
    transformation:
      conditional:
      - condition: request.headers["x-internal"] == "true"
        policy:
          request:
            add:
            - name: x-trace-source
              value: '"internal"'
```

#### Filter LLM chats with extproc

Send requests on a path that starts with `/v1/chat` through an external processor. Every other request bypasses the processor.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: conditional-extproc
  namespace: default
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: my-route
  traffic:
    extProc:
      conditional:
      - condition: request.path.startsWith("/v1/chat")
        policy:
          backendRef:
            name: content-filter
            port: 9100
```

#### Short-circuit deprecated paths with a direct response

Return a `410 Gone` response for any path that starts with `/v0/`. Every other request proceeds to the backend.

```yaml
apiVersion: agentgateway.dev/v1alpha1
kind: AgentgatewayPolicy
metadata:
  name: conditional-direct-response
  namespace: default
spec:
  targetRefs:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: my-route
  traffic:
    directResponse:
      conditional:
      - condition: request.path.startsWith("/v0/")
        policy:
          status: 410
          body: "This API version is no longer available. Use /v1/."
```

[Targeting and merging](targeting-and-merging.md)
