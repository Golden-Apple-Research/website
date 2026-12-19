---
description: Get a sandbox running in under 5 minutes.
---

# Quickstart

## Run your first sandbox <a href="#run-your-first-sandbox" id="run-your-first-sandbox"></a>

```
npx microsandbox run debian
```

```
curl -fsSL https://install.microsandbox.dev | sh
msb run debian
```

```
irm https://install.microsandbox.dev/windows | iex
msb run debian
```

{% hint style="success" %}
Prefer short commands such as `msb run debian` for everyday use. `msb sandbox run debian` and `msb sbx run debian` do the same thing, with the same flags. Explore the full group with `msb sandbox --help`.
{% endhint %}

Having trouble with a local installation? Choose your platform for setup checks and fixes.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Linux</strong></td><td>glibc 2.28+ and KVM</td><td><a href="https://docs.microsandbox.dev/troubleshooting/linux">https://docs.microsandbox.dev/troubleshooting/linux</a></td></tr><tr><td><strong>macOS</strong></td><td>Apple Silicon</td><td><a href="https://docs.microsandbox.dev/troubleshooting/macos">https://docs.microsandbox.dev/troubleshooting/macos</a></td></tr><tr><td><strong>Windows</strong></td><td>10+ · WHP</td><td><a href="https://docs.microsandbox.dev/troubleshooting/windows">https://docs.microsandbox.dev/troubleshooting/windows</a></td></tr></tbody></table>

For release candidates or an exact version, see [Versions](versions.md). 1

Install microsandbox

For application code, install the SDK for your language. For terminal workflows, use one of the CLI options above. These examples run locally without a cloud account or daemon. You can [switch to our managed cloud](quickstart-1.md#next-steps) when you need hosted compute.

```
npm install microsandbox
```

```
cargo add microsandbox
```

```
pip install microsandbox
```

```
go get github.com/superradcompany/microsandbox/sdk/go
```

```
gem install microsandbox
```

You can also provision the runtime with the CLI installer above or explicit SDK setup helpers. See [Runtime setup](https://docs.microsandbox.dev/sdk/setup#bring-your-own-runtime) for Node’s bundled binaries and Rust’s opt-out options.Check local virtualization support with:

```
msb doctor
```

For platform-specific setup notes, see [Linux troubleshooting](https://docs.microsandbox.dev/troubleshooting/linux), [macOS troubleshooting](https://docs.microsandbox.dev/troubleshooting/macos), or [Windows troubleshooting](https://docs.microsandbox.dev/troubleshooting/windows).2

Run code in a sandbox

Create an ephemeral sandbox, execute code inside it, and stop it when finished. Ephemeral sandboxes are removed after stopping, so the example can reuse the same name.

```
msb run python -- python3 -c "print('Hello from a microVM!')"
```

```
import { Sandbox } from "microsandbox";

const sb = await Sandbox.builder("hello")
    .image("python")
    .memory(512)
    .ephemeral(true)
    .create();

try {
    const output = await sb.exec("python", ["-c", "print('Hello from a microVM!')"]);
    console.log(output.stdout()); // Hello from a microVM!
} finally {
    await sb.stop();
}
```

```
use std::error::Error;

use microsandbox::Sandbox;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let sb = Sandbox::builder("hello")
        .image("python")
        .memory(512)
        .ephemeral(true)
        .create()
        .await?;

    let output = sb.exec("python", ["-c", "print('Hello from a microVM!')"]).await?;
    println!("{}", output.stdout()?); // Hello from a microVM!

    sb.stop().await?;
    Ok(())
}
```

```
import asyncio
from microsandbox import Sandbox

async def main():
    sb = await Sandbox.create(
        "hello",
        image="python",
        memory=512,
        ephemeral=True,
    )

    try:
        output = await sb.exec("python", ["-c", "print('Hello from a microVM!')"])
        print(output.stdout_text)  # Hello from a microVM!
    finally:
        await sb.stop()

asyncio.run(main())
```

```
sb, err := m.CreateSandbox(ctx, "hello",
    m.WithImage("python"),
    m.WithMemory(512),
    m.WithEphemeral(true),
)
if err != nil {
    return err
}
defer func() {
    _ = sb.Stop(ctx)
}()

output, err := sb.Exec(ctx, "python", []string{"-c", "print('Hello from a microVM!')"})
if err != nil {
    return err
}
fmt.Println(output.Stdout()) // Hello from a microVM!
```

```
require "microsandbox"

Microsandbox.install unless Microsandbox.installed?

Microsandbox::Sandbox.with("hello", image: "python", memory: 512, ephemeral: true) do |sandbox|
  output = sandbox.exec("python", ["-c", "print('Hello from a microVM!')"])
  puts output.stdout
end
```

If you already ran an older version of this example and retained a sandbox named `hello`, remove it with `msb stop hello` followed by `msb rm hello` on the same backend, or choose another name. Stopping a persistent sandbox retains it for later restart.

## What just happened? <a href="#what-just-happened" id="what-just-happened"></a>

Here’s what the local runtime did when you created the sandbox:

1. **Pulled the image** from Docker Hub, unless it was already cached.
2. **Assembled a copy-on-write filesystem** so changes inside the sandbox do not modify the base image.
3. **Booted a microVM** as a child process with the resource limits you configured.
4. **Started the guest agent** so the SDK can run commands and move data in and out.

The `exec` call uses the host-guest command channel, not SSH and not the sandbox network.

{% hint style="success" %}
Ready for hosted compute? Use a remote context in your SDK, or switch the CLI connection. Our managed cloud needs no local VM. See [managed cloud](https://docs.microsandbox.dev/cloud/overview) to choose a connection at startup and keep your sandbox workflow.
{% endhint %}

## Next steps <a href="#next-steps" id="next-steps"></a>

* [SDK references](https://docs.microsandbox.dev/sdk/overview#reference): choose TypeScript, Rust, Python, Go, or Ruby for sandbox lifecycle and API details
* [Protect API credentials](https://docs.microsandbox.dev/sandboxes/secrets): let sandboxed code use an API without receiving the credential value
* [Browse guides](https://docs.microsandbox.dev/how-to/overview): set up agents, CI/CD, Docker, and more
* [Run on our managed cloud](https://docs.microsandbox.dev/cloud/overview): choose a connection and keep your sandbox workflow
* [Modify live sandbox settings](https://docs.microsandbox.dev/sandboxes/tuning): resize headroom, labels, secrets, and storage
* [Troubleshoot Linux setup](https://docs.microsandbox.dev/troubleshooting/linux): KVM, `/dev/kvm`, and permissions
* [Troubleshoot macOS setup](https://docs.microsandbox.dev/troubleshooting/macos): Apple Silicon and local runtime checks
* [Troubleshoot Windows setup](https://docs.microsandbox.dev/troubleshooting/windows): WHP, `msb doctor`, and runtime setup
* [Run commands and stream output](https://docs.microsandbox.dev/sandboxes/commands): `exec`, `shell`, `attach`, and streaming
* [Control network access](https://docs.microsandbox.dev/networking/overview): policies, DNS interception, and secret protection
* [Manage sandboxes with the CLI](https://docs.microsandbox.dev/cli/overview): create, inspect, and manage sandboxes from the terminal
