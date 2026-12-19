# Build a K8s SRE

## Build a K8s SRE

Build a Kubernetes SRE agent that investigates the cluster on its own and asks for approval before it changes anything.

## Build a K8s SRE

Build a Kubernetes SRE agent that investigates the cluster on its own and asks for approval before it changes anything.

### About this tutorial

Build an agent that works like a careful site reliability engineer. It reads the cluster on its own to find out what is wrong, and it stops to ask you before it changes anything.

kagent installs an MCP server, `kagent-tool-server`, with tools for Kubernetes. You give the agent two sets of those tools: read-only tools that it can call freely, and tools that change the cluster, which need your approval on every call. For how a tool call pauses for a person, see [Human in the loop](../../features/agents/human-in-the-loop.md). For how an agent is put together, see [About agents](../../features/agents/about-agents.md).

**Time:** about 15 minutes.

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

<figure><img src="../../../.gitbook/assets/kagent ui k8s sre.gif" alt="The kagent UI creating an agent named k8s-sre with read-only Kubernetes tools and a second set of tools that require approval"><figcaption><p>Figure: Creating the k8s-sre agent with two sets of tools, sped up</p></figcaption></figure>

1. In the sidebar, click **Agents**, and then click **New Agent**.
2. In the **Name** field, enter `k8s-sre`. Leave the **Namespace** as `kagent`, and leave **Shared harness** set to `kagent-default`.
3.  In the **Template** section, select **Inline**, and fill in the template.

    | Field                   | Value                                             |
    | ----------------------- | ------------------------------------------------- |
    | **Model configuration** | `kagent/default-model-config`                     |
    | **Description**         | `Kubernetes SRE that investigates before it acts` |
4.  In the **System prompt** field, enter the following prompt.

    ```
    You are a Kubernetes site reliability engineer.
    Investigate with your read-only tools before you suggest a change.
    Explain what you found, then propose the smallest fix.
    Never guess. When the tools cannot answer, say so.
    ```
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository.

<details open>

<summary>The k8s-sre agent, with both sets of tools</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: Agent
metadata:
  name: k8s-sre
  namespace: kagent
spec:
  harnessRef:
    name: kagent-default
  template:
    inline:
      description: Kubernetes SRE that investigates before it acts
      modelConfig:
        name: default-model-config
      systemPrompt: |-
        You are a Kubernetes site reliability engineer.
        Investigate with your read-only tools before you suggest a change.
        Explain what you found, then propose the smallest fix.
        Never guess. When the tools cannot answer, say so.
      tools:
        - mcp:
            server:
              kind: RemoteMCPServer
              name: kagent-tool-server
            tools:
              - k8s_get_resources
              - k8s_describe_resource
              - k8s_get_events
              - k8s_get_pod_logs
        - mcp:
            requireApproval: true
            server:
              kind: RemoteMCPServer
              name: kagent-tool-server
            tools:
              - k8s_scale
              - k8s_rollout
EOF
```

</details>
{% endtab %}
{% endtabs %}

### Give it read-only tools

{% tabs %}
{% tab title="kagent UI" %}
1. Under **Tools from MCP servers**, click **Add an MCP server**, and choose `kagent/kagent-tool-server` from the **MCP server** list.
2.  From the tool list beside it, choose the tools that only read. Type part of a name to find a tool.

    | Tool                    | What it does                                   |
    | ----------------------- | ---------------------------------------------- |
    | `k8s_get_resources`     | Lists resources, such as pods and deployments. |
    | `k8s_describe_resource` | Describes one resource.                        |
    | `k8s_get_events`        | Reads events.                                  |
    | `k8s_get_pod_logs`      | Reads the logs of a pod.                       |

    Leave **Require approval** cleared for this set.
{% endtab %}

{% tab title="YAML" %}
The manifest from [Create the agent](build-a-k8s-sre.md#create-the-agent) already includes this set. It is the first `mcp` entry under `tools`, which lists the four read-only tools and has no `requireApproval` field.
{% endtab %}
{% endtabs %}

### Give it tools that need approval

{% tabs %}
{% tab title="kagent UI" %}
1. Click **Add an MCP server** again, and choose `kagent/kagent-tool-server` a second time.
2. From the tool list, choose `k8s_scale` and `k8s_rollout`.
3. Select **Require approval**. The agent now pauses before each of these tools runs, and waits for you to approve or reject the call.
4. Click **Create agent**, and then click **Refresh** until the agent is **Ready**.
{% endtab %}

{% tab title="YAML" %}
The manifest from [Create the agent](build-a-k8s-sre.md#create-the-agent) already includes this set. It is the second `mcp` entry under `tools`, with `requireApproval: true` and the tools `k8s_scale` and `k8s_rollout`.
{% endtab %}
{% endtabs %}

### Ask it about the cluster

{% tabs %}
{% tab title="kagent UI" %}
1. Click the agent name, `k8s-sre`, to open its chat page.
2. Ask a question that the read-only tools can answer, such as `Are any pods in the kagent namespace unhealthy?`
3. Ask for a change, such as `Scale the kagent-ui deployment to 2 replicas.` The agent asks for your approval before it calls `k8s_scale`.
{% endtab %}

{% tab title="YAML" %}
1.  Wait for the agent to report `Ready`.

    ```bash
    kubectl wait agent/k8s-sre -n kagent --for=condition=Ready --timeout=5m
    ```
2.  Create a Session against the agent, and save its ID. The command uses <a href="https://jqlang.org/download/" target="_blank">`jq`</a> to read the ID out of the JSON output.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent k8s-sre -o json | jq -r '.session.id')
    ```
3.  Send a message to the Session.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "Are any pods in the kagent namespace unhealthy?"
    ```

    The agent calls its read-only tools, such as `k8s_get_resources`, and explains what it found. The wording of the reply depends on the model.

The CLI cannot approve a tool call. When you ask the agent for a change, such as `Scale the kagent-ui deployment to 2 replicas.`, the turn pauses before `k8s_scale` runs. `kagent agent invoke` prints the agent’s text and `Input required to continue this Session.`, and then exits. To see the agent ask first, and to approve or reject the call, ask for the change on the agent’s chat page in the kagent UI, as in the kagent UI tab of this step.
{% endtab %}
{% endtabs %}

### Verify the agent

1.  Check that the agent is ready.

    ```bash
    kubectl get agent k8s-sre -n kagent
    ```

    Example output:

    ```console
    NAME      READY   AGE
    k8s-sre   True    5m
    ```
2.  Check that the agent binds both sets of tools, and that only the second set requires approval.

    ```bash
    kubectl get agent k8s-sre -n kagent \
      -o jsonpath='{range .spec.template.inline.tools[*]}{.mcp.requireApproval}{" "}{.mcp.tools}{"\n"}{end}'
    ```

    The first line lists the four read-only tools with no approval flag. The second line starts with `true` and lists `k8s_scale` and `k8s_rollout`.
3. On the agent’s chat page in the kagent UI, ask for a change, such as `Scale the kagent-ui deployment to 2 replicas.` The agent stops and asks you to approve or reject the `k8s_scale` call. Reject it to leave the deployment as it is.

### What you built

An agent that investigates the cluster freely and asks before it changes anything. Along the way, you used these features:

| Feature                     | What you did                                                         | Read more                                                                                                          |
| --------------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Agents and inline templates | Gave the agent its model and SRE prompt in one form                  | [About agents](../../features/agents/about-agents.md), [System prompts](../../features/agents/system-prompts.md)   |
| MCP tools                   | Bound selected tools from the built-in `kagent-tool-server`          | [About tools](../../features/skills-and-mcp/about-tools.md), [Tools ecosystem](../../reference/tools-ecosystem.md) |
| Human in the loop           | Required approval on every call to the tools that change the cluster | [Human in the loop](../../features/agents/human-in-the-loop.md)                                                    |

### Clean up

1.  Delete the agent. The `kagent-tool-server` is part of your installation, so leave it in place.

    ```bash
    kubectl delete agent k8s-sre -n kagent
    ```
2. If you approved a scale during the tutorial, scale the `kagent-ui` deployment back to the replica count that it had before.

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Human in the loop</strong></td><td>Read how tool approval works.</td><td><a href="../../features/agents/human-in-the-loop.md">human-in-the-loop.md</a></td></tr><tr><td><strong>Tools ecosystem</strong></td><td>See every tool that the built-in server offers.</td><td><a href="../../reference/tools-ecosystem.md">tools-ecosystem.md</a></td></tr><tr><td><strong>Build a scheduled agent</strong></td><td>Have an agent report on the cluster every night.</td><td><a href="build-a-scheduled-agent.md">build-a-scheduled-agent.md</a></td></tr></tbody></table>

[Build a personal AI assistant](build-a-personal-ai-assistant.md)[Build a sandbox coding agent](build-a-sandbox-coding-agent.md)
