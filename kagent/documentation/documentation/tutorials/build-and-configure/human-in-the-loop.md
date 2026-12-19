# Human in the loop

## Human in the loop

Make an agent stop and ask for your approval before it runs a tool, in the kagent UI.

## Human in the loop

Make an agent stop and ask for your approval before it runs a tool, in the kagent UI.

### About this tutorial

Some agents only answer questions. Others call tools that change something, cost money, or read sensitive data. For those, you can put a person in the loop: the agent stops before it runs the tool, shows you what it wants to do, and continues only after you approve.

In this tutorial, you turn on approval for the weather tool of the personal assistant, and then approve a call in the chat. The weather tool is harmless, which makes it a safe one to practice on. For how a pause works, see [Human in the loop](../../features/agents/human-in-the-loop.md).

**Time:** about 5 minutes.

### Before you begin

1. Complete [Build your first agent](../../../get-started/build-your-first-agent.md) and [Add an MCP server](../add-tools-and-skills/add-an-mcp-server.md), so that the `personal-assistant` agent has the weather tool.

### Require approval for a tool

Follow each step in the kagent UI, or apply the same resources as YAML from the command line. The tab that you pick applies to every step on the page.

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then turn on approval for the weather tools.

<figure><img src="../../../.gitbook/assets/kagent ui require approval.gif" alt="The kagent UI editing the personal-assistant agent and selecting Require approval on its weather tools"><figcaption><p>Figure: Turning on approval for the agent's weather tools, sped up</p></figcaption></figure>

1. In the sidebar, click **Agents**. In the row of the `personal-assistant` agent, click the edit icon.
2.  Under **Tools from MCP servers**, find the row of the `kagent/weather` server, and select **Require approval**.

    Approval belongs to the row, not to one tool. It covers every tool that the row lists, or every tool on the server when the list is left on **All tools**.
3. Click **Save agent**, and wait until the agent returns to **Ready**.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository. Approval is the `requireApproval` field of a tool binding.

<details open>

<summary>The personal-assistant agent, with approval on its weather tools</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: Agent
metadata:
  name: personal-assistant
  namespace: kagent
spec:
  harnessRef:
    name: kagent-default
  template:
    inline:
      description: My personal assistant
      modelConfig:
        name: default-model-config
      systemPrompt: |-
        You are my personal assistant. Be friendly and concise. Help me plan my day, draft messages, and answer questions.
      tools:
        - mcp:
            requireApproval: true
            server:
              kind: RemoteMCPServer
              name: weather
EOF
```

</details>
{% endtab %}
{% endtabs %}

### Approve a tool call

{% tabs %}
{% tab title="kagent UI" %}
1. Click the agent name to open its chat page, and start a **New chat**.
2. Ask something that needs the tool, such as `What is the weather in Toronto right now?`
3.  The agent stops, and the chat shows that the agent is asking permission to run a tool, with the name of the tool. Click **Approve** to let the call run. The agent then finishes its answer.

    To refuse instead, click **Reject**. You can type a reason, and then click **Send rejection**. The agent receives the reason and carries on without the tool.
{% endtab %}

{% tab title="YAML" %}
You approve or reject a call in the chat of the kagent UI. Follow the steps in the kagent UI tab. To answer a pause from a client of your own instead, see <a href="../../features/agents/human-in-the-loop.md#implement-a-client-that-supports-human-approval" target="_blank">Implement a client that supports human approval</a>.
{% endtab %}
{% endtabs %}

### Mix free tools and approved tools

One server can supply both kinds.

{% tabs %}
{% tab title="kagent UI" %}
Add the server twice: once with the tools that the agent can use freely, and once with the tools that need approval, with **Require approval** selected on the second row. <a href="../use-cases/build-a-k8s-sre.md" target="_blank">Build a K8s SRE</a> does this with the Kubernetes tools.
{% endtab %}

{% tab title="YAML" %}
List the server twice in `tools`: once with the tools that the agent can use freely, and once with the tools that need approval, with `requireApproval: true` on the second binding. <a href="../use-cases/build-a-k8s-sre.md" target="_blank">Build a K8s SRE</a> does this with the Kubernetes tools.
{% endtab %}
{% endtabs %}

Agents on the `codex` and `claude` harnesses accept each server only once, so approval there covers the whole server.

### Verify that the agent asks first

1.  Check that the agent is ready after the change.

    ```bash
    kubectl get agent personal-assistant -n kagent
    ```

    Example output:

    ```console
    NAME                READY   AGE
    personal-assistant  True    2m
    ```
2.  Check that the weather tool binding requires approval.

    ```bash
    kubectl get agent personal-assistant -n kagent -o jsonpath='{.spec.template.inline.tools[0].mcp.requireApproval}'
    ```

    Example output:

    ```console
    true
    ```
3. In a **New chat**, ask `What is the weather in Toronto right now?` The agent stops before it calls the tool and waits for you to click **Approve** or **Reject**.

### What you built

An agent that stops for your approval before it runs a tool. Along the way, you used these features:

| Feature       | What you did                                                                   | Read more                                                       |
| ------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| Tool approval | Set `requireApproval` on an MCP tool binding, then approved and rejected calls | [Human in the loop](../../features/agents/human-in-the-loop.md) |
| MCP tools     | Bound the weather server’s tools to the agent                                  | [About tools](../../features/skills-and-mcp/about-tools.md)     |

### Clean up

1. To let the agent call the weather tool freely again, open its edit form, clear **Require approval** on the `kagent/weather` row, and click **Save agent**. From the command line, apply the YAML again without the `requireApproval` line.

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Human in the loop</strong></td><td>Read how pauses work, which harnesses support them, and how to build a client that answers them.</td><td><a href="../../features/agents/human-in-the-loop.md">human-in-the-loop.md</a></td></tr><tr><td><strong>Build a K8s SRE</strong></td><td>Build an agent that asks before it changes the cluster.</td><td><a href="../use-cases/build-a-k8s-sre.md">build-a-k8s-sre.md</a></td></tr></tbody></table>

[Schedule an agent](schedule-an-agent.md)[Your first agent](your-first-agent.md)
