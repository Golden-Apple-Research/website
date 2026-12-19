# Scheduled runs

Verified : Automated tests passed for: Code examples: The code examples on this page were checked against their schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Run an agent on a cron schedule that sends a fixed prompt to a new Session for each execution.

A schedule sends a fixed prompt to an Agent**Agent**A Kubernetes custom resource that pairs one AgentTemplate with one Harness. Each side takes either an inline spec or a reference to an existing resource, and the controller compiles the pair into a revision.[Learn more](../overview/core-concepts.md#agent) on a cron schedule. Each execution of the schedule starts a new Session**Session**A running conversation with one Agent. Unlike the resources it is built from, a Session is not a Kubernetes resource: kagent's gRPC API creates it and its PostgreSQL database tracks it.[Learn more](../overview/core-concepts.md#session). You can open that Session afterward and send more messages to the agent. You can also start an execution immediately, outside the schedule.

kagent stores schedules in its database, not as Kubernetes resources. You manage schedules in the kagent UI or through the `kagent.api.v1.ScheduledRunService` gRPC API. The `kagent` CLI does not manage schedules.

## Before you begin

1. [Install kagent](../install-kagent/). If you call the `ScheduledRunService` API with grpcurl rather than the UI, note the following. grpcurl uses gRPC server reflection to discover the controller’s methods without a local copy of kagent’s protocol buffer definitions. `kagent install` turns reflection on. A Helm installation must set `config.server.grpcReflection=true`. Reflection requires the same authentication as the other gRPC calls. In the default `insecure` [authentication mode](../operations/substrate-runtime/identity.md#controller-authentication-modes), grpcurl needs no credentials. When authentication is on, pass credentials on every grpcurl command, even one that only lists services, such as `-H "authorization: Bearer <token>"`.
2. Create an Agent that answers a prompt, such as the one in [Your first agent](../tutorials/build-and-configure/your-first-agent.md).

## Create a schedule in the UI

The kagent UI builds the cron expression from a form, so the UI is the simplest way to create a schedule.

1. [Open the kagent UI](ui/launch-the-ui.md).
2. In the navigation, click **Schedules**, and then click **New schedule**. If the agent has no schedules yet, you can also click **New schedule** on the **Schedules** tab of the agent’s page.
   * In the **Agent** list, select the agent to run.
   * Optional: In **Schedule name**, enter a name of up to 200 characters.
   * In **Time zone**, enter or select an Internet Assigned Numbers Authority (IANA) time zone name, such as `America/New_York`. The field starts as `UTC`.
   * In **Repeat**, select how often the agent runs. Each option shows its own fields.
     * **Every few minutes** asks for an interval of 1, 5, 10, 15, 20, or 30 minutes.
     * **Hourly** asks for the minute past the hour.
     * **Daily** asks for the time.
     * **Weekly** asks for the days and the time.
     * **Monthly** asks for the day of the month and the time.
     * **Custom (advanced)** asks for a cron expression with five fields.
   * In **Prompt**, enter the message that the agent receives on each execution.
   * Optional: In **Execution timeout**, change the limit for each execution, in seconds. The default is 900 seconds.
   * To create the schedule in a paused state, turn off **Enabled**.
3. Click **Create**. The UI opens the page for the new schedule.

The **Schedules** page lists the schedule with its status and its next execution time, in your browser’s local time zone.

## Manage a schedule in the UI

The page for one schedule contains its controls and execution history. To open the page, click the schedule’s name on the **Schedules** page or on the **Schedules** card of the agent’s **Agent Details** page.

* **Run** starts an execution immediately. A manual execution does not change the next scheduled execution. **Run** also works on a paused schedule.
* **Pause** stops future scheduled executions. **Resume** starts them again.
* **Edit** changes the schedule’s configuration.
* **Delete schedule**, in the **Danger zone** section, stops future executions. Executions that kagent already accepted continue to the end. The execution history and the Sessions remain.

The **Execution history** table shows the trigger, state, and failure reason of each execution. To open the Session that an execution started, click **Open conversation**.

## Manage schedules with the API

The `ScheduledRunService` API exposes the same operations as the UI, so a script or a continuous integration (CI) job can manage schedules. The examples in this section use <a href="https://github.com/fullstorydev/grpcurl" target="_blank">grpcurl</a> to call the API, and they target an Agent named `my-first-agent` in the `kagent` namespace. Requests use snake\_case field names, and responses use camelCase field names, such as `time_zone` and `timeZone`.

1.  Port-forward the controller’s gRPC port. The Service name assumes that your Helm release is named `kagent`.

    ```bash
    kubectl port-forward -n kagent svc/kagent-controller 8083:8083
    ```
2.  Create a schedule. The required `request_id` field, from 1 to 128 characters, makes the call safe to retry. A second call with the same `request_id` and the same inputs returns the existing schedule. A second call with the same `request_id` and different inputs returns `AlreadyExists`.

    ```bash
    grpcurl -plaintext -d '{
      "agent": {"namespace": "kagent", "name": "my-first-agent"},
      "request_id": "weekday-check-1",
      "config": {
        "name": "Weekday cluster check",
        "schedule": "0 9 * * 1-5",
        "time_zone": "America/New_York",
        "prompt": "Summarize any pods that are not Running in the kagent namespace.",
        "execution_timeout": "900s"
      }
    }' localhost:8083 kagent.api.v1.ScheduledRunService/CreateScheduledRun
    ```

    Example output:

    ```json
    {
      "scheduledRun": {
        "id": "1df2a30a-9030-4674-9841-620ab6bc22ca",
        "creator": "admin@kagent.dev",
        "config": {
          "name": "Weekday cluster check",
          "schedule": "0 9 * * 1-5",
          "timeZone": "America/New_York",
          "prompt": "Summarize any pods that are not Running in the kagent namespace.",
          "executionTimeout": "900s"
        },
        "etag": "a711c6b3-4721-4fa9-b6a7-2b85e87ea84d",
        "nextExecutionTime": "2026-11-04T14:00:00Z",
        ...
      }
    }
    ```
3.  Save the `id` and the `etag` values from the `CreateScheduledRun` response as environment variables. The trigger, pause, and delete calls take the `id`. The pause call also takes the `etag`.

    ```bash
    export SCHEDULE_ID=<id>
    export ETAG=<etag>
    ```
4.  Start an execution immediately. A repeated call with the same `request_id` returns the same execution.

    ```bash
    grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/TriggerScheduledRun <<EOF
    {
      "scheduled_run_id": "$SCHEDULE_ID",
      "request_id": "manual-run-1"
    }
    EOF
    ```

    Example output:

    ```json
    {
      "execution": {
        "id": "01a1a3b6-ac2f-711e-a6ca-0c726aeabb9b",
        "scheduledRunId": "1df2a30a-9030-4674-9841-620ab6bc22ca",
        "manualRequestId": "manual-run-1",
        "state": "SCHEDULED_RUN_EXECUTION_STATE_PENDING",
        ...
      }
    }
    ```
5.  Save the `execution.id` value from the `TriggerScheduledRun` response as an environment variable.

    ```bash
    export EXECUTION_ID=<execution_id>
    ```
6.  Check the execution.

    ```bash
    grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/GetScheduledRunExecution <<EOF
    {
      "execution_id": "$EXECUTION_ID"
    }
    EOF
    ```

    Example output:

    ```json
    {
      "execution": {
        "id": "01a1a3b6-ac2f-711e-a6ca-0c726aeabb9b",
        "scheduledRunId": "1df2a30a-9030-4674-9841-620ab6bc22ca",
        "manualRequestId": "manual-run-1",
        "sessionId": "01a1a3b6-ad45-788f-bb9c-57b4471a6d6c",
        "state": "SCHEDULED_RUN_EXECUTION_STATE_SUCCEEDED",
        "taskId": "01a1a3b6-af28-7365-ad33-2de74e9e7dc8",
        ...
      }
    }
    ```

    The `sessionId` is the Session that the execution created. To list the executions of a schedule, call `ListScheduledRunExecutions` with the `scheduled_run_id`. The call returns up to 50 executions per page by default. To get the next page, pass the `page_token` from the response.
7.  Pause the schedule. `UpdateScheduledRun` replaces the whole configuration. Send every field that you want to keep, not only the changed field. A field that you leave out returns to its default, so a missing `time_zone` becomes UTC. The `etag` is required and must match the schedule’s current `etag`. If the `etag` is stale, the call returns `Aborted`. Call `GetScheduledRun` for the current `etag`, and then retry.

    ```bash
    grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/UpdateScheduledRun <<EOF
    {
      "scheduled_run_id": "$SCHEDULE_ID",
      "etag": "$ETAG",
      "config": {
        "name": "Weekday cluster check",
        "schedule": "0 9 * * 1-5",
        "time_zone": "America/New_York",
        "prompt": "Summarize any pods that are not Running in the kagent namespace.",
        "execution_timeout": "900s",
        "paused": true
      }
    }
    EOF
    ```

    The response omits `nextExecutionTime` while the schedule is paused. To resume the schedule, set `ETAG` to the `etag` value from the `UpdateScheduledRun` response. Then send the same request with `"paused": false`.
8.  Delete the schedule.

    ```bash
    grpcurl -plaintext -d @ localhost:8083 kagent.api.v1.ScheduledRunService/DeleteScheduledRun <<EOF
    {
      "scheduled_run_id": "$SCHEDULE_ID"
    }
    EOF
    ```

    The response sets `deletedAt`. `ListScheduledRuns` no longer returns the schedule. `GetScheduledRun` and `ListScheduledRunExecutions` still return the schedule and its history. A `TriggerScheduledRun` call with a new `request_id` returns `FailedPrecondition`.

## Schedule configuration

The `ScheduledRunConfig` message contains the settings that you can change after you create a schedule. The UI form sets the same fields, and kagent applies the same rules to both. You cannot change the Agent after you create the schedule. If the Agent does not exist when you create the schedule, the call returns `FailedPrecondition`. kagent checks the Agent only at create. For an Agent that is deleted later, see [Execution behavior](scheduled-runs.md#execution-behavior).

| API field           | UI field              | Description                                                                                                                                                                                                                                                                                                            |
| ------------------- | --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`              | **Schedule name**     | Optional display name, up to 200 characters.                                                                                                                                                                                                                                                                           |
| `schedule`          | **Repeat**            | A cron expression with exactly five fields: minute, hour, day of month, month, and day of week. kagent rejects macros such as `@daily` and `@every 1h`. The UI builds the expression from the **Repeat** option, except for **Custom (advanced)**.                                                                     |
| `time_zone`         | **Time zone**         | An IANA time zone name, such as `Europe/Berlin`. The default is UTC. kagent rejects the value `Local`, because the result would depend on the controller’s host. Executions follow daylight-saving changes in the time zone.                                                                                           |
| `prompt`            | **Prompt**            | Required. The message that each execution sends to the agent. The prompt must contain text other than whitespace, and it can be up to 32 KiB.                                                                                                                                                                          |
| `paused`            | **Enabled**           | When `paused` is set to `true`, the schedule does not create scheduled executions. A manual trigger still runs. The UI switch is the inverse of `paused`, so turning off **Enabled** pauses the schedule.                                                                                                              |
| `execution_timeout` | **Execution timeout** | The time limit for each execution. The API takes a protobuf duration such as `"1800s"`, and the UI takes a number of seconds. The default is 900 seconds (15 minutes). The limit counts from the moment that kagent accepts the execution, so it includes queueing and Actor provisioning as well as the agent’s work. |

## Schedule ownership

A schedule belongs to the user who creates it, by the same [creator ownership](../operations/substrate-runtime/identity.md#creator-ownership) rules that apply to Sessions. Only the creator can see, change, trigger, or delete the schedule. A call from any other user returns `NotFound`, not a permission error. The Sessions that a schedule creates belong to the same creator. A [session share](agents/session-sharing.md) never grants access to a schedule.

The creator’s identity does not select credentials for the model or for tool calls. Each execution uses the credentials that are configured on the Agent.

To create schedules from unattended automation, call the API as a Kubernetes ServiceAccount. For how the controller turns a ServiceAccount into a creator, see [Service account callers](../operations/substrate-runtime/identity.md#service-account-callers).

{% hint style="warning" %}
**Creator ownership protects a schedule only when every call reaches the controller through an authenticating boundary.** `config.server.auth.mode` defaults to `insecure`. In this mode, the caller supplies its own identity in the `X-User-Id` header, and a call without that header runs as `admin@kagent.dev`. Any caller can therefore claim to be a schedule’s creator and see, change, trigger, or delete the schedule. In `trusted-proxy` mode, the controller does not verify the token, so a caller that reaches port `8083` directly can also claim any creator. For more information, see [Creator ownership](../operations/substrate-runtime/identity.md#creator-ownership). For the modes themselves, see [Controller authentication modes](../operations/substrate-runtime/identity.md#controller-authentication-modes).
{% endhint %}

## Execution behavior

Each scheduled time or manual trigger creates one execution record. The execution record stores only the prompt that the schedule sent. The Session stores the transcript. A reply that you send later in that Session does not change the execution.

An execution moves through these states.

| State       | Meaning                                                                                                                                                                                                                                                                                                                                    |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `PENDING`   | kagent accepted the execution and is preparing its Session.                                                                                                                                                                                                                                                                                |
| `RUNNING`   | kagent sent the prompt to the agent.                                                                                                                                                                                                                                                                                                       |
| `SUCCEEDED` | The agent’s task completed.                                                                                                                                                                                                                                                                                                                |
| `FAILED`    | The agent’s task ended in a state other than completed, or the Session was deleted before the task finished. The `failure_reason` field states the cause.                                                                                                                                                                                  |
| `TIMED_OUT` | The execution timeout elapsed before the agent’s task ended. The `failure_reason` field is `Execution deadline elapsed`. kagent cancels a running task. A task that waits for [human approval](agents/human-in-the-loop.md) is not cancelled, and stays in the Session. A task that completes after the deadline also ends as `TIMED_OUT`. |

The following rules control when an execution runs and what its record stores.

* **Missed times are skipped.** When kagent cannot accept an execution within 30 seconds of its scheduled time, kagent skips that time and waits for the next one. A controller outage therefore does not produce a burst of executions when the controller returns.
* **Configuration changes apply to future executions.** An execution uses the prompt and the timeout that were current when kagent accepted it.
* **A prompt is sent only once.** If the agent’s runtime does not accept the prompt, kagent does not resend it, because a resend could duplicate the agent’s work.
* **An execution needs the Agent.** If the Agent is deleted after you create the schedule, or has no ready revision, each execution waits in `PENDING` until the timeout, and then ends as `TIMED_OUT`.
* **History outlives its Sessions.** An execution keeps its `session_id` after the Session is deleted. The ID is a historical reference and does not mean that the Session still exists.

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Controller identity</strong></td><td>How the controller resolves the creator that owns a schedule.</td><td><a href="../operations/substrate-runtime/identity.md">identity.md</a></td></tr><tr><td><strong>Human in the loop</strong></td><td>Approval requests during an agent’s task.</td><td><a href="agents/human-in-the-loop.md">human-in-the-loop.md</a></td></tr></tbody></table>

[UI](ui/)
