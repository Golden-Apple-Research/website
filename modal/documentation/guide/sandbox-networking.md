# Sandbox Networking

Sandboxes are built to be secure-by-default, meaning that a default Sandbox has
no ability to accept incoming network connections or access your Modal resources.

By default, Sandboxes can make outbound connections to any public IP address.
Connections to private, link-local and other reserved ranges are dropped.

## Blocking all network access

Set `block_network=True` on Sandbox creation to prevent the Sandbox from making any outbound
connections. This is irrevocable during the Sandbox lifetime.

```toml
sb = modal.Sandbox.create(
    "python", "my_script.py",
    block_network=True,
    app=app,
)
```

```python
import { ModalClient } from "modal";

const modal = new ModalClient();
const app = await modal.apps.fromName("sandbox-network", {
  createIfMissing: true,
});
const image = modal.images.fromRegistry("python:3.13-slim");
const sb = await modal.sandboxes.create(app, image, {
  command: ["python", "my_script.py"],
  blockNetwork: true,
});
await sb.terminate();
```

```python
package main

import (
	"context"

	modal "github.com/modal-labs/modal-client/go"
)

func main() {
	ctx := context.Background()
	mc, _ := modal.NewClient()
	app, _ := mc.Apps.FromName(ctx, "sandbox-network", &modal.AppFromNameParams{
		CreateIfMissing: true,
	})
	image := mc.Images.FromRegistry("python:3.13-slim", nil)
	sb, _ := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
		Command:      []string{"python", "my_script.py"},
		BlockNetwork: true,
	})
	sb.Terminate(ctx, nil)
}
```



## Outbound access control

For more granular outbound networking control, Sandboxes support [Outbound Policies](outbound-policies.md).

They support blocking and allowing access per-destination based on domain names and CIDRs, as well as per-domain [Secret injection](outbound-policies.md#secret-injection) on outbound HTTPS connections. Outbound Policies can be [changed while the Sandbox is running](outbound-policies.md#changing-the-policy-of-a-running-sandbox).

For example, to allow only TLS connections to PyPI and block everything else:

```toml
policy = modal.OutboundPolicy(
    routes=[
        modal.OutboundRoute.tls(domains=["pypi.org", "files.pythonhosted.org"]),
        modal.OutboundRoute.any().block(),
    ],
)

sb = modal.Sandbox.create("sleep", "infinity", app=app, outbound_policy=policy)
```

```python
const sb = await modal.sandboxes.create(app, image, {
  command: ["sleep", "infinity"],
  outboundPolicy: new OutboundPolicy({
    routes: [
      OutboundRoute.tls({ domains: ["pypi.org", "files.pythonhosted.org"] }),
      OutboundRoute.any().block(),
    ],
  }),
});
```

```python
sb, err := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
	Command: []string{"sleep", "infinity"},
	OutboundPolicy: &modal.OutboundPolicy{
		Routes: []modal.OutboundRoute{
			modal.OutboundRouteTLS{Domains: []string{"pypi.org", "files.pythonhosted.org"}},
			modal.OutboundRouteAny{Redirect: modal.OutboundBlock{}},
		},
	},
})
```



Note

`outbound_cidr_allowlist`, `outbound_domain_allowlist` and `_experimental_outbound_policy` for Sandboxes are superseded by Outbound Policies. [See the migration guide](migrate-outbound-policy.md).

When `block_network` is enabled, Outbound Policies can not be used. If you want to block outbound
traffic at Sandbox start, but later change the policy, use an `OutboundPolicy` consisting of only `OutboundRoute.any().block()`.

Outbound Policies that default to blocking (`any().block()`) have [DNS lookups filtered to the listed domains](outbound-policies.md#dns-lookups).

For advanced HTTPS inspection, the experimental `proxy_traffic_via_sidecar` option routes outbound TCP traffic on port 443 from the main container through
a [Sidecar](sandbox-sidecars.md). The traffic is redirected
to the proxy sidecar *after* it has been allowed by the Outbound Policy. See [Routing HTTPS traffic through a
Sidecar](sandbox-sidecars.md#routing-https-traffic-through-a-sidecar) for details.

## Inbound access control

Use `inbound_cidr_allowlist` to restrict which IP addresses can connect **inbound** to the Sandbox through encrypted tunnels and Sandbox Connect Tokens:

```toml
sb = modal.Sandbox.create(
    "python", "-m", "http.server", "8080",
    encrypted_ports=[8080],
    inbound_cidr_allowlist=["203.0.113.0/24"],
    app=app,
)
```

```python
const sb = await modal.sandboxes.create(app, image, {
  command: ["python", "-m", "http.server", "8080"],
  encryptedPorts: [8080],
  inboundCidrAllowlist: ["203.0.113.0/24"],
});
```

```python
sb, err := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
	Command:              []string{"python", "-m", "http.server", "8080"},
	EncryptedPorts:       []int{8080},
	InboundCIDRAllowlist: []string{"203.0.113.0/24"},
})
```

`inbound_cidr_allowlist` is not enforced on unencrypted tunnels
(`unencrypted_ports`), which accept connections from any IP address. Use `encrypted_ports` or `h2_ports` for ports that need to be restricted.

When `block_network` is enabled, `inbound_cidr_allowlist` can not be used.

## Connecting to Sandboxes with HTTP and WebSockets

You can make authenticated HTTP and WebSocket requests to a Sandbox by generating
Sandbox Connect Tokens. They work like this:

```python
# Start a Sandbox with a server running on port 8080.
sb = modal.Sandbox.create(
    "bash", "-c", "python3 -m http.server 8080",
    app=my_app,
)

# Create a connect token, optionally including arbitrary user metadata.
# Port 8080 is the default and could be omitted here.
creds = sb.create_connect_token(user_metadata={"user_id": "foo"}, port=8080)

# Make an HTTP request, passing the token in the Authorization header.
requests.get(creds.url, headers={"Authorization": f"Bearer {creds.token}"})

# You can also put the token in a `_modal_connect_token` query param.
url = f"{creds.url}/?_modal_connect_token={creds.token}"
ws_url = url.replace("https://", "wss://")
with websockets.connect(ws_url) as socket:
    socket.send("Hello world!")
```

```python
// Start a Sandbox with a server running on port 8080.
const sb = await modal.sandboxes.create(app, image, {
  command: ["bash", "-c", "python3 -m http.server 8080"],
});

// Create a connect token, optionally including arbitrary user metadata.
// Port 8080 is the default and could be omitted here.
const creds = await sb.createConnectToken({
  userMetadata: '{"user_id": "foo"}',
  port: 8080,
});

// Make an HTTP request, passing the token in the Authorization header.
const response = await fetch(creds.url, {
  headers: { Authorization: `Bearer ${creds.token}` },
});
```

```python
// Start a Sandbox with a server running on port 8080.
sb, err := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
	Command: []string{"bash", "-c", "python3 -m http.server 8080"},
})

// Create a connect token, optionally including arbitrary user metadata.
// Port 8080 is the default and could be omitted here.
creds, err := sb.CreateConnectToken(ctx, &modal.SandboxCreateConnectTokenParams{
	UserMetadata: `{"user_id": "foo"}`,
	Port:         8080,
})

// Make an HTTP request, passing the token in the Authorization header.
req, _ := http.NewRequestWithContext(ctx, "GET", creds.URL, nil)
req.Header.Set("Authorization", fmt.Sprintf("Bearer %s", creds.Token))
resp, _ := http.DefaultClient.Do(req)
```

The server running on the specified port in the container will receive an authenticated
request with an unspoofable `X-Verified-User-Data` header whose value is the
JSON-serialized metadata that was passed as `user_metadata` to `create_connect_token()`. This can be used by the application to
determine access control, for example.

There are a few things to remember with Sandbox Connect Tokens:

1. By default, requests are routed to port 8080 in the container. Pass `port` to `create_connect_token()` to route to a different port.
2. The token may be sent in an `Authorization` header, in a `_modal_connect_token` query param, or in a `_modal_connect_token` cookie.
3. If `_modal_connect_token` is set as a query param, the resulting response will
   include a `Set-Cookie` header that sets it as a cookie.
4. The `user_metadata` must be JSON-serializable and must be less than 512
   characters after serialization.
5. The `user_metadata` is encoded into the connect token itself, so it
   should not contain secrets.

### Forwarding ports

While it is recommended to use [Sandbox Connect Tokens](#connecting-to-sandboxes-with-http-and-websockets) for HTTP requests and WebSocket connections to the container, you can also expose
raw TCP ports to the internet. This is useful if, for example, you want to run a
server inside the Sandbox that expects a raw TCP connection and handles
authentication itself.

To forward ports, list them as encrypted or unencrypted ports when you create a
Sandbox. Then look up each port’s tunnel to get its public URL:

```python
import requests

sb = modal.Sandbox.create(
    "python",
    "-m",
    "http.server",
    "12345",
    encrypted_ports=[12345],
    readiness_probe=modal.Probe.with_tcp(12345),
    app=my_app,
)

# Blocks until port 12345 is accepting connections
sb.wait_until_ready()

tunnel = sb.tunnels()[12345]

print(f"Connecting to {tunnel.url}...")
print(requests.get(tunnel.url, timeout=5).text)
```

```python
import { Probe } from "modal";

const sb = await modal.sandboxes.create(app, image, {
  command: ["python", "-m", "http.server", "12345"],
  encryptedPorts: [12345],
  readinessProbe: Probe.withTcp(12345),
});

// Blocks until port 12345 is accepting connections
await sb.waitUntilReady();

const tunnel = (await sb.tunnels())[12345];

console.log(`Connecting to ${tunnel.url}...`);
const response = await fetch(tunnel.url);
console.log(await response.text());
await sb.terminate();
```

```python
probe, _ := modal.NewTCPProbe(12345, nil)
sb, _ := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
	Command:        []string{"python", "-m", "http.server", "12345"},
	EncryptedPorts: []int{12345},
	ReadinessProbe: probe,
})

// Blocks until port 12345 is accepting connections
sb.WaitUntilReady(ctx, 5*time.Minute, nil)

tunnels, _ := sb.Tunnels(ctx, 5*time.Minute, nil)
tunnel := tunnels[12345]

fmt.Printf("Connecting to %s...\n", tunnel.URL())
client := &http.Client{Timeout: 5 * time.Second}
response, _ := client.Get(tunnel.URL())
body, _ := io.ReadAll(response.Body)
response.Body.Close()
fmt.Println(string(body))
sb.Terminate(ctx, nil)
```

To run an `HTTP/2` server inside a Sandbox, create an encrypted port that uses `HTTP/2` instead of `HTTP/1.1`. Its tunnel URL accepts H2 (HTTP/2 + TLS)
requests:

```toml
port = 4359
sb = modal.Sandbox.create(
    app=my_app,
    image=my_image,
    h2_ports=[port],
)
p = sb.exec("python", "my_http2_server.py")

tunnel = sb.tunnels()[port]
print(f"Tunnel URL: {tunnel.url}")
```

```python
const port = 4359;
const sb = await modal.sandboxes.create(app, image, {
  h2Ports: [port],
});
const p = await sb.exec(["python", "my_http2_server.py"]);
const tunnel = (await sb.tunnels())[port];
console.log(`Tunnel URL: ${tunnel.url}`);
await sb.terminate();
```

```python
port := 4359
sb, _ := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
	H2Ports: []int{port},
})
sb.Exec(ctx, []string{"python", "my_http2_server.py"}, nil)
tunnels, _ := sb.Tunnels(ctx, 5*time.Minute, nil)
tunnel := tunnels[port]
fmt.Printf("Tunnel URL: %s\n", tunnel.URL())
sb.Terminate(ctx, nil)
```

For more details on how tunnels work, see the [tunnels guide](tunnels.md).

### Custom domains



Custom domains for Sandbox tunnels are available on the [Team and Enterprise plans](https://modal.com/pricing). Visit [workspace settings](https://modal.com/settings/plans) to upgrade.



Beta

This feature is in [Beta](feature-maturity.md).

The infrastructure is production-grade, but onboarding requires a manual setup step.

 We'd love to hear your feedback — please reach out via [Slack](https://modal.com/slack) or email us at [support@modal.com](mailto:support@modal.com).

By default, Sandbox tunnels are served from subdomains of `w.modal.host`.
In some cases, it’s necessary to have a tunnel served through a custom domain
for security reasons. This is possible with manual setup.

Note that tunnel custom domains are distinct from other custom domains in Modal.
Other custom domains use `CNAME` forwarding. For tunnels, we need to use an `NS` record to delegate the domain to Modal’s nameservers.

**1. Delegate a (sub)domain to Modal’s nameservers.**

Add `NS` records to your DNS zone pointing to Modal’s nameservers. For example,
to use `sandbox.example.com`, add the following records in your DNS provider’s
control panel:

| Name | Type | Value |
| --- | --- | --- |
| `sandbox.example.com` | NS | `w-ns-a.modal.host.` |
| `sandbox.example.com` | NS | `w-ns-b.modal.host.` |
| `sandbox.example.com` | NS | `w-ns-c.modal.host.` |
| `sandbox.example.com` | NS | `w-ns-d.modal.host.` |

You can delegate any subdomain depth you like (e.g. `tunnels.a.b.c.example.com`).

**2. Ask Modal to set up the domain.**

Reach out to us on Slack and provide the domain name. We’ll enable it for your
workspace.

**3. Pass the custom domain when creating a Sandbox.**

```python
import modal

app = modal.App.lookup("my-app", create_if_missing=True)
sb = modal.Sandbox.create(
    "python", "-m", "http.server", "8080",
    encrypted_ports=[8080],
    custom_domain="sandbox.example.com",
    app=app,
)

tunnel = sb.tunnels()[8080]
print(tunnel.url)  # https://[...].sandbox.example.com
```

```python
const sb = await modal.sandboxes.create(app, image, {
  command: ["python", "-m", "http.server", "8080"],
  encryptedPorts: [8080],
  customDomain: "sandbox.example.com",
});

const tunnel = (await sb.tunnels())[8080];
console.log(tunnel.url); // https://[...].sandbox.example.com
await sb.terminate();
```

```python
sb, _ := mc.Sandboxes.Create(ctx, app, image, &modal.SandboxCreateParams{
	Command:        []string{"python", "-m", "http.server", "8080"},
	EncryptedPorts: []int{8080},
	CustomDomain:   "sandbox.example.com",
})

tunnels, _ := sb.Tunnels(ctx, 5*time.Minute, nil)
tunnel := tunnels[8080]
fmt.Println(tunnel.URL()) // https://[...].sandbox.example.com
sb.Terminate(ctx, nil)
```

Modal will provision a TLS certificate automatically. Sandbox Connect Tokens generated
for this sandbox will also use the custom domain.

---

Importiert von <https://modal.com/docs/guide/sandbox-networking> (Modal-Doku, nur Guide/Examples).
