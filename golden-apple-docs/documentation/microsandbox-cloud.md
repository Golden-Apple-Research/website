---
description: Run your first cloud sandbox and save a connection for later
---

# Microsandbox Cloud

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.microsandbox.dev/llms.txt Use this file to discover all available pages before exploring further.

## Microsandbox Cloud

> Run your first cloud sandbox and save a connection for later

Microsandbox Cloud runs your sandboxes on infrastructure we manage. You choose the image, resources, and lifetime of each sandbox. When you’re ready to move a workload from your machine to the cloud, you can keep the same CLI commands and SDK code.

To try it, [sign up](https://microsandbox.dev/signup) and [create an API key](https://dashboard.microsandbox.dev/api-keys). Replace `msb_...` below with your key.

```bash
export MSB_API_KEY="msb_..."
export MSB_BACKEND=remote
msb run python -- python -V
```

This works on the Free plan. The sandbox is removed when it stops.

Before moving a workload, check [pricing](https://docs.microsandbox.dev/cloud/pricing) and [cloud limitations](https://docs.microsandbox.dev/cloud/limitations).

### Create a named sandbox

Use a plan that supports persistent sandboxes to keep a named sandbox after it stops. For ephemeral SDK examples, see the [quickstart](quickstart-1.md).

```typescript
import { Sandbox } from "microsandbox";

const sb = await Sandbox.builder("task")
  .image("python")
  .create();
```

```rust
use microsandbox::Sandbox;

let sb = Sandbox::builder("task")
    .image("python")
    .create()
    .await?;
```

```python
from microsandbox import Sandbox

sb = await Sandbox.create("task", image="python")
```

```go
sb, err := microsandbox.CreateSandbox(ctx, "task", microsandbox.WithImage("python"))
if err != nil {
    return err
}
```

```ruby
require "microsandbox"

sb = Microsandbox::Sandbox.create("task", image: "python")
```

```bash
msb create python --name task
```

New builders and lookups use the configured destination. Use an explicit [resource selector](microsandbox-cloud.md#resource-selectors) to override it for one workflow. Existing builders and resources keep their original connection.

### Switch back

Select local execution again, then rerun the command:

```bash
export MSB_BACKEND=local
msb run python -- python -V
```

Local execution works without an API key, a cloud account, or a daemon.

> \[accordion] Connection settings
>
> `MSB_BACKEND=remote` switches unqualified SDK calls and CLI commands to remote. `MSB_API_KEY` supplies credentials; setting it alone does not switch where commands run. `cloud` remains an alias for `remote`. Set `MSB_API_URL` to use another API, or save a [profile](microsandbox-cloud.md#profiles) for later commands.

### Save a connection

Save a connection as a profile to use it again. Profiles live in `~/.microsandbox/config.json`.

> \[accordion] Add profiles to config.json
>
> ```json
> {
>   "profiles": {
>     "work": {
>       "kind": "remote",
>       "api_key_ref": "env:MSB_API_KEY"
>     },
>     "local": {
>       "kind": "local"
>     }
>   }
> }
> ```
>
> Set `url` on a remote profile for a self-hosted API. See the [profiles schema](https://docs.microsandbox.dev/configuration#profiles) for all fields and credential sources. Readers accept the previous `backend` and `cloud` spellings; older SDKs may reject profiles rewritten with `kind` and `remote`.

#### View and switch

```bash
msb context list       # List saved profiles
msb context use work   # Use a profile for subsequent CLI commands
msb context           # Show the current connection, without the key
msb context reset     # Clear the saved preference
```

For one command, use `MSB_PROFILE`:

```bash
MSB_PROFILE=work msb ls
```

#### Load a profile in code

New SDK calls honor the active profile. To use a different named profile explicitly:

```typescript
const remote = RemoteContext.fromProfile("work");
```

```rust
let remote = RemoteContext::from_profile("work")?;
```

```python
remote = RemoteContext.from_profile("work")
```

```go
remote, err := m.RemoteContextFromProfile("work")
if err != nil {
    return err
}
```

```ruby
remote = Microsandbox::RemoteContext.from_profile("work")
```

### More options

#### Another endpoint

The default endpoint is `https://api.microsandbox.dev`. Set an explicit URL to use another compatible API; an empty URL is an error.

Explicit `http://` endpoints are supported for deployments that manage transport protection separately, such as local development or an encrypted tunnel. HTTP itself does not encrypt the API key, request body or response. Use HTTPS when you need the SDK connection to provide transport encryption and server-certificate verification.

> \[accordion] Set another endpoint
>
> ```typescript
> const remote = RemoteContext.withUrl("https://sandbox.example.com", apiKey);
> ```
>
> ```rust
> let remote = RemoteContext::with_url("https://sandbox.example.com", api_key)?;
> ```
>
> ```python
> remote = RemoteContext.with_url("https://sandbox.example.com", api_key)
> ```
>
> ```go
> remote, err := m.NewRemoteContextWithURL("https://sandbox.example.com", apiKey)
> if err != nil {
>     return err
> }
> ```
>
> ```ruby
> remote = Microsandbox::RemoteContext.with_url("https://sandbox.example.com", api_key)
> ```

Explicit remote context options take precedence over `MSB_API_KEY` and `MSB_API_URL` independently. A key is required. The URL defaults to `https://api.microsandbox.dev`.

For Shared and Performance options, see [compute types](https://docs.microsandbox.dev/cloud/pricing#choose-a-compute-type).

> \[accordion] Change a remote context
>
> Create a copy of a context to change its endpoint, credentials, or options. Settings you leave out stay the same. Existing resources keep their original connection. Copying a context does not reload profiles or configuration.
>
> ```typescript
> import { RemoteContext } from "microsandbox";
>
> const remote = RemoteContext.fromEnv();
> const other = remote.toBuilder()
>   .url("https://other-provider.example")
>   .apiKey(process.env.OTHER_API_KEY!)
>   .build();
> ```
>
> ```rust
> use microsandbox::RemoteContext;
>
> let remote = RemoteContext::from_env()?;
> let other = remote.to_builder()
>     .url("https://other-provider.example")
>     .api_key(std::env::var("OTHER_API_KEY")?)
>     .build()?;
> ```
>
> ```python
> import os
> from microsandbox import RemoteContext
>
> remote = RemoteContext.from_env()
> other = remote.replace(
>     url="https://other-provider.example",
>     api_key=os.environ["OTHER_API_KEY"],
> )
> ```
>
> ```go
> import (
>     "os"
>     m "github.com/superradcompany/microsandbox/sdk/go"
> )
>
> remote, err := m.RemoteContextFromEnv()
> if err != nil {
>     return err
> }
> other, err := remote.WithOptions(
>     m.WithRemoteURL("https://other-provider.example"),
>     m.WithRemoteAPIKey(os.Getenv("OTHER_API_KEY")),
> )
> if err != nil {
>     return err
> }
> ```
>
> ```ruby
> require "microsandbox"
>
> remote = Microsandbox::RemoteContext.from_env
> other = remote.with(
>   url: "https://other-provider.example",
>   api_key: ENV.fetch("OTHER_API_KEY")
> )
> ```
>
> Empty URLs and keys are errors. Changing a connection does not contact the server.

> \[accordion] HTTP settings
>
> Request timeouts and user agents can be set when constructing or deriving a context. See the SDK references for options and validation. Custom HTTP client behavior is documented in the [Rust configuration reference](https://docs.microsandbox.dev/sdk/rust/configuration#to_builder).

> \[accordion] Which CLI setting wins?
>
> CLI selection uses this order:
>
> 1. Explicit `--local` or `--remote` on a supported resource command
> 2. Managed `active_profile`
> 3. `MSB_BACKEND=local|remote`
> 4. `MSB_PROFILE`
> 5. Saved `active_profile`
> 6. Local runtime
>
> Explicit flags override a managed active profile but still enforce `allowed_backends`.
>
> `--remote` uses `MSB_API_KEY` and optional `MSB_API_URL` (otherwise the hosted default), not the credentials or URL of the saved profile. Missing environment credentials are an error. `--local` selects the local context. These flags apply to the current command and do not save a new profile preference.
>
> Environment and managed settings can override `msb context use`; the command warns when they do. `reset` clears only the saved preference. Missing credentials or a blocked connection cause an error. The command will not run locally instead.
>
> A managed `active_profile` of `null` or `""` clears saved and environment-selected profiles, while preserving `MSB_BACKEND`. To enforce local execution, choose a named managed local profile. Managed profile entries replace same-named user entries.

> \[accordion] Allow only local or remote execution
>
> Set `allowed_backends` to `["local"]`, `["remote"]`, or `["local", "remote"]` in user configuration or managed overrides. `cloud` remains an input alias for `remote`. Both are allowed by default; an empty list is invalid. `null` removes the restriction, and managed values replace user values.
>
> This controls where execution is allowed. It does not switch the current connection. Changes apply to newly created contexts. See [managed configuration](https://docs.microsandbox.dev/enterprise/managed-configuration).

See [context commands](https://docs.microsandbox.dev/cli/management#msb-context) for JSON output and troubleshooting.

### Check your connection

`msb context` shows where CLI commands run. To check an object’s connection in code, see your [SDK reference](https://docs.microsandbox.dev/sdk/overview#reference).

See [configuration](https://docs.microsandbox.dev/operations/configuration) for defaults.

Once connected, you can [publish a Service](https://docs.microsandbox.dev/cloud/services), [manage team access](https://docs.microsandbox.dev/cloud/team-access), or [call the REST API](https://docs.microsandbox.dev/api-reference/overview).

### Resource selectors

For explicit selection before creation, lookup or listing, use the resource's `local()` or `remote()` selector. Sandbox, Volume and Snapshot return their existing plural collection types. Unqualified calls follow configuration and fall back to local. Explicit selectors override the configured destination and respect managed backend restrictions.

```typescript
import { Sandbox, Volume } from "microsandbox";

const sb = await Sandbox.remote().get("worker");
const volumes = await Volume.remote().list();
const local = Sandbox.local();
```

```rust
use microsandbox::{Sandbox, Volume};

let sb = Sandbox::remote()?.get("worker").await?;
let volumes = Volume::remote()?.list().await?;
let local = Sandbox::local();
```

```python
from microsandbox import Sandbox, Volume

sb = await Sandbox.remote().get("worker")
volumes = await Volume.remote().list()
local = Sandbox.local()
```

```go
import msb "github.com/superradcompany/microsandbox/sdk/go"

sandboxes, err := msb.SandboxRemote()
if err != nil { return err }
sb, err := sandboxes.Get(ctx, "worker")
if err != nil { return err }
volumes, err := msb.VolumeRemote()
if err != nil { return err }
local, err := msb.SandboxLocal()
if err != nil { return err }
```

```ruby
require "microsandbox"

sb = Microsandbox::Sandbox.remote.get("worker")
volumes = Microsandbox::Volume.remote.list
local = Microsandbox::Sandbox.local
```

Remote selectors capture `MSB_API_KEY` and optional `MSB_API_URL` at the call, ignoring ambient backend/profile selection. Construction performs no remote lookup; validation or missing-provider errors happen before a usable remote collection is returned. Existing collections, deferred builders and resources keep captured credentials after environment changes. Go's local selectors also return an error because context/provider construction can fail. Rust selectors are gated by the corresponding local/cloud feature. Bindings require the corresponding installed provider and never fall back to the other destination.

Use `Resource.ctx(context)` or context collections when selecting a named profile, a different account or custom local configuration. Instance resources remain bound to their original destination. Rust `local_state()` / `remote_state()` expose retained backend-specific state; they do not perform live inspection.

#### Agent connection timeouts

Agent connection timeout errors identify the phase that exhausted the connection deadline: `identity` is the sandbox lookup, `websocket` covers connection establishment and upgrade, and `handshake` is the guest-agent protocol handshake. The deadline covers the whole attempt. A timeout does not retry the command or change TLS verification; retain the phase when reporting an intermittent connection failure.

This documentation is built and hosted on [Mintlify](https://mintlify.com/), a developer documentation platform.
