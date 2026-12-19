# Build a scheduled agent

## Build a scheduled agent

Build an agent that writes a cluster health report every day, without being asked.

## Build a scheduled agent

Build an agent that writes a cluster health report every day, without being asked.

### About this tutorial

Build an agent that works on a timer. Every day, it reads the cluster, writes a short health report, and leaves the report in a conversation for you to read. Nobody has to ask.

The agent gets only tools that read, because nobody watches it while it runs. A schedule starts a new Session with the agent each time it fires. For how schedules work, see [Scheduled runs](../../features/scheduled-runs.md).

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

<figure><img src="../../../.gitbook/assets/kagent ui scheduled agent.gif" alt="The kagent UI creating an agent named cluster-reporter and a daily schedule that runs it"><figcaption><p>Figure: Creating the cluster-reporter agent and its daily schedule, sped up</p></figcaption></figure>

1. In the sidebar, click **Agents**, and then click **New Agent**.
2. In the **Name** field, enter `cluster-reporter`. Leave the **Namespace** as `kagent`, and leave **Shared harness** set to `kagent-default`.
3.  In the **Template** section, select **Inline**, and fill in the template.

    | Field                   | Value                                  |
    | ----------------------- | -------------------------------------- |
    | **Model configuration** | `kagent/default-model-config`          |
    | **Description**         | `Writes a short cluster health report` |
4.  In the **System prompt** field, enter the following prompt.

    ```
    You write a short health report for a Kubernetes cluster.
    List pods that are not Running or Ready, and recent Warning events.
    Keep the report under ten lines. If everything is healthy, say so in one line.
    ```
5. Under **Tools from MCP servers**, click **Add an MCP server**, and choose `kagent/kagent-tool-server`. From the tool list beside it, choose `k8s_get_resources` and `k8s_get_events`. An agent that runs unattended gets only tools that read.
6. Click **Create agent**, and then click **Refresh** until the agent is **Ready**.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository.

<details open>

<summary>The cluster-reporter agent</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: Agent
metadata:
  name: cluster-reporter
  namespace: kagent
spec:
  harnessRef:
    name: kagent-default
  template:
    inline:
      description: Writes a short cluster health report
      modelConfig:
        name: default-model-config
      systemPrompt: |-
        You write a short health report for a Kubernetes cluster.
        List pods that are not Running or Ready, and recent Warning events.
        Keep the report under ten lines. If everything is healthy, say so in one line.
      tools:
        - mcp:
            server:
              kind: RemoteMCPServer
              name: kagent-tool-server
            tools:
              - k8s_get_resources
              - k8s_get_events
EOF
```

</details>

Then talk to the agent with the kagent CLI.

1.  Wait for the agent to report `Ready`.

    ```bash
    kubectl wait agent/cluster-reporter -n kagent --for=condition=Ready --timeout=5m
    ```
2.  Create a Session against the agent, and save its ID. The command uses <a href="https://jqlang.org/download/" target="_blank">`jq`</a> to read the ID out of the JSON output.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent cluster-reporter -o json | jq -r '.session.id')
    ```
3.  Send a message to the Session.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "Write the cluster health report."
    ```

    The agent writes the same report that each scheduled run leaves. The wording of the reply depends on the model.
{% endtab %}
{% endtabs %}

### Schedule it

{% tabs %}
{% tab title="kagent UI" %}
1. In the sidebar, click **Schedules**, and then click **New Schedule**.
2. From the **Agent** list, choose `kagent/cluster-reporter`.
3. In the **Name** field, enter `nightly-health-report`.
4. Leave **Repeat** set to **Daily**, and set **At time** and **Time zone** to when you want the report.
5. In the **Prompt** field, enter `Write the health report for all namespaces.`
6. Leave **Enable Schedule** on, and click **Create schedule**.
{% endtab %}

{% tab title="YAML" %}
A schedule is not a Kubernetes resource, so it has no YAML. Create it through the kagent API with <a href="https://github.com/fullstorydev/grpcurl" target="_blank">grpcurl</a>. `kagent install` turns on the gRPC reflection that grpcurl relies on.

1.  Port-forward the controller’s gRPC port, and leave the command running in a second terminal.

    ```bash
    kubectl port-forward -n kagent svc/kagent-controller 8083:8083
    ```
2.  Create the schedule, and save its ID. The `schedule` field takes cron syntax, so `0 22 * * *` runs every day at 22:00 in the `time_zone` that you set.

    ```bash
    export SCHEDULE_ID=$(grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/CreateScheduledRun <<EOF | jq -r '.scheduledRun.id'
    {
      "agent": {"namespace": "kagent", "name": "cluster-reporter"},
      "request_id": "nightly-health-report-1",
      "config": {
        "name": "nightly-health-report",
        "schedule": "0 22 * * *",
        "time_zone": "America/Toronto",
        "prompt": "Write the health report for all namespaces.",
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
      "request_id": "nightly-health-report-first-run"
    }
    EOF
    ```

    Each run starts a new Session with the agent, which holds the agent’s reply. The **Schedules** page of the kagent UI lists the schedule, with each run in its **Execution history**.
{% endtab %}
{% endtabs %}

### Read the reports

{% tabs %}
{% tab title="kagent UI" %}
The page of the schedule shows the next execution and an **Execution history** table. To get the first report without waiting, click **Run**. Each row of the table links to the conversation of that run, which holds the report.
{% endtab %}

{% tab title="YAML" %}
Each run starts a new Session with the agent, which holds the report. To read the reports, open the schedule on the **Schedules** page of the kagent UI. Each row of its **Execution history** table links to the conversation of that run.
{% endtab %}
{% endtabs %}

### Verify the agent

1.  Check that the agent is ready.

    ```bash
    kubectl get agent cluster-reporter -n kagent
    ```

    Example output:

    ```console
    NAME               READY   AGE
    cluster-reporter   True    5m
    ```
2. In the kagent UI, click **Schedules**, and open `nightly-health-report`. The page shows the next execution time. After you click **Run**, or after the first scheduled time, the **Execution history** lists the run.
3. Click the run’s conversation link, and check that it holds a report of ten lines or fewer.

### What you built

An agent that writes a cluster health report every day without being asked. Along the way, you used these features:

| Feature                     | What you did                                                        | Read more                                                                                                          |
| --------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Scheduled runs              | Ran the agent every day with a fixed prompt                         | [Scheduled runs](../../features/scheduled-runs.md)                                                                 |
| MCP tools                   | Bound only the read-only tools of the built-in `kagent-tool-server` | [About tools](../../features/skills-and-mcp/about-tools.md), [Tools ecosystem](../../reference/tools-ecosystem.md) |
| Agents and inline templates | Gave the agent its report format in its system prompt               | [System prompts](../../features/agents/system-prompts.md)                                                          |

### Clean up

1. In the kagent UI, click **Schedules**, and delete `nightly-health-report`. If you created it with grpcurl, see [Scheduled runs](../../features/scheduled-runs.md) for the `DeleteScheduledRun` call.
2.  Delete the agent.

    ```bash
    kubectl delete agent cluster-reporter -n kagent
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Scheduled runs</strong></td><td>Read how schedules work and how to manage one with the API.</td><td><a href="../../features/scheduled-runs.md">scheduled-runs.md</a></td></tr><tr><td><strong>Build a K8s SRE</strong></td><td>Build an agent that investigates the cluster with you.</td><td><a href="build-a-k8s-sre.md">build-a-k8s-sre.md</a></td></tr></tbody></table>

[Build a sandbox coding agent](build-a-sandbox-coding-agent.md)[Build a CVE agent](build-a-cve-agent.md)
