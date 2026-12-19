# Build a sandbox coding agent

## Build a sandbox coding agent

Build an agent that writes Python code, runs it in an isolated Sandbox, and reports the result.

## Build a sandbox coding agent

Build an agent that writes Python code, runs it in an isolated Sandbox, and reports the result.

### About this tutorial

Build an agent that writes a Python program for a request, runs it in a fresh Sandbox, reports the output, and deletes the Sandbox. The Sandbox keeps the code that the agent writes apart from the agent itself, with its own files and no network access unless you grant it.

This tutorial has two parts. You prepare Sandboxes from the command line, because the kagent UI has no page for sandbox templates. Then you build the agent in the kagent UI or as YAML. For how a Sandbox is isolated and how long it lives, see [About Sandboxes](../../features/sandboxes/about-sandboxes.md).

**Time:** about 20 minutes.

### Before you begin

If kagent already runs in your cluster, skip these steps.

1. Install <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a> 3, and <a href="https://kind.sigs.k8s.io/docs/user/quick-start/#installation" target="_blank">`kind`</a> v0.32.0 or later.
2.  Create a local kind cluster. To use a Kubernetes cluster that you already run, at version 1.37 or later, skip this step.

    ```bash
    kind create cluster --name kagent --image kindest/node:v1.37.0
    ```
3. Set the API key of your model provider, then install the kagent CLI and run it. `kagent install` sets up the CRDs, Agent Substrate, a development PostgreSQL database, and kagent, and takes a few minutes.
4.  Check that the kagent pods run. Every pod reports `Running`.

    ```bash
    kubectl get pods -n kagent
    ```

### Set the sandbox guest image

1.  Choose the sandbox guest image. kagent runs its own guest program in every Sandbox, and the chart does not ship a default image for it, so a sandbox template does not become ready until you set one. Save the setting in a values file.

    ```bash
    cat > sandbox-values.yaml <<'EOF'
    config:
      sandboxes:
        guestImage: ghcr.io/kagent-dev/kagent/sandbox-guest@sha256:fd736fb766ca9f3cd13084353743fb49050881e464fe3f80aa715fdab6a6a769
    EOF
    ```
2.  Apply the file to your kagent release. The commands use <a href="https://jqlang.org/download/" target="_blank">`jq`</a> to read the installed chart version, so that the upgrade keeps that version and the release’s other values.

    ```bash
    export KAGENT_CHART_VERSION=$(helm list -n kagent -o json \
      | jq -er '.[] | select(.name == "kagent") | .chart | ltrimstr("kagent-")')
    helm upgrade kagent \
      oci://ghcr.io/kagent-dev/kagent/helm/kagent \
      --namespace kagent --version "$KAGENT_CHART_VERSION" \
      --reuse-values -f sandbox-values.yaml --wait
    ```

### Set up a sandbox template

A SandboxTemplate names the image that every Sandbox starts from. The image holds the programs that the agent can run. This template uses a Python image.

1.  Create the template.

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
2.  Confirm that the template is ready. This step can take a minute the first time, while a Worker pulls the image.

    ```bash
    kubectl get sandboxtemplate python -n kagent \
      -o jsonpath='{range .status.conditions[?(@.type=="Ready")]}{.status} {.reason} {.message}{end}'
    ```

    Example output:

    ```console
    True Prepared Sandbox runtime is prepared
    ```

    If the output reports `False PreparationFailed`, the guest image from [Set the sandbox guest image](build-a-sandbox-coding-agent.md#set-the-sandbox-guest-image) is not set.

### Create the agent

Build the agent step by step in the kagent UI, or apply the same resources as YAML and talk to the agent with the kagent CLI. The tab that you pick applies to every step on the page.

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then create the agent.

<figure><img src="../../../.gitbook/assets/kagent ui code runner.gif" alt="The kagent UI creating an agent named code-runner and choosing the sandbox tools of the kagent-api server"><figcaption><p>Figure: Creating the code-runner agent with the sandbox tools, sped up</p></figcaption></figure>

1. In the sidebar, click **Agents**, and then click **New Agent**.
2. In the **Name** field, enter `code-runner`. Leave the **Namespace** as `kagent`, and leave **Shared harness** set to `kagent-default`.
3.  In the **Template** section, select **Inline**, and fill in the template.

    | Field                   | Value                                                  |
    | ----------------------- | ------------------------------------------------------ |
    | **Model configuration** | `kagent/default-model-config`                          |
    | **Description**         | `Runs Python code in a Sandbox and reports the result` |
4.  In the **System prompt** field, enter the following prompt.

    ```
    You run Python code for the user in a standalone kagent Sandbox.
    - Create one Sandbox per request from the python SandboxTemplate in the
      kagent namespace, with a new request_id and ttl_seconds set to 900.
      If a call fails, retry it with the same request_id.
    - Write the code to main.py with write_sandbox_file, with the file bytes
      as standard base64.
    - Run it with start_sandbox_process, using the command
      ["python3", "main.py"]. Poll get_sandbox_process until the state is
      PROCESS_STATE_EXITED, then read the output with read_sandbox_outputs.
    - Always delete the Sandbox with delete_sandbox before you answer.
    - Reply with the program output and its exit code.
    ```

    The prompt names the template, so that the agent does not have to discover one. It also tells the agent to delete the Sandbox, so that Sandboxes do not pile up.
5. Under **Tools from MCP servers**, click **Add an MCP server**, and choose `kagent/kagent-api` from the **MCP server** list. This server is kagent’s own, and it offers the sandbox tools.
6. From the tool list beside it, choose these tools: `list_sandbox_templates`, `create_sandbox`, `get_sandbox`, `write_sandbox_file`, `start_sandbox_process`, `get_sandbox_process`, `read_sandbox_outputs`, `read_sandbox_file`, and `delete_sandbox`.
7. Click **Create agent**, and then click **Refresh** until the agent is **Ready**. This agent can take a couple of minutes to prepare.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository. The sandbox template is already YAML, in [Set up a sandbox template](build-a-sandbox-coding-agent.md#set-up-a-sandbox-template).

<details open>

<summary>The code-runner agent, with the sandbox tools</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: Agent
metadata:
  name: code-runner
  namespace: kagent
spec:
  harnessRef:
    name: kagent-default
  template:
    inline:
      description: Runs Python code in a Sandbox and reports the result
      modelConfig:
        name: default-model-config
      systemPrompt: |-
        You run Python code for the user in a standalone kagent Sandbox.
        - Create one Sandbox per request from the python SandboxTemplate in the
          kagent namespace, with a new request_id and ttl_seconds set to 900.
          If a call fails, retry it with the same request_id.
        - Write the code to main.py with write_sandbox_file, with the file bytes
          as standard base64.
        - Run it with start_sandbox_process, using the command
          ["python3", "main.py"]. Poll get_sandbox_process until the state is
          PROCESS_STATE_EXITED, then read the output with read_sandbox_outputs.
        - Always delete the Sandbox with delete_sandbox before you answer.
        - Reply with the program output and its exit code.
      tools:
        - mcp:
            server:
              kind: RemoteMCPServer
              name: kagent-api
            tools:
              - list_sandbox_templates
              - create_sandbox
              - get_sandbox
              - write_sandbox_file
              - start_sandbox_process
              - get_sandbox_process
              - read_sandbox_outputs
              - read_sandbox_file
              - delete_sandbox
EOF
```

</details>
{% endtab %}
{% endtabs %}

### Run code through the agent

{% tabs %}
{% tab title="kagent UI" %}
1. Click the agent name, `code-runner`, to open its chat page.
2. Send a request, such as `Compute the sum of the numbers [2, 3, 5] in Python and print it as JSON.`

The conversation shows each tool call that the agent makes: creating the Sandbox, writing the file, starting the process, reading the output, and deleting the Sandbox.
{% endtab %}

{% tab title="YAML" %}
1.  Wait for the agent to report `Ready`.

    ```bash
    kubectl wait agent/code-runner -n kagent --for=condition=Ready --timeout=5m
    ```
2.  Create a Session against the agent, and save its ID. The command uses <a href="https://jqlang.org/download/" target="_blank">`jq`</a> to read the ID out of the JSON output.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent code-runner -o json | jq -r '.session.id')
    ```
3.  Send a message to the Session.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "Compute the sum of the numbers [2, 3, 5] in Python and print it as JSON."
    ```

    The agent creates a Sandbox, writes and runs the file, reports the output, and deletes the Sandbox. The wording of the reply depends on the model.
{% endtab %}
{% endtabs %}

### Verify the agent

1.  Check that the agent is ready.

    ```bash
    kubectl get agent code-runner -n kagent
    ```

    Example output:

    ```console
    NAME          READY   AGE
    code-runner   True    5m
    ```
2. Check the reply to the request that you sent. It reports the program output, which contains `10`, and the exit code `0`.
3. Check that the agent deleted its Sandbox. The conversation in the kagent UI shows a `delete_sandbox` call before the answer.

### What you built

An agent that runs the code it writes in a fresh, isolated Sandbox, and cleans up after itself. Along the way, you used these features:

| Feature                     | What you did                                                                    | Read more                                                                          |
| --------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Sandbox templates           | Set the guest image, and created a template from a Python image                 | [Sandbox templates](../../features/sandboxes/set-up-sandbox-templates.md)          |
| Agent sandbox tools         | Gave the agent the sandbox tools of the built-in `kagent-api` server            | [Give an agent sandbox tools](../../features/sandboxes/give-an-agent-a-sandbox.md) |
| Agents and inline templates | Told the agent in its prompt which template to use and when to delete a Sandbox | [About agents](../../features/agents/about-agents.md)                              |

### Clean up

1.  Delete the agent and the sandbox template.

    ```bash
    kubectl delete agent code-runner -n kagent
    kubectl delete sandboxtemplate python -n kagent
    ```
2.  Optional: Delete the local values file. The guest image setting stays on your kagent release, so other sandbox templates can use it.

    ```bash
    rm sandbox-values.yaml
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Give an agent sandbox tools</strong></td><td>Read the full list of sandbox tools and who owns an agent’s Sandboxes.</td><td><a href="../../features/sandboxes/give-an-agent-a-sandbox.md">give-an-agent-a-sandbox.md</a></td></tr><tr><td><strong>About Sandboxes</strong></td><td>Read how Sandboxes are isolated, suspended, and resumed.</td><td><a href="../../features/sandboxes/about-sandboxes.md">about-sandboxes.md</a></td></tr></tbody></table>

[Build a K8s SRE](build-a-k8s-sre.md)[Build a scheduled agent](build-a-scheduled-agent.md)
