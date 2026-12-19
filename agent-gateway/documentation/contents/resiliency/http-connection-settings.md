# HTTP connection settings

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure and manage HTTP connections to an upstream service.

You can use an AgentgatewayPolicy to apply HTTP connection settings to the agentgateway proxy. These settings include the maximum buffer size, HTTP/1.1 idle timeouts and header limits, and HTTP/2 flow control and keepalive. Some settings apply only to HTTP/1.1 or only to HTTP/2, as noted in each section.

## Before you begin

1. Set up an [agentgateway proxy](../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../install/sample-app.md).

## Maximum buffer size

Fine-tune connection speeds for read and write operations by setting a connection buffer limit (`maxBufferSize`). You can use this setting for both HTTP/1 and HTTP/2 connections.

[BufferingConfigure a buffer size setting.](../traffic-management/buffering.md)

## HTTP/1.1 settings

Use these settings to control header limits and idle connection behavior for HTTP/1.1 connections.

### Idle timeouts

Set an idle timeout for HTTP/1 traffic to terminate the connection to a downstream or upstream service if there are no active streams.

[Idle timeoutsConfigure an idle timeout setting.](timeouts/idle-timeouts.md)

### Max headers

Set the maximum number of headers allowed in HTTP/1.1 requests.

1.  Create an AgentgatewayPolicy that applies the HTTP/1.1 connection configuration to the proxy.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: http1
      namespace: agentgateway-system
    spec:
      targetRefs:
      - kind: Gateway
        name: agentgateway-proxy
        group: gateway.networking.k8s.io
      frontend:
        http:
          http1MaxHeaders: 15
    EOF
    ```

    | Setting           | Description                                                                                                        |
    | ----------------- | ------------------------------------------------------------------------------------------------------------------ |
    | `http1MaxHeaders` | The maximum number of headers allowed in HTTP/1.1 requests. Requests that exceed the limit receive a 431 response. |
2.  Port-forward the gateway proxy on port 15000.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000
    ```
3.  Get the config dump and verify that the policy is set as you configured it.

    Example `jq` command:

    ```sh
    curl -s http://localhost:15000/config_dump | jq '[.policies[] | select(.policy.frontend != null and .policy.frontend.hTTP != null and .policy.frontend.hTTP.http1IdleTimeout != null)] | .[0]'
    ```

    Example output:

    http://localhost:15000/config\_dump

    <table data-header-hidden><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><pre><code> 1
     2
     3
     4
     5
     6
     7
     8
     9
    10
    11
    12
    13
    14
    15
    16
    17
    18
    19
    20
    21
    22
    23
    24
    25
    26
    27
    28
    29
    </code></pre></td><td><pre class="language-json"><code class="lang-json">{
      "key": "frontend/agentgateway-system/http1:frontend-http:agentgateway-system/agentgateway-proxy",
      "name": {
        "kind": "AgentgatewayPolicy",
        "name": "http1",
        "namespace": "agentgateway-system"
      },
      "target": {
        "gateway": {
         "gatewayName": "agentgateway-proxy",
         "gatewayNamespace": "agentgateway-system",
         "listenerName": null
       }
     },
     "policy": {
       "frontend": {
         "hTTP": {
           "maxBufferSize": null,
           "http1MaxHeaders": 15,
           "http1IdleTimeout": null,
           "http2WindowSize": null,
           "http2ConnectionWindowSize": null,
           "http2FrameSize": null,
           "http2KeepaliveInterval": null,
           "http2KeepaliveTimeout": null
         }
       }
     }
    }
    </code></pre></td></tr></tbody></table>
4. Optional: Clean up and remove the AgentgatewayPolicy.

```sh
kubectl delete AgentgatewayPolicy http1 -n agentgateway-system
```

## HTTP/2 settings

Use these settings to tune HTTP/2 flow control, which governs how much data can be in-flight at the stream and connection levels.

### Flow control

1.  Create an AgentgatewayPolicy that applies HTTP/2 flow control configuration to the proxy.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: http2-flow
      namespace: agentgateway-system
    spec:
      targetRefs:
      - kind: Gateway
        name: agentgateway-proxy
        group: gateway.networking.k8s.io
      frontend:
        http:
          http2WindowSize: 1048576
          http2ConnectionWindowSize: 4194304
          http2FrameSize: 65536
    EOF
    ```

    | Setting                     | Description                                                                                                                                                                                                                                                                                |
    | --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `http2WindowSize`           | Controls how many bytes can be in-flight on a single HTTP/2 stream before the sender must wait for a `WINDOW_UPDATE` acknowledgment. Setting this to 1 means the client can only send 1 byte at a time per stream, essentially halting all throughput. The default is 65,535 bytes (64KB). |
    | `http2ConnectionWindowSize` | The initial window size for connection-level flow control for received data. This settings controls the total bytes in-flight across all streams on a single connection combined.                                                                                                          |
    | `http2FrameSize`            | The maximum size of a single HTTP/2 DATA frame the gateway accepts. The HTTP/2 protocol minimum (and default) is 16,384 bytes. 17000 is a modest bump above that default, allowing slightly larger frames and potentially fewer round-trips for larger payloads.                           |
2.  Port-forward the gateway proxy on port 15000.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000
    ```
3.  Get the config dump and verify that the policy is set as you configured it.

    Example `jq` command:

    ```sh
    curl -s http://localhost:15000/config_dump | jq '[.policies[] | select(.policy.frontend != null and .policy.frontend.hTTP != null and .policy.frontend.hTTP.http2WindowSize != null)] | .[0]'
    ```

    Example output:

    http://localhost:15000/config\_dump

    <table data-header-hidden><thead><tr><th></th><th></th></tr></thead><tbody><tr><td><pre><code> 1
     2
     3
     4
     5
     6
     7
     8
     9
    10
    11
    12
    13
    14
    15
    16
    17
    18
    19
    20
    21
    22
    23
    24
    25
    26
    27
    28
    29
    </code></pre></td><td><pre class="language-json"><code class="lang-json">{
      "key": "frontend/agentgateway-system/http2-flow:frontend-http:agentgateway-system/agentgateway-proxy",
      "name": {
        "kind": "AgentgatewayPolicy",
        "name": "http2-flow",
        "namespace": "agentgateway-system"
      },
      "target": {
        "gateway": {
         "gatewayName": "agentgateway-proxy",
         "gatewayNamespace": "agentgateway-system",
         "listenerName": null
       }
     },
     "policy": {
       "frontend": {
         "hTTP": {
           "maxBufferSize": null,
           "http1MaxHeaders": null,
           "http1IdleTimeout": null,
           "http2WindowSize": 1048576,
           "http2ConnectionWindowSize": 4194304,
           "http2FrameSize": 65536,
           "http2KeepaliveInterval": null,
           "http2KeepaliveTimeout": null
         }
       }
     }
    }
    </code></pre></td></tr></tbody></table>
4. Optional: Clean up and remove the AgentgatewayPolicy.

```sh
kubectl delete AgentgatewayPolicy http2-flow -n agentgateway-system
```

### Keepalive

Manage idle and stale connections with HTTP/2 keepalive.

[KeepaliveConfigure keepalive connection settings.](keepalive.md#http-keepalive)

## Backend connections

The `frontend` settings on this page tune the connections that clients open to the gateway. To tune the connections that the gateway opens to a destination, set the `backend` section of an AgentgatewayPolicy instead.

{% hint style="warning" %}
The `backend.tcp` fields existed in earlier versions, but the controller did not translate them, so a policy that set them had no effect. Version 1.5 implements them. Review any policy that already sets `backend.tcp`, because the values now apply to real traffic.
{% endhint %}

1.  Create an AgentgatewayPolicy that tunes the connection to the httpbin backend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: httpbin-connection
      namespace: httpbin
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        name: httpbin
      backend:
        tcp:
          connectTimeout: 3s
          keepalive:
            time: 60s
            interval: 30s
            retries: 5
        http:
          requestTimeout: 30s
    EOF
    ```

    | Setting                  | Description                                                                                                          |
    | ------------------------ | -------------------------------------------------------------------------------------------------------------------- |
    | `tcp.connectTimeout`     | Deadline for establishing a connection to the destination. The value must be at least `100ms`. The default is `11s`. |
    | `tcp.keepalive.time`     | How long a connection stays idle before agentgateway starts to send keepalive probes. The default is `180s`.         |
    | `tcp.keepalive.interval` | Time between keepalive probes. The default is `180s`.                                                                |
    | `tcp.keepalive.retries`  | Maximum number of keepalive probes to send before agentgateway drops the connection. The default is `9`.             |
    | `http.requestTimeout`    | Deadline for receiving a response from the backend.                                                                  |

    Policy merging replaces the more general `backend.tcp` block with the more specific one. For example, an HTTPRoute policy that sets only `backend.tcp.keepalive` does not inherit `connectTimeout` from a policy that targets the Service. The connection attempt then uses the default `connectTimeout` of `11s`.
2.  Port-forward the proxy admin port and verify the settings in the proxy configuration.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000 &
    sleep 2
    curl -s http://localhost:15000/config_dump | jq '[.policies[] | select(.policy.backend != null and .policy.backend.tcp != null)] | .[0]'
    ```
3.  Optional: Clean up the AgentgatewayPolicy.

    ```sh
    kubectl delete AgentgatewayPolicy httpbin-connection -n httpbin
    ```

This example targets the httpbin HTTPRoute. To set the same deadlines on a Kubernetes Service instead, so that they apply independently of the routes that reach it, see [Backend timeouts](timeouts/backend-timeouts.md).

{% hint style="info" %}
Of the connection settings on this page, a `backend` policy sets the `tcp` and `http` fields only. The `handshakeTimeout`, `http1IdleTimeout`, `http2KeepaliveInterval`, `http2KeepaliveTimeout`, and `maxConnectionDuration` settings belong to the `frontend` section, and apply to incoming connections. A `backend` policy sets other fields as well, such as `tls` and `health`; for the full list, see [Policy sections](../about/policies/overview.md#backend-policy-fields). For more information about where each policy section attaches, see [Targeting and merging](../about/policies/targeting-and-merging.md).
{% endhint %}

## Connection limits

Cap the number of requests and connections that clients can open to the gateway proxy at the same time. Over a limit, the proxy rejects new work immediately and does not queue it. As a result, a traffic spike or a client that opens many connections cannot exhaust the proxy’s memory and file descriptors.

You set both limits in the `frontend` section of an AgentgatewayPolicy that targets a Gateway. Each limit counts separately for each port of the Gateway and for each proxy replica. By default, both limits are unset, so the number of requests and connections is not limited.

| Setting                               | What the limit counts                                                                            | What happens over the limit                                                                                                              |
| ------------------------------------- | ------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `frontend.http.maxConcurrentRequests` | In-flight HTTP requests, including HTTP/1 requests and HTTP/2 streams. The minimum value is `1`. | The proxy returns a `503` response with the body `request limit exceeded`, and increments the `agentgateway_requests_shed_total` metric. |
| `frontend.tcp.maxConnections`         | Active client connections. The minimum value is `1`.                                             | The proxy closes the new connection without a response, and increments the `agentgateway_downstream_connections_shed_total` metric.      |

1.  Create an AgentgatewayPolicy that allows 2 in-flight requests on the Gateway.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: connection-limits
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
      frontend:
        http:
          maxConcurrentRequests: 2
    EOF
    ```
2.  Send 3 requests at the same time to the httpbin `/delay/3` endpoint, which responds after 3 seconds. The first 2 requests take all the request slots, so the proxy rejects the third request immediately with a `503` response.

    Example output:

    ```console
    request 3: 503
    request 1: 200
    request 2: 200
    ```
3.  Update the AgentgatewayPolicy so that it sets a connection limit of 1 and no request limit. With 1 connection slot, you can test the connection limit with 2 requests.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: connection-limits
      namespace: agentgateway-system
    spec:
      targetRefs:
      - group: gateway.networking.k8s.io
        kind: Gateway
        name: agentgateway-proxy
      frontend:
        tcp:
          maxConnections: 1
    EOF
    ```
4.  Open a connection with a slow request, and then open a second connection. The first connection takes the only connection slot, so the proxy closes the second connection without a response. Curl reports `Connection reset by peer`, or `Empty reply from server` through a port-forward.

    Example output:

    ```console
    curl: (56) Recv failure: Connection reset by peer
    connection 2: 000
    connection 1: 200
    ```
5.  Check the metrics that count the rejected requests and connections. The `bind` label names the port and the Gateway.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15020 & PF_PID=$!
    sleep 2
    curl -s localhost:15020/metrics | grep -E '^agentgateway_(requests|downstream_connections)_shed'
    kill $PF_PID
    ```

    Example output:

    ```console
    agentgateway_downstream_connections_shed_total{bind="80/agentgateway-system/agentgateway-proxy"} 1
    agentgateway_requests_shed_total{bind="80/agentgateway-system/agentgateway-proxy"} 1
    ```
6.  Optional: Delete the AgentgatewayPolicy.

    ```sh
    kubectl delete AgentgatewayPolicy connection-limits -n agentgateway-system
    ```

[Keepalive](keepalive.md)
