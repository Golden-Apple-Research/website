# Build a personal AI assistant

## Build a personal AI assistant

Build an assistant that knows how you like to work, can check the weather, and sends you a plan for the day every morning.

## Build a personal AI assistant

Build an assistant that knows how you like to work, can check the weather, and sends you a plan for the day every morning.

### About this tutorial

Build an assistant of your own from start to finish in the kagent UI. You give it a personality, a weather tool so that it can do more than talk, and a morning routine that runs without you asking.

By the end, you have one agent, `personal-assistant`, that answers in your style, looks up the weather, and leaves a plan for your day in a conversation every morning. Under the hood, that agent is an inline AgentTemplate (its model, prompt, and tools) paired with the `kagent-default` Harness (where it runs). For how these pieces fit, see [About agents](../../features/agents/about-agents.md) and [Core concepts](../../overview/core-concepts.md).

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

The weather tool is a public server, so your cluster must be able to reach the internet.

### Create the assistant

Build the agent step by step in the kagent UI, or apply the same resources as YAML and talk to the agent with the kagent CLI. The tab that you pick applies to every step on the page.

Start with who the assistant is. Its system prompt is where you describe how it should behave.

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then create the assistant.

<figure><img src="../../../.gitbook/assets/kagent ui build agent.gif" alt="The kagent UI creating an agent named personal-assistant with an inline template, then opening its chat page"><figcaption><p>Figure: Creating the personal assistant, sped up</p></figcaption></figure>

1. In the sidebar, click **Agents**, and then click **New Agent**.
2. In the **Name** field, enter `personal-assistant`. Leave the **Namespace** as `kagent`, and leave **Shared harness** set to `kagent-default`.
3.  In the **Template** section, select **Inline**, and fill in the template.

    | Field                   | Value                                                                                                                |
    | ----------------------- | -------------------------------------------------------------------------------------------------------------------- |
    | **Model configuration** | `kagent/default-model-config`                                                                                        |
    | **Description**         | `My personal assistant`                                                                                              |
    | **System prompt**       | `You are my personal assistant. Be friendly and concise. Help me plan my day, draft messages, and answer questions.` |

    Make the prompt your own. Tell the assistant what you do, how long its answers should be, and anything that it should always or never do.
4. Click **Create agent**, and then click **Refresh** until the status changes from **Preparing** to **Ready**.
5. Click the agent name to open its chat page, and say hello. Ask it to draft a message or to plan a task.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources, apart from the schedule. Apply the same resources from the command line instead, for example to keep them in a Git repository.

From the command line, you create the assistant and give it the weather tool in one go: apply the weather MCP server, and then the agent that uses it.

<details open>

<summary>The weather MCP server</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: RemoteMCPServer
metadata:
  name: weather
  namespace: kagent
spec:
  description: Current weather for a pair of GPS coordinates
  protocol: STREAMABLE_HTTP
  url: https://mcp-weather-1cyg.onrender.com/mcp
  # The server can take close to a minute to answer after it has been idle.
  timeout: 60s
  terminateOnClose: true
EOF
```

</details>

<details open>

<summary>The personal-assistant agent, with the weather tool</summary>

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
            server:
              kind: RemoteMCPServer
              name: weather
EOF
```

</details>
{% endtab %}
{% endtabs %}

### Give it the weather

An assistant that can only talk cannot tell you whether to take an umbrella. Tools come from Model Context Protocol (MCP) servers, so register a weather server, and then hand its tool to the assistant.

{% hint style="info" %}
The weather server is a public demonstration server that the kagent project does not run. It can change or go away. When it has been idle, its first answer can take close to a minute, so these steps give it a 60-second connection timeout.
{% endhint %}

{% tabs %}
{% tab title="kagent UI" %}
<figure><img src="../../../.gitbook/assets/kagent ui add mcp server.gif" alt="The kagent UI registering an MCP server named weather, expanding it to show the get_weather tool, then adding the server to the personal-assistant agent"><figcaption><p>Figure: Registering the weather server and adding it to the assistant, sped up</p></figcaption></figure>

1. In the sidebar, click **MCP Servers**, and then click **New Server**.
2.  Fill in the form, and then click **Create server**.

    | Field                  | Value                               |
    | ---------------------- | ----------------------------------- |
    | **Name**               | `weather`                           |
    | **Server URL**         | `mcp-weather-1cyg.onrender.com/mcp` |
    | **TLS**                | **HTTPS**                           |
    | **Connection timeout** | `60s`                               |
3. Click **Refresh** until the `weather` server shows `1` in the **Tools** column. Expand the row to see the tool, `get_weather`.
4. In the sidebar, click **Agents**. In the row of the `personal-assistant` agent, click the edit icon.
5. Under **Tools from MCP servers**, click **Add an MCP server**, and choose `kagent/weather`.
6. Click **Save agent**, and wait until the agent returns to **Ready**.
7. Open a **New chat** with the assistant, and ask `What is the weather in Toronto right now?`
{% endtab %}

{% tab title="YAML" %}
The YAML in the previous step already registered the weather server and gave its tool to the agent.

Talk to the agent from the command line, and ask about the weather.

1.  Wait for the agent to report `Ready`.

    ```bash
    kubectl wait agent/personal-assistant -n kagent --for=condition=Ready --timeout=5m
    ```
2.  Create a Session against the agent, and save its ID. The command uses <a href="https://jqlang.org/download/" target="_blank">`jq`</a> to read the ID out of the JSON output.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent personal-assistant -o json | jq -r '.session.id')
    ```
3.  Send a message to the Session.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "What is the weather in Toronto today?"
    ```

    The agent calls the weather tool and answers in its own voice. The wording of the reply depends on the model.
{% endtab %}
{% endtabs %}

### Give it a morning routine

The assistant now answers when you ask. A schedule makes it start the conversation: every morning, it writes a plan for your day.

{% tabs %}
{% tab title="kagent UI" %}
<figure><img src="../../../.gitbook/assets/kagent ui schedule.gif" alt="The kagent UI creating a daily schedule named morning-brief for the personal-assistant agent"><figcaption><p>Figure: Creating the morning schedule, sped up</p></figcaption></figure>

1. In the sidebar, click **Schedules**, and then click **New Schedule**.
2. From the **Agent** list, choose `kagent/personal-assistant`, and enter `morning-brief` in the **Name** field.
3. Set **Time zone** to your own, leave **Repeat** set to **Daily**, and set **At time** to when you start your day.
4.  In the **Prompt** field, enter what you want every morning, such as the following.

    ```
    Give me a short plan for today: three priorities and one reminder to take a break. Include the weather in Toronto.
    ```
5. Leave **Enable Schedule** on, and click **Create schedule**.
6. To see a brief now, click **Run** on the page of the schedule. Each run appears in the **Execution history** table, with a link to its conversation.
{% endtab %}

{% tab title="YAML" %}
A schedule is not a Kubernetes resource, so it has no YAML. Create it through the kagent API with <a href="https://github.com/fullstorydev/grpcurl" target="_blank">grpcurl</a>. `kagent install` turns on the gRPC reflection that grpcurl relies on.

1.  Port-forward the controller’s gRPC port, and leave the command running in a second terminal.

    ```bash
    kubectl port-forward -n kagent svc/kagent-controller 8083:8083
    ```
2.  Create the schedule, and save its ID. The `schedule` field takes cron syntax, so `0 8 * * *` runs every day at 8:00 in the `time_zone` that you set.

    ```bash
    export SCHEDULE_ID=$(grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/CreateScheduledRun <<EOF | jq -r '.scheduledRun.id'
    {
      "agent": {"namespace": "kagent", "name": "personal-assistant"},
      "request_id": "morning-brief-1",
      "config": {
        "name": "morning-brief",
        "schedule": "0 8 * * *",
        "time_zone": "America/Toronto",
        "prompt": "Give me a short plan for today: three priorities and one reminder to take a break. Include the weather in Toronto.",
        "execution_timeout": "900s"
      }
    }
    EOF
    )
    echo $SCHEDULE_ID
    ```
3.  Run the schedule once now instead of waiting for the first run.

    ```bash
    grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/TriggerScheduledRun <<EOF
    {
      "scheduled_run_id": "$SCHEDULE_ID",
      "request_id": "morning-brief-first-run"
    }
    EOF
    ```

    Each run starts a new Session with the agent, which holds the agent’s reply. The **Schedules** page of the kagent UI lists the schedule, with each run in its **Execution history**.
{% endtab %}
{% endtabs %}

### Verify the assistant

1.  Check that the agent is ready.

    ```bash
    kubectl get agent personal-assistant -n kagent
    ```

    Example output:

    ```console
    NAME                 READY   AGE
    personal-assistant   True    5m
    ```
2.  Check that kagent accepted the weather server.

    ```bash
    kubectl get remotemcpserver weather -n kagent
    ```

    The `ACCEPTED` column shows `True`.
3. In the kagent UI, click **Schedules**, open `morning-brief`, and check that the **Execution history** lists the run that you started, with a link to its conversation.

### What you built

One agent with a prompt, a tool, and a schedule. Along the way, you used these features:

| Feature                     | What you did                                                    | Read more                                                                                                        |
| --------------------------- | --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Agents and inline templates | Gave the agent its model and personality in one form            | [About agents](../../features/agents/about-agents.md), [System prompts](../../features/agents/system-prompts.md) |
| MCP tools                   | Registered a remote MCP server and handed its tool to the agent | [About tools](../../features/skills-and-mcp/about-tools.md)                                                      |
| Scheduled runs              | Had the agent start a conversation every morning                | [Scheduled runs](../../features/scheduled-runs.md)                                                               |

To take the assistant further:

| Idea                              | How                                                                                                                                                                                           |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Give it more tools                | Register another MCP server, as in [Add an MCP server](../add-tools-and-skills/add-an-mcp-server.md), and add it to the assistant.                                                            |
| Make it ask before it acts        | Turn on approval for a tool, as in [Human in the loop](../build-and-configure/human-in-the-loop.md).                                                                                          |
| Share its voice with other agents | Keep its tone and rules in a [prompt library](../build-and-configure/create-a-prompt-library.md).                                                                                             |
| Run it on another model           | Add a model configuration, and choose it in the assistant’s edit form, as in [Run the agent on another model](../../../get-started/build-your-first-agent.md#run-the-agent-on-another-model). |

### Clean up

Delete what this tutorial created.

1. In the kagent UI, click **Schedules**, and delete `morning-brief`. If you created it with grpcurl, see [Scheduled runs](../../features/scheduled-runs.md) for the `DeleteScheduledRun` call.
2.  Delete the agent and the weather server.

    ```bash
    kubectl delete agent personal-assistant -n kagent
    kubectl delete remotemcpserver weather -n kagent
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Build a K8s SRE</strong></td><td>Build an agent that investigates your cluster and asks before it acts.</td><td><a href="build-a-k8s-sre.md">build-a-k8s-sre.md</a></td></tr><tr><td><strong>Build a CVE agent</strong></td><td>Build an agent that reports the newest exploited vulnerabilities.</td><td><a href="build-a-cve-agent.md">build-a-cve-agent.md</a></td></tr><tr><td><strong>Tutorials</strong></td><td>See every use case and single-task tutorial.</td><td><a href="../">..</a></td></tr></tbody></table>

[Build a K8s SRE](build-a-k8s-sre.md)
