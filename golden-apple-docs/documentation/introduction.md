---
description: Easy, fast microVMs for untrusted workloads
---

# Introduction

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.microsandbox.dev/llms.txt Use this file to discover all available pages before exploring further.

## Introduction

> Easy, fast microVMs for untrusted workloads

microsandbox is a local-first microVM runtime for untrusted workloads: AI agents, user code, plugins, package installs, CI jobs, dev environments, scrapers, and automation.

Each sandbox is a lightweight VM with its own Linux kernel, filesystem, and network boundary. Run it on your machine without a cloud account. When you need more compute, [connect to our managed cloud](https://docs.microsandbox.dev/cloud/overview) and keep the same sandbox workflow. You can switch back whenever you want.

It keeps the familiar workflow of OCI images and command execution, while moving risky work out of the host process.

```bash
npx microsandbox run debian
```

```bash
curl -fsSL https://install.microsandbox.dev | sh
msb run debian
```

```powershell
irm https://install.microsandbox.dev/windows | iex
msb run debian
```

### Why microsandbox

* **Hardware isolation.** Each sandbox is a VM, not a container namespace on the host kernel.
* **Local runtime.** The SDK starts the sandbox process directly. No daemon, remote service, or infrastructure setup.
* **Local to cloud and back.** Run locally by default, or switch connections to run on [our managed cloud](https://docs.microsandbox.dev/cloud/overview). Keep the same SDK and sandbox code, and switch back whenever you need to.
* **Fast startup.** Sandboxes are lightweight enough to create from application code.
* **Docker-like inputs.** Use familiar OCI images from Docker Hub, GHCR, ECR, GCR, or another registry.
* **Programmable controls.** Configure resources, volumes, secrets, networking, and lifecycle from the CLI or SDK.
* **Multi-language SDKs.** TypeScript, Rust, Python, Go, and Ruby expose the same core model.

### Example use cases

* **AI agents.** Give coding agents and tool-using assistants a dedicated machine for commands, files, package installs, and generated code.
* **User code execution.** Run submitted scripts, notebooks, plugins, and extensions away from the host.
* **CI/CD and builds.** Isolate test jobs, compilers, package managers, and build tools.
* **Dev environments.** Create disposable Linux machines without touching your laptop or host Docker daemon.
* **Scrapers and automation.** Allow internet access while blocking private networks and metadata services.
* **Secure tool execution.** Run CLIs and dependencies that should not see host secrets or ambient credentials.

Guides Put microsandbox to work Tested workflows for agents, CI/CD, Docker, automation, and more.

Browse all

[Open](https://docs.microsandbox.dev/how-to/overview)

### Minimal example

```typescript
import { Sandbox } from "microsandbox";

const sb = await Sandbox.builder("hello")
    .image("python")
    .create();

try {
    const output = await sb.exec("python", ["-c", "print('Hello from a microVM!')"]);
    console.log(output.stdout());
} finally {
    await sb.stop();
    await Sandbox.remove("hello");
}
```

```rust
use microsandbox::Sandbox;

let sb = Sandbox::builder("hello")
    .image("python")
    .create()
    .await?;

let output = sb.exec("python", ["-c", "print('Hello from a microVM!')"]).await?;
println!("{}", output.stdout()?);

sb.stop().await?;
Sandbox::remove("hello").await?;
```

```python
from microsandbox import Sandbox

sb = await Sandbox.create("hello", image="python")

output = await sb.exec("python", ["-c", "print('Hello from a microVM!')"])
print(output.stdout_text)

await sb.stop()
await Sandbox.remove("hello")
```

```go
sb, err := m.CreateSandbox(ctx, "hello", m.WithImage("python"))
if err != nil {
    return err
}
defer func() {
    _ = sb.Stop(ctx)
    _ = m.RemoveSandbox(ctx, "hello")
}()

out, err := sb.Exec(ctx, "python", []string{"-c", "print('Hello from a microVM!')"})
if err != nil {
    return err
}
fmt.Println(out.Stdout())
```

```ruby
require "microsandbox"

Microsandbox::Sandbox.with("hello", image: "python") do |sb|
  output = sb.exec("python", ["-c", "print('Hello from a microVM!')"])
  puts output.stdout
end
Microsandbox::Sandbox.remove("hello")
```

### Next steps

> \[card] [Quickstart](quickstart-1.md)
>
> Install microsandbox and run your first sandbox.

> \[card] [Managed Cloud](https://docs.microsandbox.dev/cloud/overview)
>
> Explore cloud compute, pricing, and local-to-cloud workflows.

> \[card] [CLI overview](https://docs.microsandbox.dev/cli/overview)
>
> Manage sandboxes from the terminal.

> \[card] [SDK reference](https://docs.microsandbox.dev/sdk/overview)
>
> Choose a language and look up the API surface.

This documentation is built and hosted on [Mintlify](https://mintlify.com/), a developer documentation platform.
