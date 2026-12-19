# Set up sandbox templates

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Turn on Sandboxes in your installation, choose a tools image, and create the SandboxTemplate that every Sandbox starts from.

A SandboxTemplate**SandboxTemplate**A kagent custom resource that prepares a reusable runtime with a tools image, environment variables, WorkerPool, snapshot storage, and egress policy references. Sandboxes are created from this template.[Learn more](set-up-sandbox-templates.md) defines the tools environment that a Sandbox starts from. It names a tools image, the WorkerPool**WorkerPool**A Kubernetes custom resource declaring how many Workers to keep running and which sandbox class they use. An operator must provision one before any Agent can compile.[Learn more](../../overview/agent-substrate-architecture.md#workers-and-workerpools) that runs it, and the network access that it gets. An operator creates templates, and a caller picks one by namespace and name when it creates a Sandbox. This page shows how to set up the installation for Sandboxes, choose an image, and create a template.

## Before you begin

1.  [Install kagent](../../install-kagent/), then save the following settings in `sandbox-values.yaml`. Sandbox preparation needs a guest image. The chart does not ship a default guest image, so a SandboxTemplate does not become ready until you set one. The remaining values allocate the compute that each Sandbox runs on and bound how long it lives.

    ```bash
    cat > sandbox-values.yaml <<'EOF'
    config:
      sandboxes:
        guestImage: ghcr.io/kagent-dev/kagent/sandbox-guest@sha256:fd736fb766ca9f3cd13084353743fb49050881e464fe3f80aa715fdab6a6a769
        cpu: "1"
        memory: 1Gi
        defaultTtl: 3600s
        maxTtl: 86400s
    EOF
    ```

    Apply the file to your existing Helm release. The following commands use <a href="https://jqlang.org/download/" target="_blank">`jq`</a> to read the installed chart version, so the upgrade preserves both that version and the release’s other values.

    ```bash
    export KAGENT_CHART_VERSION=$(helm list -n kagent -o json \
      | jq -er '.[] | select(.name == "kagent") | .chart | ltrimstr("kagent-")')
    helm upgrade kagent \
      oci://ghcr.io/kagent-dev/kagent/helm/kagent \
      --namespace kagent --version "$KAGENT_CHART_VERSION" \
      --reuse-values -f sandbox-values.yaml --wait
    ```

    A SandboxTemplate cannot override these values, so they apply to every Sandbox in the installation.

    The **guest image** provides kagent’s process and file service. Use the published `kagent/sandbox-guest` image for your release, or mirror that image into your own registry. A custom build must provide a compatible `kagent-sandbox-guest` executable at `/usr/local/bin/kagent-sandbox-guest`, including its readiness endpoint and process and file APIs. A custom build is useful when you maintain a patched guest. An arbitrary Python or Node.js image cannot replace it. To add interpreters, packages, or command line tools for a task, customize the SandboxTemplate’s `spec.workload.image` instead, as described in [Choose a tools image](set-up-sandbox-templates.md#choose-a-tools-image).

    | Value                         | Default  | Description                                                                                                                                                                                                                                                                                                      |
    | ----------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `config.sandboxes.guestImage` | `""`     | Required. The complete, digest-pinned reference to the image that supplies kagent’s guest service, as described above. The controller passes the reference to Agent Substrate unchanged and does not resolve tags, so pin a digest. Setting `global.imageRegistry` rewrites the registry host of this reference. |
    | `config.sandboxes.cpu`        | `1`      | CPU allocated to each Sandbox.                                                                                                                                                                                                                                                                                   |
    | `config.sandboxes.memory`     | `1Gi`    | Memory allocated to each Sandbox.                                                                                                                                                                                                                                                                                |
    | `config.sandboxes.defaultTtl` | `3600s`  | Lifetime applied when `kagent sandbox create` omits `--ttl`. Durations in the `config` block take protobuf seconds notation, so `3600s` rather than `1h`.                                                                                                                                                        |
    | `config.sandboxes.maxTtl`     | `86400s` | Upper bound on any requested lifetime, which the controller caps at `86400s`. A Sandbox expires the configured interval after it is created, regardless of how recently a command ran in it.                                                                                                                     |
2.  Download the latest kagent CLI.

    ```bash
    curl -sL https://kagent.dev/install | bash
    ```

    To install a particular version instead, run `curl -sL https://kagent.dev/install | bash -s -- --version v1.1.0`.

    On Windows, run `irm https://raw.githubusercontent.com/kagent-dev/kagent/main/scripts/get-kagent.ps1 | iex` in PowerShell instead. For details, see <a href="../../install-kagent/advanced-install.md#install-kagent" target="_blank">Install with the CLI</a>.

## Choose a tools image

Each Sandbox needs a container image with all of the tools, or programs, that the Sandbox can run, such as an interpreter, a compiler, or a command line tool. kagent adds its own guest program to every Sandbox to serve process and file operations, so the tools image needs nothing else. You can use a public image as it is, or build your own.

1. Pick a public image such as Python, or build an image that already contains every program that the Sandbox needs. A Sandbox has no outbound network access by default, so a command cannot install a missing package at run time unless you [grant network access](set-up-sandbox-templates.md#grant-network-access).
2.  Look up the image’s digest. The API server rejects an image that is referenced by a tag alone, because each prepared revision must be reproducible. For a multi-architecture image, use the digest of the image index, so that each node pulls the variant for its own architecture.

    ```bash
    docker buildx imagetools inspect python:3.13-slim --format '{{json .Manifest.Digest}}'
    ```

    Example output:

    ```console
    "sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90"
    ```
3.  Check the image against the following requirements, which kagent applies when it runs the image.

    | Behavior                                    | What it means for your image                                                                                                                                                          |
    | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | kagent replaces the entrypoint.             | The image’s own `ENTRYPOINT` and `CMD` do not run. A SandboxTemplate does not take a startup command, so start any process that a task needs through a process call.                  |
    | kagent mounts a durable volume at `/data`.  | Anything that the image places under `/data` is hidden by the mount. Install programs and files elsewhere, such as under `/opt` or `/usr/local`.                                      |
    | Commands start in `/data/workspace`.        | The guest creates `/data/workspace` and `/data/guest-logs` before the Sandbox reports ready. If the image runs as a user other than root, that user must be able to write to `/data`. |
    | The Workers must be able to pull the image. | If the image is in a private registry, configure the pull credentials for the WorkerPool’s nodes.                                                                                     |

## Create a SandboxTemplate

A SandboxTemplate is a namespaced kagent custom resource that describes a reusable runtime for Sandbox instances.

1.  Create a SandboxTemplate. The following example uses the Python image from the previous section.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: SandboxTemplate
    metadata:
      name: python
      namespace: kagent
    spec:
      workload:
        image: docker.io/library/python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90
      env:
        - name: LANG
          value: C.UTF-8
      substrate:
        workerPoolRef:
          name: kagent-default
        snapshotPolicy:
          location: s3://ate-snapshots/kagent/
    EOF
    ```

    Review the following table to understand this configuration. For the complete schema, see the [API reference](../../reference/api-reference.md#sandboxtemplate).

    | Field                               | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
    | ----------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `workload.image`                    | Yes      | The tools image, pinned by `sha256` digest, in the `<image>@sha256:<digest>` form. The API server rejects a reference without a digest, with the message `spec.workload.image in body should match '^[^[:space:]@]+@sha256:[a-f0-9]{64}$'`.                                                                                                                                                                                                                                                                                                      |
    | `env`                               | No       | Environment variables for every process in the Sandbox. This example sets `LANG=C.UTF-8` to select a UTF-8 locale for programs that read the locale setting, so they can handle non-ASCII text consistently. Each entry sets a literal `value`, which is required and can be an empty string. A template cannot read a value from a Secret, and the API server rejects a `credentialRef` entry as an unknown field. To give a Sandbox a credential, [inject it at the egress gateway](set-up-sandbox-templates.md#grant-network-access) instead. |
    | `substrate.workerPoolRef.name`      | Yes      | The WorkerPool that runs the Sandboxes. The pool also decides the sandbox class, such as gVisor.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
    | `substrate.workerPoolRef.namespace` | No       | The namespace of the WorkerPool. When this field is omitted, the pool must be in the template’s namespace. For the rules that apply to a pool in another namespace, see <a href="../../operations/run-and-maintain/run-agents-in-multiple-namespaces.md#place-actors-on-a-workerpool-in-another-namespace" target="_blank">Place Actors on a WorkerPool in another namespace</a>.                                                                                                                                                                |
    | `substrate.snapshotPolicy.location` | Yes      | The object storage location for the Sandbox’s snapshots**Snapshot**The stored state that an Actor suspends to, held in object storage. Resuming restores the Actor from its most recent snapshot, which is what makes suspending idle agents cheap.[Learn more](../../operations/substrate-runtime/suspend-and-resume.md#what-a-snapshot-captures).                                                                                                                                                                                              |
    | `egressPolicyRefs`                  | No       | Up to 16 EgressPolicy resources in the template’s namespace that grant the Sandbox outbound access. When this field is omitted, the Sandbox has no outbound access. Each reference takes a `name`, and an optional `group` and `kind` that default to `api.kagent.dev` and `EgressPolicy`.                                                                                                                                                                                                                                                       |
2.  Confirm that the template is ready. kagent builds a snapshot of the template’s runtime before it reports `Ready`, which can take a minute the first time that a Worker pulls the image.

    ```bash
    kubectl get sandboxtemplate python -n kagent \
      -o jsonpath='{range .status.conditions[?(@.type=="Ready")]}{.status} {.reason} {.message}{end}'
    ```

    Example output:

    ```console
    True Prepared Sandbox runtime is prepared
    ```

    If the template is not ready, the reason in the `Ready` condition tells you why. Review the following table for each reason and what to do.

    | Reason                  | What it means                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
    | ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `Preparing`             | kagent is still building the snapshot. Wait, then check again.                                                                                                                                                                                                                                                                                                                                                                                                                            |
    | `Prepared`              | The template is ready, and callers can create Sandboxes from it.                                                                                                                                                                                                                                                                                                                                                                                                                          |
    | `ActorTemplateRetrying` | The snapshot build failed, and kagent retries it after 15 seconds, 1 minute, 4 minutes, and then every 10 minutes. The message names the failure reason, the retry number, and its time, such as `golden build failed (GoldenActorCrashed), retry 1 at 2026-11-18T21:05:03Z`. Common causes are an image that the Workers cannot pull and a wrong guest image. For the full error, read the controller logs.                                                                              |
    | `PreparationFailed`     | kagent cannot compile the template into a runtime and does not build a snapshot. When `config.sandboxes.guestImage` is empty or not pinned by digest, the controller logs `sandbox workload and guest images must be pinned by sha256 digest`. [Set the guest image in `sandbox-values.yaml`](set-up-sandbox-templates.md#before-you-begin) and upgrade the release. kagent then prepares the template, so you do not need to recreate it. For any other cause, read the controller logs. |
    | `WorkerPoolNotFound`    | The WorkerPool that `substrate.workerPoolRef` references does not exist, or its namespace is outside the controller’s watch scope. Create the WorkerPool, set the reference to an existing one, or add the pool’s namespace to the watch scope.                                                                                                                                                                                                                                           |
3.  Confirm that callers can see the template.

    ```bash
    kagent sandbox templates
    ```

    Example output:

    ```console
    NAMESPACE  NAME    IMAGE
    kagent     python  docker.io/library/python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90
    ```

## Start sandboxes from a repository

To start every Sandbox of a template from a Git repository, set `spec.workspace.repositories` on the template. kagent checks out the repository into `/data/workspace` before the template reports `Ready`, and Agent Substrate saves the checkout in the template’s snapshot. When you configure a repository, the tools image must include `git`.

1.  Create a Secret for the repository credential, and a SandboxTemplate that selects the repository. For a public repository, omit the Secret and `credentialRef`.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: v1
    kind: Secret
    metadata:
      name: github-git
      namespace: kagent
    stringData:
      authorization: "Basic <base64 of user:token>"
    ---
    apiVersion: api.kagent.dev/v1alpha3
    kind: SandboxTemplate
    metadata:
      name: repo-python
      namespace: kagent
    spec:
      workload:
        image: ghcr.io/<org>/python-git@sha256:<digest>
      workspace:
        repositories:
          - url: https://github.com/<org>/<repo>.git
            ref: 0123456789abcdef0123456789abcdef01234567
            credentialRef:
              name: github-git
              key: authorization
      substrate:
        workerPoolRef:
          name: kagent-default
        snapshotPolicy:
          location: s3://ate-snapshots/kagent/
    EOF
    ```

    Review the following table to understand this configuration. For the complete schema, see the <a href="../../reference/api-reference.md#sandboxtemplate" target="_blank">API reference</a>.

    | Field                                              | Required | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
    | -------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `spec.workspace`                                   | No       | The initial workspace for Sandboxes that use the template. To start with an empty `/data/workspace` directory, omit this field or leave `repositories` empty.                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
    | `spec.workspace.repositories`                      | No       | The Git repository list to prepare before the template reports `Ready`. The list accepts at most one entry.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
    | `spec.workspace.repositories[].url`                | Yes      | The HTTPS repository URL. The API server rejects URLs that use `http`, include embedded credentials, include a query string, or include a fragment.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
    | `spec.workspace.repositories[].ref`                | Yes      | A branch, tag, or full commit SHA.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
    | `spec.workspace.repositories[].credentialRef`      | No       | A key in a Secret in the namespace of the SandboxTemplate. The key stores the Git `Authorization` header value. Set both the Secret `name` and the `key`. The API server rejects `optional: true`.                                                                                                                                                                                                                                                                                                                                                                                                                                      |
    | `spec.workspace.repositories[].credentialProvider` | No       | An external credential provider that returns the Git `Authorization` header value. Set `name` to the registered provider and `path` to the credential within that provider. Both fields take the same values as in an <a href="../egress-policies.md#use-an-external-credential-provider" target="_blank">EgressPolicy</a>. The credential is always requested under the namespace of the SandboxTemplate. The field has no prefix, so the provider must return the complete header value. The provider authorizes the identity of the Actor that prepares the workspace. Set either `credentialRef` or `credentialProvider`, not both. |

    When the exact source matters, use a full commit SHA for `ref`. kagent resolves a branch or tag once, when it prepares the revision, so new Sessions and Sandboxes keep receiving that commit after the branch moves. To select a new commit, update `ref`.

    The `credentialRef` Secret key holds the complete `Authorization` header value, `Basic` followed by the base64 encoding of `<user>:<token>`. During preparation, the Agent Substrate egress gateway replaces a placeholder header with the Secret value. The real value never reaches the runtime, the Git remote, or the snapshot, and the credential does not apply after preparation. To fetch or push from a running Session or Sandbox, [grant access to the Git host](../egress-policies.md#grant-access-to-a-destination) by using an EgressPolicy.
2.  Before callers create Sandboxes from the template, wait for the template to report `Ready`. If the preparation fails, the `Ready` reason is `ActorTemplateRetrying` while kagent retries. Common causes are a tools image without `git`, a wrong credential, and an unreachable repository. A corrected credential takes effect at the next retry, with no change to the template.

    ```bash
    kubectl get sandboxtemplate repo-python -n kagent \
      -o jsonpath='{range .status.conditions[?(@.type=="Ready")]}{.status} {.reason} {.message}{end}'
    ```

    The output starts with `True` when the preparation is complete.

Each Sandbox gets an independent writable copy of the prepared checkout. When a Sandbox is suspended and resumed, kagent restores the saved files without fetching the repository again. A change to `spec.workspace` applies only to Sandboxes that are created after the template reports `Ready` again.

## Grant network access

A Sandbox cannot open any outbound connection until its template selects an EgressPolicy. Inside the Sandbox, a destination that no policy allows does not resolve, so a client reports a name-resolution error. For example, Python reports `Name or service not known`.

To allow a destination, [create and attach an egress policy](../egress-policies.md#grant-access-to-a-destination) in the template’s namespace. Use the “Standalone sandbox” tab in that procedure to add the policy to `spec.egressPolicyRefs` on the `python` template. A policy change applies to running and suspended Sandboxes without recreating them.

## Update or delete a template

When you edit a template, kagent prepares a new revision. New Sandboxes use the new revision after it is ready, and existing Sandboxes keep the revision that they were created from. If the new revision fails to prepare, callers keep creating Sandboxes from the last revision that succeeded.

When you delete a template, callers can no longer create Sandboxes from it. Sandboxes that already exist keep running until they are deleted or expire.

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Run commands with the CLI</strong></td><td>Create a Sandbox from this template, run commands, and move files.</td><td><a href="run-commands-with-the-cli.md">run-commands-with-the-cli.md</a></td></tr><tr><td><strong>Egress policies</strong></td><td>Grant a Sandbox access to a destination, and inject a credential.</td><td><a href="../egress-policies.md">egress-policies.md</a></td></tr></tbody></table>

[About sandboxes](about-sandboxes.md)[Run commands with the CLI](run-commands-with-the-cli.md)
