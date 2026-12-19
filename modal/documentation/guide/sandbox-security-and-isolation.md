# Sandbox security and isolation



## Security model

Modal Sandboxes are isolated from the host and from other workloads by one of the two [runtimes](runtime-and-platform.md#runtime) we offer:

- **gVisor**: [gVisor](https://gvisor.dev/) is a container runtime developed by Google that implements the Linux system call interface in userspace. System calls from the Sandbox are handled by gVisor instead of the host kernel, giving stronger isolation than normal container runtimes.
- **VMs**: the Sandbox runs in its own microVM with its own Linux kernel, isolated by the CPU’s hardware virtualization through the Linux [KVM](https://docs.kernel.org/virt/kvm/index.html) hypervisor. Choose the VM runtime for untrusted code that needs the strongest isolation.

[Network access controls](sandbox-networking.md#outbound-access-control) apply to both runtimes.

### Workspace and Environment isolation

Additionally, Sandboxes are not authorized to access other resources in your Modal Workspace the way that Modal Functions are [by default](restricted-access.md). As a result, the blast radius of any malicious code will be limited to the Sandbox itself.

## Further information

See [Security and Privacy at Modal](security.md#shared-responsibility-model) for details on our [data retention](security.md#data-retention) and [compliance standards](security.md#compliance-standards). All Sandbox snapshot and Volume data is encrypted at rest.

---

Importiert von <https://modal.com/docs/guide/sandbox-security-and-isolation> (Modal-Doku, nur Guide/Examples).
