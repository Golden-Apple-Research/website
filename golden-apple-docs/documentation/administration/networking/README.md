# Networking

<details>

<summary>On this page</summary>



</details>

Coder's network topology has three types of nodes: workspaces, the control plane, and users.

The control plane must have an inbound address reachable by users and workspaces, but otherwise, all topologies _just work_ with Coder.

When possible, we establish direct connections between users and workspaces. Direct connections are as fast as connecting to the workspace outside of Coder. When Network Address Translation (NAT) traversal fails, connections are relayed through the control plane. All user-workspace connections are end-to-end encrypted.

<a href="https://tailscale.com/" target="_blank">Tailscale's open source</a> backs our websocket/HTTPS networking logic.

## Requirements <a href="#requirements" id="requirements"></a>

In order for clients and workspaces to be able to connect:

{% hint style="info" %}
We strongly recommend that clients connect to Coder and their workspaces over a good quality, broadband network connection. The following are minimum requirements:

* better than 400 ms round-trip latency to the control plane and to their workspace
* better than 0.5% random packet loss
{% endhint %}

* All clients and agents must be able to establish a connection to the control plane (`CODER_ACCESS_URL`) over HTTP/HTTPS.
* Any reverse proxy or ingress between the Coder control plane and clients/agents must support WebSockets.

In order for clients to be able to establish direct connections:

{% hint style="info" %}
Direct connections via the web browser are not supported. To improve latency for browser-based applications running inside Coder workspaces in regions far from the Coder control plane, consider deploying one or more [workspace proxies](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7).
{% endhint %}

* The client is connecting using the CLI (for example, `coder ssh` or `coder port-forward`). Note that the <a href="https://marketplace.visualstudio.com/items?itemName=coder.coder-remote" target="_blank">VSCode extension</a> and <a href="https://plugins.jetbrains.com/plugin/19620-coder/" target="_blank">JetBrains Plugin</a>, and [`ssh <workspace>.coder`](/broken/pages/7ece6d64b9055f26e0842c73ece1f6c27d736778) all utilize the CLI to establish a workspace connection.
* Either the client or workspace agent are able to discover a reachable `ip:port` of their counterpart. If the agent and client are able to communicate with each other using their locally assigned IP addresses, then a direct connection can be established immediately. Otherwise, the client and agent will contact [the configured STUN servers](../../reference/command-line/coder-server.md#--derp-server-stun-addresses) to try and determine which `ip:port` can be used to communicate with their counterpart. See [Session Traversal Utilities for Network Address Translation (STUN) and NAT](/broken/pages/ffacfb48336bb09424bc1ad9110c24689e7a1c61) for more details on how this process works.
* All outbound UDP traffic must be allowed for both the client and the agent on **all ports** to each others' respective networks.
  * To establish a direct connection, both agent and client use STUN. This involves sending UDP packets outbound to the port of each configured [STUN server](../../reference/command-line/coder-server.md#--derp-server-stun-addresses). The default servers are Google's, which listen on `udp/19302`. If either the agent or the client are unable to send and receive User Datagram Protocol (UDP) packets to a STUN server, then direct connections will not be possible.
  * Both agents and clients will then establish a <a href="https://www.wireguard.com/" target="_blank">WireGuard</a>️ tunnel and send UDP traffic on ephemeral (high) ports. If a firewall between the client and the agent blocks this UDP traffic, direct connections will not be possible.

## Control plane <a href="#control-plane" id="control-plane"></a>

Workspaces connect to the control plane via its external address, set by [`ACCESS_URL`](../configure-control-plane-access/#access-url). There must not be a NAT between workspaces and the control plane.

Users connect to the control plane's dashboard and API through its `ACCESS_URL` as well. There must not be a NAT between users and the control plane.

Template admins can overwrite the site-wide access URL at the template level by leveraging the `url` argument when <a href="https://registry.terraform.io/providers/coder/coder/latest/docs#url-1" target="_blank">defining the Coder provider</a>:

```
provider "coder" {
  url = "https://coder.namespace.svc.cluster.local"
}
```

This is useful when debugging connectivity issues between the workspace agent and the control plane.

## Web Apps <a href="#web-apps" id="web-apps"></a>

The control plane relays dashboard-initiated connections between the user and the workspace.

In general, [port forwarded](/broken/pages/26ea2ca3e8ba850660bf221922657a340f1cd386) web apps are faster than dashboard-accessed web apps.

## 🌎 Geo-distribution <a href="#geo-distribution" id="geo-distribution"></a>

### Direct connections <a href="#direct-connections" id="direct-connections"></a>

Direct connections are a straight line between the user and workspace, so there is no special geo-distribution configuration. To speed up direct connections, move the user and workspace closer together.

Establishing a direct connection can be an involved process because both the client and workspace agent will likely be behind at least one level of NAT, meaning that we need to use STUN to learn the IP address and port under which the client and agent can both contact each other. See [STUN and NAT](/broken/pages/ffacfb48336bb09424bc1ad9110c24689e7a1c61) for more information on how this process works.

If a direct connection is not available (for example, client or server is behind NAT), Coder will use a relayed connection. By default, [Coder uses Google's public STUN server](../../reference/command-line/coder-server.md#--derp-server-stun-addresses), but this can be disabled or changed for [Air-gapped deployments](../../install-coder-in-your-infrastructure/prepare-prerequisites/air-gapped-deployments.md). To run your own STUN server, refer to [Self-host a STUN server](/broken/pages/43797e53219f05fb6f72a03f4bf46872522bc55b).

### Relayed connections <a href="#relayed-connections" id="relayed-connections"></a>

By default, your control plane also runs a built-in Designated Encrypted Relay for Packets (DERP) relay which can be used for both public and [Air-gapped deployments](../../install-coder-in-your-infrastructure/prepare-prerequisites/air-gapped-deployments.md).

However, Tailscale maintains a global fleet of <a href="https://tailscale.com/kb/1118/custom-derp-servers/#what-are-derp-servers" target="_blank">DERP relays</a> intended for their product, and has allowed Coder to access and use them. You can launch `coder server` with Tailscale's DERPs like so:

```
coder server --derp-config-url https://controlplane.tailscale.com/derpmap/default
```

#### Custom Relays <a href="#custom-relays" id="custom-relays"></a>

If you want lower latency than what Tailscale offers or want additional DERP relays for air-gapped deployments, you can run custom DERP servers. Refer to <a href="https://tailscale.com/kb/1118/custom-derp-servers/#why-run-your-own-derp-server" target="_blank">Tailscale's documentation</a> to learn how to set them up.

After you have custom DERP servers, you can launch Coder with them like so:

```
# derpmap.json
{
  "Regions": {
    "1": {
      "RegionID": 1,
      "RegionCode": "myderp",
      "RegionName": "My DERP",
      "Nodes": [
        {
          "Name": "1",
          "RegionID": 1,
          "HostName": "your-hostname.com"
        }
      ]
    },
    "2": {
      "RegionID": 2,
      "RegionCode": "mystun",
      "RegionName": "My STUN",
      "Nodes": [
        {
          "Name": "2",
          "RegionID": 2,
          "HostName": "stun.example.com",
          "STUNOnly": true,
          "STUNPort": 3478
        }
      ]
    }
  }
}
```

```
coder server --derp-config-path derpmap.json
```

A node with `"STUNOnly": true` serves STUN requests only and doesn't relay traffic.

### Dashboard connections <a href="#dashboard-connections" id="dashboard-connections"></a>

The dashboard (and web apps opened through the dashboard) are served from the control plane, so they can only be geo-distributed with High Availability mode in our Premium Edition. <a href="https://coder.com/contact" target="_blank">Reach out to Sales</a> to learn more.

## Browser-only connections <a href="#browser-only-connections" id="browser-only-connections"></a>

{% hint style="info" %}
Browser-only connections is a Premium feature. <a href="https://coder.com/pricing#compare-plans" target="_blank">Learn more</a>.
{% endhint %}

Some Coder deployments require that all access is through the browser to comply with security policies. In these cases, pass the `--browser-only` flag to `coder server` or set `CODER_BROWSER_ONLY=true`.

With browser-only connections, developers can only connect to their workspaces via the web terminal and [web IDEs](../../user-guides/access-your-workspace/web-ides.md).

### Scope browser-only connections to a template <a href="#scope-browser-only-connections-to-a-template" id="scope-browser-only-connections-to-a-template"></a>

When only some workspaces handle data that requires it, enable browser-only on those templates instead of the whole deployment. Set `browser_only` on the template with [`PATCH /api/v2/templates/{template}`](/broken/pages/248d46495df2a1cc2a9cdea942d9f0f03ac96d91#update-template-settings-by-id). Coder then refuses SSH, port forwarding and desktop IDE connections to workspaces built from that template, and leaves the other templates in the deployment alone. Coder Desktop does not list workspaces built from a browser-only template.

Coder checks the setting when a connection starts. Connections that were open before you turned it on stay open until they close.

Coder Desktop users keep access for longer. Coder Desktop keeps its tunnel to every workspace it already lists, and SSH and desktop IDE sessions on that machine use the tunnel. New sessions through Coder Desktop still reach the workspace until the workspace is stopped or restarted, or until Coder Desktop reconnects.

To end open connections and Coder Desktop access right away, stop or restart the workspaces built from the template.

After you turn it off, Coder Desktop lists the workspace again on the next update to that user's workspaces, such as a workspace start or stop.

The deployment-wide setting still applies on top. While `CODER_BROWSER_ONLY` is set, every template refuses those connections regardless of its own setting.

### Workspace Proxies <a href="#workspace-proxies" id="workspace-proxies"></a>

{% hint style="info" %}
Workspace proxies are a Premium feature. <a href="https://coder.com/pricing#compare-plans" target="_blank">Learn more</a>.
{% endhint %}

Workspace proxies are a Coder Premium feature that allows you to provide low-latency browser experiences for geo-distributed teams.

To learn more, see [Workspace Proxies](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7).

## Latency <a href="#latency" id="latency"></a>

Coder measures and reports several types of latency, providing insights into the performance of your deployment. Understanding these metrics can help you diagnose issues and optimize the user experience.

There are three main types of latency metrics for your Coder deployment:

*   Dashboard-to-server latency:

    The Coder UI measures round-trip time to the control plane or workspace proxy using built-in browser timing capabilities.

    This appears in the user interface next to your username, showing how responsive the dashboard is.
*   Workspace connection latency:

    The latency shown on the workspace dashboard measures the round-trip time between the workspace agent and its DERP relay server.

    This metric is displayed in milliseconds on the workspace dashboard and specifically shows the agent-to-relay latency, not direct peer-to-peer (P2P) connections.

    To estimate the total end-to-end latency experienced by a user, add the dashboard-to-server latency to this agent-to-relay latency.
*   Database latency:

    For administrators, Coder monitors and reports database query performance in the health dashboard.

### How latency is classified <a href="#how-latency-is-classified" id="how-latency-is-classified"></a>

Latency measurements are color-coded in the dashboard:

* **Green** (<150 ms): Good performance.
* **Yellow** (150-300 ms): Moderate latency that might affect user experience.
* **Red** (>300 ms): High latency that will noticeably affect user experience.

### View latency information <a href="#view-latency-information" id="view-latency-information"></a>

* **Dashboard**: The global latency indicator appears in the top navigation bar.
* **Workspace list**: Each workspace shows its connection latency.
* **Health dashboard**: Administrators can view advanced metrics including database latency.
* **CLI**: Use `coder ping <workspace>` to measure and analyze latency from the command line.

### Factors that affect latency <a href="#factors-that-affect-latency" id="factors-that-affect-latency"></a>

* **Geographic distance**: Physical distance between users, the control plane, and workspaces.
* **Network connectivity**: Quality of internet connections and routing.
* **Infrastructure**: Cloud provider regions and network optimization.
* **P2P connectivity**: Whether direct connections can be established or relays are needed.

### How to optimize latency <a href="#how-to-optimize-latency" id="how-to-optimize-latency"></a>

To improve latency and user experience:

* **Deploy workspace proxies**: Place [proxies](/broken/pages/cc89004ce8381422213feb6358d82bba95e52bd7) in regions closer to users, connecting back to your single control plane deployment.
* **Use P2P connections**: Make sure network configurations permit direct connections.
* **Strategic placement**: Deploy your control plane in a region where most users work.
* **Network configuration**: Optimize routing between users and workspaces.
* **Check firewall rules**: Make sure they don't block necessary Coder connections.

For help troubleshooting connection issues, including latency problems, refer to the [networking troubleshooting guide](troubleshooting.md).

## External Network Access <a href="#external-network-access" id="external-network-access"></a>

By default, Coder will access some external network endpoints in order to download dependencies and send usage data. However, all of these features can be disabled. Learn how to configure Coder for [air-gapped environments](../../install-coder-in-your-infrastructure/prepare-prerequisites/air-gapped-deployments.md).

## Up next <a href="#up-next" id="up-next"></a>

* Learn about [Port Forwarding](/broken/pages/26ea2ca3e8ba850660bf221922657a340f1cd386)
* Troubleshoot [Networking Issues](troubleshooting.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/networking/index.md" target="_blank">Edit on GitHub</a>
