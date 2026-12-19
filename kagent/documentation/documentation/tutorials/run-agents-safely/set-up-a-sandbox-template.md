# Set up a sandbox template

## Set up a sandbox template

Create a sandbox template, then start a Sandbox from it and run a command.

## Set up a sandbox template

Create a sandbox template, then start a Sandbox from it and run a command.

### About this tutorial

A Sandbox is an isolated scratch environment that a person, a script, or an agent creates to run commands. A **sandbox template** says what every Sandbox of one kind starts with: the container image that holds its programs, and the worker pool that runs it.

In this tutorial, you create a template for Python, start a Sandbox from it, and run a command in it. The kagent UI has no page for sandbox templates, so you work from the command line. For what a Sandbox is and what isolates it, see [Sandboxes](../../features/sandboxes/) and [Core concepts](../../overview/core-concepts.md).

<figure><img src="../../../.gitbook/assets/kagent sandbox template.gif" alt="A terminal creating the python sandbox template, waiting for it to be ready, creating a Sandbox from it, running python --version in it, and deleting it"><figcaption><p>Figure: Creating the template and running a command in a Sandbox</p></figcaption></figure>

**Time:** about 10 minutes.

### Before you begin

1. [Install kagent](../../install-kagent/), and make sure that the `kagent` CLI and <a href="https://jqlang.org/download/" target="_blank">`jq`</a> are on your path.
2.  Set the sandbox guest image. kagent runs its own guest program in every Sandbox, and the chart does not ship a default image for it, so a template does not become ready until you set one.

    ```bash
    cat > sandbox-values.yaml <<'EOF'
    config:
      sandboxes:
        guestImage: ghcr.io/kagent-dev/kagent/sandbox-guest@sha256:fd736fb766ca9f3cd13084353743fb49050881e464fe3f80aa715fdab6a6a769
    EOF
    ```
3.  Apply the file to your kagent release. The commands read the installed chart version, so that the upgrade keeps that version and the release’s other values.

    ```bash
    export KAGENT_CHART_VERSION=$(helm list -n kagent -o json \
      | jq -er '.[] | select(.name == "kagent") | .chart | ltrimstr("kagent-")')
    helm upgrade kagent \
      oci://ghcr.io/kagent-dev/kagent/helm/kagent \
      --namespace kagent --version "$KAGENT_CHART_VERSION" \
      --reuse-values -f sandbox-values.yaml --wait
    ```

### Choose an image

The image holds every program that the Sandbox can run. A Sandbox has no network access unless you grant it, so a command cannot install a missing package later.

1. Pick an image that already contains every program that your commands need. This tutorial uses `python:3.13-slim`.
2.  Read the image’s digest. kagent accepts only an image that is pinned to a digest.

    ```bash
    docker buildx imagetools inspect python:3.13-slim --format '{{json .Manifest.Digest}}'
    ```

### Create the template

1.  Apply the template. It uses the `kagent-default` worker pool and the snapshot location that the installation sets up.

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
2.  Wait until the template is ready. kagent builds a snapshot of the template first, which can take a minute the first time that a Worker pulls the image.

    ```bash
    kubectl wait sandboxtemplate/python -n kagent --for=condition=Ready --timeout=5m
    ```

    If the command times out, read the reason.

    ```bash
    kubectl get sandboxtemplate python -n kagent \
      -o jsonpath='{range .status.conditions[?(@.type=="Ready")]}{.status} {.reason} {.message}{end}'
    ```

    The reason `PreparationFailed` usually means that the guest image from [Before you begin](set-up-a-sandbox-template.md#before-you-begin) is not set.
3.  List the templates that you can create a Sandbox from.

    ```bash
    kagent sandbox templates
    ```

    Example output:

    ```console
    NAMESPACE  NAME    IMAGE
    kagent     python  docker.io/library/python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90
    ```

### Verify the template

1.  Create a Sandbox from the template, and save its ID. The request ID makes the command safe to retry.

    ```bash
    export SANDBOX_ID=$(kagent sandbox create python --request-id "cli-$(uuidgen)" -o json | jq -r .id)
    echo $SANDBOX_ID
    ```
2.  Run a command in the Sandbox.

    ```bash
    kagent sandbox exec $SANDBOX_ID -- python --version
    ```

    Example output:

    ```console
    Process proc-2c32646d3e4cac9f0763a1da in sandbox 01a209a5-684a-7106-85ca-8851f2059dd6: started (stdout offset 0, stderr offset 0)
    Python 3.13.18
    Process proc-2c32646d3e4cac9f0763a1da: PROCESS_STATE_EXITED, exit_code=0
    ```

### What you built

A sandbox template for Python, and a Sandbox started from it. Along the way, you used these features:

| Feature           | What you did                                                                 | Read more                                                                          |
| ----------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Sandbox templates | Pinned an image to a digest, and chose the worker pool and snapshot location | [Set up sandbox templates](../../features/sandboxes/set-up-sandbox-templates.md)   |
| The sandbox CLI   | Created a Sandbox and ran a command in it                                    | [Run commands with the CLI](../../features/sandboxes/run-commands-with-the-cli.md) |

### Clean up

1.  Delete the Sandbox.

    ```bash
    kagent sandbox delete $SANDBOX_ID
    ```
2.  Optional: Delete the template. [Build a sandbox coding agent](../use-cases/build-a-sandbox-coding-agent.md) applies the same `python` template, so keep it if you go on to that guide.

    ```bash
    kubectl delete sandboxtemplate python -n kagent
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Build a sandbox coding agent</strong></td><td>Give an agent the tools to create Sandboxes from this template.</td><td><a href="../use-cases/build-a-sandbox-coding-agent.md">build-a-sandbox-coding-agent.md</a></td></tr><tr><td><strong>Run commands with the CLI</strong></td><td>Upload files, run scripts, and suspend and resume a Sandbox.</td><td><a href="../../features/sandboxes/run-commands-with-the-cli.md">run-commands-with-the-cli.md</a></td></tr><tr><td><strong>Set up sandbox templates</strong></td><td>Read every field of a template, and how to grant network access.</td><td><a href="../../features/sandboxes/set-up-sandbox-templates.md">set-up-sandbox-templates.md</a></td></tr></tbody></table>

[Agent Substrate](agent-substrate.md)
