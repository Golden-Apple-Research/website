# Schedule an agent

## Schedule an agent

Create a schedule in the kagent UI that runs your agent automatically with a prompt that you choose.

## Schedule an agent

Create a schedule in the kagent UI that runs your agent automatically with a prompt that you choose.

### About this tutorial

A schedule runs an agent automatically, at times that you choose, with a prompt that you write. Each run starts a new conversation with the agent. In this tutorial, you schedule the personal assistant to write a plan for your day every morning. A schedule is not a Kubernetes resource. kagent keeps it in its database. For how schedules work, see [Scheduled runs](../../features/scheduled-runs.md).

**Time:** about 5 minutes.

### Before you begin

1. Complete [Build your first agent](../../../get-started/build-your-first-agent.md), so that the `personal-assistant` agent exists.

### Create the schedule

Create and manage the schedule in the kagent UI, or with the kagent API. The tab that you pick applies to every step on the page.

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then create the schedule.

<figure><img src="../../../.gitbook/assets/kagent ui schedule.gif" alt="The kagent UI creating a daily schedule named morning-brief for the personal-assistant agent"><figcaption><p>Figure: Creating a daily schedule for the agent, sped up</p></figcaption></figure>

1. In the sidebar, click **Schedules**, and then click **New Schedule**.
2. From the **Agent** list, choose `kagent/personal-assistant`.
3. In the **Name** field, enter `morning-brief`.
4.  Set when the schedule runs.

    | Field         | Value                                                                                                        |
    | ------------- | ------------------------------------------------------------------------------------------------------------ |
    | **Time zone** | `UTC`, or your own time zone. The schedule follows daylight-saving changes in the time zone that you choose. |
    | **Repeat**    | **Daily**. The other choices are every few minutes, hourly, weekly, monthly, and a custom schedule.          |
    | **At time**   | `09:00`                                                                                                      |
5. In the **Prompt** field, enter the message that each run sends to the agent, such as `Give me a short plan for today: three priorities and one reminder to take a break.`
6. Leave **Enable Schedule** on, and click **Create schedule**.

The page of the schedule shows its status, the next execution in your local time, and an **Execution history** table that fills in as the schedule runs.
{% endtab %}

{% tab title="API" %}
A schedule is not a Kubernetes resource, so it has no YAML. To create one without the UI, use the API, as described in <a href="../../features/scheduled-runs.md#manage-schedules-with-the-api" target="_blank">Scheduled runs</a>.
{% endtab %}
{% endtabs %}

### Run, pause, or change the schedule

{% tabs %}
{% tab title="kagent UI" %}
Use the buttons at the top of the page of the schedule.

| Button    | Action                                                        |
| --------- | ------------------------------------------------------------- |
| **Run**   | Start a run now, without waiting for the next scheduled time. |
| **Pause** | Stop future runs until you resume the schedule.               |
| **Edit**  | Change the agent, the times, or the prompt.                   |

Each row of the **Execution history** table links to the conversation of that run.
{% endtab %}

{% tab title="API" %}
The API has a call for each action: `TriggerScheduledRun` starts a run now, and `UpdateScheduledRun` pauses, resumes, or changes the schedule. `GetScheduledRunExecution` returns the Session that a run created. For examples, see <a href="../../features/scheduled-runs.md#manage-schedules-with-the-api" target="_blank">Manage schedules with the API</a>.
{% endtab %}
{% endtabs %}

### Verify the schedule

1. In the kagent UI, click **Schedules**, and open `morning-brief`. The page shows the schedule as enabled, with its next execution in your local time.
2. Click **Run** to start a run now.
3. Check that the **Execution history** table lists the run, and click its link to read the plan that the agent wrote.

### What you built

A schedule that starts a conversation with the personal assistant every morning. Along the way, you used these features:

| Feature        | What you did                                                                 | Read more                                          |
| -------------- | ---------------------------------------------------------------------------- | -------------------------------------------------- |
| Scheduled runs | Created a daily schedule with a time zone and a prompt, and ran it on demand | [Scheduled runs](../../features/scheduled-runs.md) |

### Clean up

1.  Delete the schedule. In the kagent UI, click **Schedules**, and delete `morning-brief`. With the API, call `DeleteScheduledRun`, as described in [Scheduled runs](../../features/scheduled-runs.md#manage-schedules-with-the-api).

    To keep the schedule but stop its runs, click **Pause** on its page instead.

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Scheduled runs</strong></td><td>Read how schedules work and how to manage one with the API.</td><td><a href="../../features/scheduled-runs.md">scheduled-runs.md</a></td></tr><tr><td><strong>Your first agent</strong></td><td>Build an agent from YAML and the CLI.</td><td><a href="your-first-agent.md">your-first-agent.md</a></td></tr></tbody></table>

[Create a prompt library](create-a-prompt-library.md)[Human in the loop](human-in-the-loop.md)
