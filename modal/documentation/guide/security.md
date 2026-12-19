# Security and privacy at Modal

This page outlines Modal’s security and privacy commitments.

Our [Trust Center](https://trust.modal.com/) provides [compliance](#compliance-standards) documentation, including our SOC 2 Type II report, our list of subprocessors, and details of our security controls.

## Information security program

Our information security (InfoSec) program covers three practice areas: application security, corporate security, and network and infrastructure security.

 Application security (AppSec)

AppSec covers how we build, test, review, and deploy the Modal platform.

- We build our software using memory-safe programming languages, including Rust (for our worker runtime and storage infrastructure) and Python (for our API servers and Modal client).
- Software dependencies are automatically audited for known vulnerabilities.
- We make decisions that minimize our attack surface. Most interactions with Modal are well-described in a gRPC API, and occur through [`modal`](https://pypi.org/project/modal), our open-source command-line tool and Python client library.
- We have automated synthetic monitoring test applications that continuously check for network and application isolation within our runtime.
- We force HTTPS (TLS) for all services, including our public website and the Dashboard. Our [client library](https://pypi.org/project/modal) connects to Modal’s servers over TLS and verifies TLS certificates on each connection.
- Your data is encrypted in transit and at rest. Read about our migration to [post-quantum cryptography](#post-quantum-cryptography-pqc).
- All public Modal APIs use [TLS 1.3](https://datatracker.ietf.org/doc/html/rfc8446).
- Internal code reviews are performed using a PR-based development workflow, and we engage external penetration testing firms to assess our software security.

  Corporate security (CorpSec)

CorpSec covers how our employees access internal systems.

- Access to internal systems requires single sign-on (SSO) through our identity provider.
- Phishing-resistant multi-factor authentication (MFA) is required for all employee accounts.
- We regularly audit access to internal systems.
- Employee laptops are enrolled in mobile device management (MDM) with full disk encryption enforced.

  Network and infrastructure security (InfraSec)

InfraSec covers how we secure the infrastructure that runs your workloads.

- We continuously monitor platform logs and metrics through third-party observability providers.
- Each container runs in its own sandbox, isolated from the host, using primitives like [gVisor](https://github.com/google/gvisor) or microVMs.
- We run business continuity and security incident exercises every year.



### Post-Quantum Cryptography (PQC)

We are adopting post-quantum cryptography (PQC) across Modal. Our public-facing endpoints negotiate the hybrid X25519MLKEM768 key exchange with clients that support it. In the near term, we will continue to use ECDSA P-384 certificates. Once publicly trusted certificate authorities support ML-DSA certificates, we will adopt them, giving customers advance notice to avoid service disruptions.

### Vulnerability remediation

We remediate vulnerabilities in Modal’s systems within the timeframes below, measured from when a fix becomes available. Severity is based on the CVSS rating of the vulnerability and our assessment of its impact on Modal.

#### Severity timeframes

- **Critical:** 24 hours
- **High:** 1 week
- **Medium:** 1 month
- **Low:** 3 months
- **Informational:** 3 months or longer

### Bug bounty program

We welcome responsible disclosure from the security community and run a private bug bounty program through HackerOne. To participate, email [security@modal.com](mailto:security@modal.com) with your HackerOne username and we will send an invite. When performing security research, you must use a Modal Workspace whose name ends in `-H1-<username>`, where `<username>` is your HackerOne username.

## Data privacy

This section covers how long each type of data is kept, which products retain no data at all, and where your data is stored.

### Data retention

Retention varies by product; the table below shows how long each type of data is retained. All stored data is encrypted at rest.

| Data | Product | Retention |
| --- | --- | --- |
| Inputs and outputs | [Functions](intro.md) (`.remote`, `.spawn`, `.map`, [Web Functions](webhooks.md), Scheduled Functions) | Up to 7 days, then deleted |
| Request and response payloads | [Servers](servers.md), [Endpoints](endpoints.md), and [Model APIs](model-apis.md) | Not stored — proxied directly to the serving container |
| App and container logs | [Functions](intro.md), [Sandboxes](sandboxes.md), [Servers](servers.md), [Endpoints](endpoints.md) | Plan-dependent: 1 day on Starter, 30 days on Team, configurable on Enterprise (see [pricing](https://modal.com/pricing)) |
| Audit logs | Workspace (Enterprise) | Per Enterprise contract (see [Audit logs](audit-logs.md)) |
| Files | [Volumes](volumes.md), [Images](images.md) | Persistent until you delete them |
| Function and Server memory snapshots | [Functions](memory-snapshots.md), [Servers](servers.md) | 30 days after creation |
| Sandbox memory snapshots | [Sandboxes](sandbox-snapshots.md) | 7 days after creation |
| Filesystem snapshots | [Sandbox filesystem snapshots](sandbox-snapshots.md) | 30 days after creation (configurable; stored as Images) |
| Directory snapshots | [Sandbox directory snapshots](sandbox-snapshots.md) | 30 days after creation (configurable) |
| Entries | [Dicts](dicts.md) | 7 days after last read or write |
| Partitions | [Queues](queues.md) | Configurable per-partition TTL (default 24 hours) |
| App, Function, and container metadata | All products | Stored for the lifetime of your account |

*While we store app logs and metadata as part of operating the platform, we access them only with your permission, to help troubleshoot an issue.*

### Zero data retention (ZDR)



Note

Our independent audit report on Modal’s [zero data retention](https://modal.com/zdr) for Model APIs is available on our [Trust Center](https://trust.modal.com).

[Servers](servers.md), [Endpoints](endpoints.md), and [Model APIs](model-apis.md) have zero data retention. Request and response payloads are never written to disk and pass through Modal only as in-flight network traffic.

For Servers, anything written to stdout or stderr is retained as container logs for your [plan’s log retention period](#data-retention), so ensure that your code does not log request or response payloads.

### Data residency

See our [data residency guide](data-residency.md) for where each type of data is stored and the controls available for residency requirements.

## Shared responsibility model

Modal prioritizes the integrity, security, and availability of customer data. Under our shared responsibility model, you also have responsibilities in the areas below.

| Area | Modal | Customer |
| --- | --- | --- |
| Access and secrets | Provides access controls, including SSO, SCIM, API tokens, and RBAC, and [Secrets](secrets.md) management for storing credentials. | Manage the identities in your Workspace, assign roles, and rotate and remove API tokens. Own the contents and rotation of your Secrets. |
| Encryption and network security | Encrypts data in transit with TLS 1.3 and at rest. | Decide which endpoints you expose and how they are authenticated. Apply any additional encryption your data requires, such as encrypting sensitive fields before they reach Modal. |
| Vulnerabilities | Patches the platform and runtimes within our [severity timeframes](#severity-timeframes) and audits our dependencies for known vulnerabilities. | Patch your Images, dependencies, and code. |
| Untrusted code | Provides isolation primitives for running untrusted code through [Restricted Functions and Sandboxes](restricted-access.md#sandboxes-offer-an-alternative-interface-for-untrusted-code). | Run untrusted code, such as LLM-generated or end-user-submitted code, using those primitives and with guardrails such as egress restrictions, resource limits, and timeouts. Keep Secrets and credentials out of untrusted workloads. |
| Data lifecycle | Ensures the durability of managed storage and applies our [retention](#data-retention) and deletion policies. | Maintain backups of the data you store in Modal and routinely verify their integrity. |
| Operations | Operates the platform for high availability, monitors it, and responds to platform incidents. | Monitor your applications and design for failover. |
| Compliance | Makes our audit reports and control documentation available on our [Trust Center](https://trust.modal.com). | Determine which laws and regulations apply to your organization and your data, and configure and use Modal to meet them. |



### Security features

We provide security features across our products to help you secure your workloads, such as single sign-on, Role-Based Access Control (RBAC), Sandbox network access controls, audit logs, and customer-supplied encryption keys.

| Product | Features |
| --- | --- |
| Workspace | [Block unauthenticated endpoints](webhook-proxy-auth.md#blocking-unauthenticated-urls), [Role-Based Access Control (RBAC)](rbac.md), [Proxies (static egress IPs)](proxy-ips.md) |
| Functions | [Restricted Functions](restricted-access.md) |
| Sandboxes | [Outbound access control](sandbox-networking.md#outbound-access-control), [Inbound access control](sandbox-networking.md#inbound-access-control) |
| Identity | [Okta SSO](okta-sso.md), [Microsoft Entra SSO](entra-sso.md), [Google Workspace SSO](google-sso.md), [Custom SAML SSO](saml-sso.md), [SCIM integration](scim?idp=okta.md), [OIDC integration](oidc-integration.md) |
| Observability | [Audit logs](audit-logs.md), [Datadog integration](datadog-integration.md), [OpenTelemetry integration](otel-integration.md) |
| Encryption | [Customer-supplied encryption keys](customer-supplied-encryption-keys.md) |



## Compliance standards



### System and Organization Controls (SOC) 2 Type II

For our latest SOC 2 Type II audit report, please visit our [Trust Center](https://trust.modal.com) to request access.

### General Data Protection Regulation (GDPR)

A Data Processing Addendum (DPA) is available on our [Trust Center](https://trust.modal.com).

### Health Insurance Portability and Accountability Act (HIPAA)



Contact [sales@modal.com](mailto:sales@modal.com) to get started with HIPAA on the [Enterprise plan](https://modal.com/pricing).

The following products are out of scope and should not be used for protected health information (PHI):

| Out of scope for PHI | Notes |
| --- | --- |
| [Volumes v1](volumes.md) | Use [Volumes v2](volumes.md#volumes-v2) instead |
| [Images](images.md) | Excluding [Filesystem and Directory Snapshots](sandbox-snapshots.md) |
| [Memory Snapshots](memory-snapshots.md) | — |
| User code | — |



## Contact

[security@modal.com](mailto:security@modal.com)

---

Importiert von <https://modal.com/docs/guide/security> (Modal-Doku, nur Guide/Examples).
