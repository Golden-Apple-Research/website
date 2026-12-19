# Deployment health

<details>

<summary>On this page</summary>



</details>

Coder includes an operator-friendly deployment health page that provides a number of details about the health of your Coder deployment.

<img src="https://coder.com/docs/images/admin/monitoring/health-check.png" alt="Health check in Coder Dashboard" height="1682" width="3328">

You can view it at `https://${CODER_URL}/health`, or you can alternatively view the [JSON response directly](/broken/pages/f2ca7c3e541d5d8e208da499b0819333d5a33d55#debug-info-deployment-health).

The deployment health page is broken up into the following sections:

## Access URL <a href="#access-url" id="access-url"></a>

The Access URL section shows checks related to Coder's [access URL](../configure-control-plane-access/#access-url).

Coder will periodically send a GET request to `${CODER_ACCESS_URL}/healthz` and validate that the response is `200 OK`. The expected response body is also the string `OK`.

If there is an issue, you might see one of the following errors reported:

### EACS01 <a href="#eacs01" id="eacs01"></a>

### Access URL not set <a href="#access-url-not-set" id="access-url-not-set"></a>

**Problem:** no access URL has been configured.

**Solution:** configure an [access URL](../configure-control-plane-access/#access-url) for Coder.

### EACS02 <a href="#eacs02" id="eacs02"></a>

#### Access URL invalid <a href="#access-url-invalid" id="access-url-invalid"></a>

**Problem:** `${CODER_ACCESS_URL}/healthz` is not a valid URL.

**Solution:** Ensure that the access URL is a valid URL accepted by <a href="https://pkg.go.dev/net/url#Parse" target="_blank">`url.Parse`</a>. Example: `https://coder.example.com/`.

You can use <a href="https://go.dev/play/p/CabcJZyTwt9" target="_blank">the Go playground</a> for additional testing.

### EACS03 <a href="#eacs03" id="eacs03"></a>

#### Failed to fetch `/healthz` <a href="#failed-to-fetch-healthz" id="failed-to-fetch-healthz"></a>

**Problem:** Coder was unable to execute a GET request to `${CODER_ACCESS_URL}/healthz`.

This could be due to a number of reasons, including but not limited to:

* DNS lookup failure
* A misconfigured firewall
* A misconfigured reverse proxy
* Invalid or expired Secure Sockets Layer (SSL) certificates

**Solution:** Investigate and resolve the root cause of the connection issue.

To troubleshoot further, you can log into the machine running Coder and attempt to run the following command:

```
curl -v ${CODER_ACCESS_URL}/healthz
# Expected output:
# *   Trying XXX.XXX.XXX.XXX:443
# * Connected to https://coder.company.com (XXX.XXX.XXX.XXX) port 443 (#0)
# [...]
# OK
```

The output of this command should aid further diagnosis.

### EACS04 <a href="#eacs04" id="eacs04"></a>

#### /healthz did not return 200 OK <a href="#healthz-did-not-return-200-ok" id="healthz-did-not-return-200-ok"></a>

**Problem:** Coder was able to execute a GET request to `${CODER_ACCESS_URL}/healthz`, but the response code was not `200 OK` as expected.

This could mean, for instance, that:

* The request did not actually hit your Coder instance (potentially an incorrect DNS entry)
* The request hit your Coder instance, but on an unexpected path (potentially a misconfigured reverse proxy)

**Solution:** Inspect the `HealthzResponse` in the health check output. This should give you a good indication of the root cause.

## Database <a href="#database" id="database"></a>

Coder continuously executes a short database query to validate that it can reach its configured database, and also measures the median latency over 5 attempts.

### EDB01 <a href="#edb01" id="edb01"></a>

#### Database Ping Failed <a href="#database-ping-failed" id="database-ping-failed"></a>

**Problem:** This error code is returned if any attempt to execute this database query fails.

**Solution:** Investigate the health of the database.

### EDB02 <a href="#edb02" id="edb02"></a>

#### Database Latency High <a href="#database-latency-high" id="database-latency-high"></a>

**Problem:** This code is returned if the median latency is higher than the [configured threshold](../../reference/command-line/coder-server.md#--health-check-threshold-database). This might not be an error as such, but is an indication of a potential issue.

**Solution:** Investigate the sizing of the configured database with regard to Coder's current activity and usage. It might be necessary to increase the resources allocated to Coder's database. Alternatively, you can raise the configured threshold to a higher value (this will not address the root cause).

{% hint style="success" %}
You can enable [detailed database metrics](../../reference/command-line/coder-server.md#--prometheus-collect-db-metrics) in Coder's Prometheus endpoint. If you have [tracing enabled](../../reference/command-line/coder-server.md#--trace), these traces might also contain useful information regarding Coder's database activity.
{% endhint %}

## DERP <a href="#derp" id="derp"></a>

Coder workspace agents can use <a href="https://tailscale.com/blog/how-tailscale-works/#encrypted-tcp-relays-derp" target="_blank">Designated Encrypted Relay for Packets (DERP)</a> to communicate with Coder. This requires connectivity to a number of configured [DERP servers](../../reference/command-line/coder-server.md#--derp-config-path) which are used to relay traffic between Coder and workspace agents. Coder periodically queries the health of its configured DERP servers and can return one or more of the following:

### EDERP01 <a href="#ederp01" id="ederp01"></a>

#### DERP Node Uses Websocket <a href="#derp-node-uses-websocket" id="derp-node-uses-websocket"></a>

**Problem:** When Coder attempts to establish a connection to one or more DERP servers, it sends a specific `Upgrade: derp` HTTP header. Some load balancers might block this header, in which case Coder will fall back to `Upgrade: websocket`.

This is not necessarily a fatal error, but a possible indication of a misconfigured reverse HTTP proxy. Additionally, while workspace users should still be able to reach their workspaces, connection performance might be degraded.

{% hint style="info" %}
This might also be shown if you have [forced websocket connections for DERP](../../reference/command-line/coder-server.md#--derp-force-websockets).
{% endhint %}

**Solution:** make sure that any proxies you use allow connection upgrade with the `Upgrade: derp` header.

### EDERP02 <a href="#ederp02" id="ederp02"></a>

#### One or more DERP nodes are unhealthy <a href="#one-or-more-derp-nodes-are-unhealthy" id="one-or-more-derp-nodes-are-unhealthy"></a>

**Problem:** This is shown if Coder is unable to reach one or more configured DERP servers. Clients will fall back to use the remaining DERP servers, but performance might be impacted for clients closest to the unhealthy DERP server.

**Solution:** Make sure that the DERP server is available and reachable over the network, for example:

```
curl -v "https://coder.company.com/derp"
# Expected output:
# *   Trying XXX.XXX.XXX.XXX
# * Connected to https://coder.company.com (XXX.XXX.XXX.XXX) port 443 (#0)
# DERP requires connection upgrade
```

### EDERP03 <a href="#ederp03" id="ederp03"></a>

#### No DERP servers available <a href="#no-derp-servers-available" id="no-derp-servers-available"></a>

**Problem:** This is shown when Coder's effective DERP map does not contain any DERP servers. Without at least one working DERP server, workspace networking might not work.

This can happen if the built-in DERP server is disabled and no external DERP map is configured, or if workspace proxies are expected to provide DERP but no healthy DERP-enabled proxy is currently available.

**Solution:** Make sure that at least one DERP server is available to the deployment. For example:

* Restart `coderd` with the built-in DERP server enabled
* Restart `coderd` with an external DERP map configured
* Make sure a workspace proxy with DERP server enabled is running and healthy

### ESTUN01 <a href="#estun01" id="estun01"></a>

#### No STUN servers available <a href="#no-stun-servers-available" id="no-stun-servers-available"></a>

**Problem:** This is shown if no Session Traversal Utilities for Network Address Translation (STUN) servers are available. Coder will use STUN to establish [direct connections](/broken/pages/ffacfb48336bb09424bc1ad9110c24689e7a1c61). Without at least one working STUN server, direct connections might not be possible.

**Solution:** Make sure that the [configured STUN severs](../../reference/command-line/coder-server.md#--derp-server-stun-addresses) are reachable from Coder and that User Datagram Protocol (UDP) traffic can be sent/received on the configured port.

### ESTUN02 <a href="#estun02" id="estun02"></a>

#### STUN returned different addresses and you may be behind a hard NAT <a href="#stun-returned-different-addresses-and-you-may-be-behind-a-hard-nat" id="stun-returned-different-addresses-and-you-may-be-behind-a-hard-nat"></a>

**Problem:** This is a warning shown when multiple attempts to determine our public IP address/port via STUN resulted in different `ip:port` combinations. This is a sign that you are behind a "hard Network Address Translation (NAT)", and might result in difficulty establishing direct connections. However, it does not mean that direct connections are impossible.

**Solution:** Engage with your network administrator.

## Websocket <a href="#websocket" id="websocket"></a>

Coder makes heavy use of <a href="https://datatracker.ietf.org/doc/rfc6455/" target="_blank">WebSockets</a> for long-lived connections:

* Between users interacting with Coder's Web UI (for example, the built-in terminal, or VSCode Web),
* Between workspace agents and `coderd`,
* Between Coder [workspace proxies](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7) and `coderd`.

Any issues causing failures to establish WebSocket connections will result in **severe** impairment of functionality for users. To validate this functionality, Coder will periodically attempt to establish a WebSocket connection with itself using the configured [Access URL](deployment-health.md#access-url), send a message over the connection, and attempt to read back that same message.

### EWS01 <a href="#ews01" id="ews01"></a>

#### Failed to establish a WebSocket connection <a href="#failed-to-establish-a-websocket-connection" id="failed-to-establish-a-websocket-connection"></a>

**Problem:** Coder was unable to establish a WebSocket connection over its own Access URL.

**Solution:** There are multiple possible causes of this problem:

1.  Make sure Coder's configured Access URL can be reached from the server running Coder, using standard troubleshooting tools like `curl`:

    ```
    curl -v "https://coder.company.com"
    ```
2. Make sure that any reverse proxy that is serving Coder's configured access URL allows connection upgrade with the header `Upgrade: websocket`.

### EWS02 <a href="#ews02" id="ews02"></a>

#### Failed to echo a WebSocket message <a href="#failed-to-echo-a-websocket-message" id="failed-to-echo-a-websocket-message"></a>

**Problem:** Coder was able to establish a WebSocket connection, but was unable to write a message.

**Solution:** There are multiple possible causes of this problem:

1. Validate that any reverse proxy servers in front of Coder's configured access URL are not prematurely closing the connection.
2. Validate that the network link between Coder and the workspace proxy is stable, for example, by using `ping`.
3. Validate that any internal network infrastructure (for example, firewalls, proxies, virtual private networks (VPNs)) do not interfere with WebSocket connections.

## Workspace Proxy <a href="#workspace-proxy" id="workspace-proxy"></a>

If you have configured [Workspace Proxies](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7), Coder will periodically query their availability and show their status here.

### EWP01 <a href="#ewp01" id="ewp01"></a>

#### Error Updating Workspace Proxy Health <a href="#error-updating-workspace-proxy-health" id="error-updating-workspace-proxy-health"></a>

**Problem:** Coder was unable to query the connected workspace proxies for their health status.

**Solution:** This might be a transient issue. If it persists, it could signify a connectivity issue.

### EWP02 <a href="#ewp02" id="ewp02"></a>

#### Error Fetching Workspace Proxies <a href="#error-fetching-workspace-proxies" id="error-fetching-workspace-proxies"></a>

**Problem:** Coder was unable to fetch the stored workspace proxy health data from the database.

**Solution:** This might be a transient issue. If it persists, it could signify an issue with Coder's configured database.

### EWP04 <a href="#ewp04" id="ewp04"></a>

#### One or more Workspace Proxies Unhealthy <a href="#one-or-more-workspace-proxies-unhealthy" id="one-or-more-workspace-proxies-unhealthy"></a>

**Problem:** One or more workspace proxies are not reachable.

**Solution:** Make sure that Coder can establish a connection to the configured workspace proxies.

### EPD01 <a href="#epd01" id="epd01"></a>

#### No Provisioner Daemons Available <a href="#no-provisioner-daemons-available" id="no-provisioner-daemons-available"></a>

**Problem:** No provisioner daemons are registered with Coder. No workspaces can be built until there is at least one provisioner daemon running.

**Solution:**

If you are using [External Provisioner Daemons](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md), make sure that they are able to successfully connect to Coder. Otherwise, make sure [`--provisioner-daemons`](../../reference/command-line/coder-server.md#--provisioner-daemons) is set to a value greater than 0.

{% hint style="info" %}
This might be a transient issue if you are currently in the process of updating your deployment.
{% endhint %}

### EPD02 <a href="#epd02" id="epd02"></a>

#### Provisioner Daemon Version Mismatch <a href="#provisioner-daemon-version-mismatch" id="provisioner-daemon-version-mismatch"></a>

**Problem:** One or more provisioner daemons report a different major or minor version than the main deployment. It is important that provisioner daemons are updated at the same time as the main deployment to minimize the risk of API incompatibility.

**Solution:** Update the provisioner daemon to match the currently running version of Coder.

{% hint style="info" %}
This might be a transient issue if you are currently in the process of updating your deployment.
{% endhint %}

### EPD03 <a href="#epd03" id="epd03"></a>

#### Provisioner Daemon API Version Mismatch <a href="#provisioner-daemon-api-version-mismatch" id="provisioner-daemon-api-version-mismatch"></a>

**Problem:** One or more provisioner daemons are using APIs that are marked as deprecated. These deprecated APIs might be removed in a future release of Coder, at which point the affected provisioner daemons will no longer be able to connect to Coder.

**Solution:** Update the provisioner daemon to match the currently running version of Coder.

{% hint style="info" %}
This might be a transient issue if you are currently in the process of updating your deployment.
{% endhint %}

## Pubsub <a href="#pubsub" id="pubsub"></a>

Coder uses a publish-subscribe (pubsub) system to send events between its components and replicas. The health check reports which pubsub backend the Coder replica uses, either `nats` for the embedded NATS server or `postgres` for PostgreSQL, and whether that backend is connected. This section appears in the [JSON response](/broken/pages/f2ca7c3e541d5d8e208da499b0819333d5a33d55#debug-info-deployment-health).

### EPS01 <a href="#eps01" id="eps01"></a>

#### Pubsub not connected <a href="#pubsub-not-connected" id="pubsub-not-connected"></a>

**Problem:** The Coder replica isn't connected to its pubsub backend. With the `postgres` backend, the replica's PostgreSQL listener connection is down. With the `nats` backend, one or more of the replica's connections to its embedded NATS server aren't in the connected state. While the replica is disconnected, it misses events, so features that depend on them, such as workspace build updates, can be delayed.

**Solution:** Coder tries to reconnect automatically, so this might be a transient issue. If it persists with the `postgres` backend, investigate the health of the database and the network path between Coder and the database. If it persists with the `nats` backend, inspect the Coder server logs for NATS errors and restart the affected replica.

### EPS02 <a href="#eps02" id="eps02"></a>

#### Embedded NATS server not running <a href="#embedded-nats-server-not-running" id="embedded-nats-server-not-running"></a>

**Problem:** The embedded NATS server in the Coder replica isn't running. The replica can't send or receive pubsub events until the server runs again.

**Solution:** Inspect the Coder server logs for NATS errors, then restart the affected replica.

### EUNKNOWN <a href="#eunknown" id="eunknown"></a>

#### Unknown Error <a href="#unknown-error" id="unknown-error"></a>

**Problem:** This error is shown when an unexpected error occurred evaluating deployment health. It might resolve on its own.

**Solution:** This might be a bug. <a href="https://github.com/coder/coder/issues/new" target="_blank">File a GitHub issue</a>!

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/monitoring/health-check.md" target="_blank">Edit on GitHub</a>
