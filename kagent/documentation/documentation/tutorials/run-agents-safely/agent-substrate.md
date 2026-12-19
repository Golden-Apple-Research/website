# Agent Substrate

## Agent Substrate

Verified : Automated tests passed for: Code examples: The code examples on this page were checked against their schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Watch an agent’s Actor suspend between turns, pin its state with a checkpoint, and fork that checkpoint into a second Session.

## Agent Substrate

Watch an agent’s Actor suspend between turns, pin its state with a checkpoint, and fork that checkpoint into a second Session.

### About this tutorial

[Agent Substrate](../../overview/agent-substrate-architecture.md) runs every agent as an Actor: a sandboxed unit of compute that holds a Worker**Worker**A pre-started, sandboxed pod that hosts at most one Actor at a time. Actors are multiplexed across a pool of Workers over time.[Learn more](../../overview/agent-substrate-architecture.md#workers-and-workerpools) only while a turn is in progress. This example follows one agent through suspend and resume, pins its conversation with a checkpoint, and forks that checkpoint into a second Session. For how a Session maps to an Actor, see [Core concepts](../../overview/core-concepts.md).

The Actor that these steps follow is also the isolation boundary. Every Actor runs in its own gVisor**gVisor**A user-space kernel that isolates a workload from the host kernel by intercepting its system calls. A default kagent installation compiles ActorTemplates to the gvisor sandbox class.[Learn more](../../operations/substrate-runtime/sandboxing.md#sandbox-classes) sandbox rather than sharing one with its neighbors. This isolation allows a model to safely run tools and execute commands. For what the sandbox blocks, see [Sandboxing](../../operations/substrate-runtime/sandboxing.md).

{% hint style="info" %}
**Command line only.** This guide runs entirely from a terminal and has no steps in the kagent UI.
{% endhint %}

**Time:** about 20 minutes.

### Before you begin

Checkpoints have no kagent CLI commands yet, so this example calls `CheckpointService` with grpcurl.

1. <a href="../../install-kagent/" target="_blank">Install kagent</a>. grpcurl uses gRPC server reflection to discover the controller’s methods without a local copy of kagent’s protocol buffer definitions. `kagent install` turns reflection on. A Helm installation must set `config.server.grpcReflection=true`. Reflection requires the same authentication as the other gRPC calls. In the default `insecure` [authentication mode](../../operations/substrate-runtime/identity.md#controller-authentication-modes), grpcurl needs no credentials. When authentication is on, pass credentials on every grpcurl command, even one that only lists services, such as `-H "authorization: Bearer <token>"`.
2.  [Create your first agent](../build-and-configure/your-first-agent.md), then save the Agent’s namespace and name to an environment variable, in the `<namespace>/<name>` form that the A2A `tenant` field takes. To list your Agents, run `kagent agent list`.

    ```bash
    export AGENT=kagent/my-first-agent
    ```
3. Install <a href="https://github.com/fullstorydev/grpcurl" target="_blank">grpcurl</a>.
4.  Port-forward the controller’s gRPC port, and leave the command running.

    ```bash
    kubectl port-forward -n kagent svc/kagent-controller 8083:8083
    ```
5.  Install `kubectl-ate`, the Agent Substrate command line tool.

    ```bash
    curl -fsSL -o kubectl-ate \
      "https://github.com/kagent-dev/substrate/releases/download/v1.1.0/kubectl-ate-$(uname -s | tr '[:upper:]' '[:lower:]')-$(uname -m | sed 's/x86_64/amd64/; s/aarch64/arm64/')"
    chmod +x kubectl-ate
    sudo mv kubectl-ate /usr/local/bin/
    kubectl ate --help
    ```
6.  Create a Session**Session**A running conversation with one Agent. Unlike the resources it is built from, a Session is not a Kubernetes resource: kagent's gRPC API creates it and its PostgreSQL database tracks it.[Learn more](../../overview/core-concepts.md#session) and send it a message. Then save the Session’s ID and the ID of the task that the message produced. A checkpoint pins a completed turn, so the conversation needs at least one.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent my-first-agent -o json | jq -r '.session.id')
    export TASK_ID=$(kagent agent invoke --session $SESSION_ID --task "What is 2+2?" -o json | jq -r '.task.id')
    echo "$SESSION_ID $TASK_ID"
    ```

### Watch the Actor suspend between turns

1.  List the Actors in your namespace’s atespace**Atespace**The isolation boundary that an Actor belongs to, and the first half of its identity. Global-scoped in Agent Substrate, not a Kubernetes namespace.[Learn more](../../overview/agent-substrate-architecture.md#atespaces). A Session’s Actor name is formatted `session-<session-id>`.

    ```bash
    kubectl ate get actors --atespace kagent
    ```

    Between turns, the Actor reports `ACTOR_STATE_SUSPENDED` and does not hold a Worker, so the `ATEOM POD` column reads `<none>` and the `ATEOM IP` column is blank. The `VERSION` column is the Actor record’s revision counter, which increases each time the record is updated. Example output:

    ```console
    ATESPACE   NAME                                      TEMPLATE                                              STATE                   ATEOM POD   ATEOM IP   VERSION   AGE
    kagent     session-0198c3d7-4f2a-7b61-9c3e-5d8f7a2b4e10   kagent/my-first-agent-5f2b3c1a9e8d   ACTOR_STATE_SUSPENDED   <none>                 4         11m
    ```
2.  Send the agent another message, and save the ID of the new task. Nothing in the command acknowledges that the Actor was suspended, because resuming is automatic. The checkpoint that you create later pins the latest turn, so `TASK_ID` must name this task rather than the first one.

    ```bash
    export TASK_ID=$(kagent agent invoke --session $SESSION_ID --task "Summarize this conversation so far." -o json | jq -r '.task.id')
    ```
3.  From a second terminal, list the Actors again while the turn is still running.

    ```bash
    kubectl ate get actors --atespace kagent
    ```

    The same Actor now reports `ACTOR_STATE_RUNNING`, names the Worker pod that it resumed onto, and carries a higher `VERSION`. Example output:

    ```console
    ATESPACE   NAME                                      TEMPLATE                                              STATE                 ATEOM POD                                ATEOM IP      VERSION   AGE
    kagent     session-0198c3d7-4f2a-7b61-9c3e-5d8f7a2b4e10   kagent/my-first-agent-5f2b3c1a9e8d   ACTOR_STATE_RUNNING   kagent/kagent-default-7c9f8b6d54-x2n4p   10.244.1.37   6         12m
    ```

    If the listing already reads `ACTOR_STATE_SUSPENDED`, the turn finished before the command ran. Repeat steps 2 and 3 to catch the Actor mid-turn. A turn is short, and the two transitions on either side of one, `ACTOR_STATE_RESUMING` and `ACTOR_STATE_SUSPENDING`, pass quickly enough that a single listing rarely catches them.
4.  After the turn finishes, list the Actors again.

    ```bash
    kubectl ate get actors --atespace kagent
    ```

    The Actor is back to `ACTOR_STATE_SUSPENDED` and again does not hold a Worker, at a higher `VERSION` than the listing in step 1. The `NAME` and `AGE` columns confirm that this is the same Actor throughout, rather than a new one per turn. Example output:

    ```console
    ATESPACE   NAME                                      TEMPLATE                                              STATE                   ATEOM POD   ATEOM IP   VERSION   AGE
    kagent     session-0198c3d7-4f2a-7b61-9c3e-5d8f7a2b4e10   kagent/my-first-agent-5f2b3c1a9e8d   ACTOR_STATE_SUSPENDED   <none>                 8         13m
    ```
5.  Check the Session while its Actor is suspended.

    ```bash
    kagent agent session list
    ```

    The Session reports `READY`, even though the Actor that runs it does not hold a Worker. Example output:

    ```console
    +--------------------------------------+----------------+-------+----------------------+
    | ID                                   | AGENT          | STATE | CREATED              |
    +--------------------------------------+----------------+-------+----------------------+
    | 0198c3d7-4f2a-7b61-9c3e-5d8f7a2b4e10 | my-first-agent | READY | 2026-08-31T15:02:10Z |
    +--------------------------------------+----------------+-------+----------------------+
    ```

The Session stays `READY` throughout all steps. A suspended agent remains listed and readable because suspension is a property of the Actor underneath the conversation, not of the conversation itself. For the full cycle, see <a href="../../operations/substrate-runtime/suspend-and-resume.md" target="_blank">Suspend and resume</a>.

{% hint style="info" %}
Two objects report state on this page, and each interface names its states differently. `kubectl ate get actors` reports the Actor’s state in full, such as `ACTOR_STATE_SUSPENDED`, because the command prints the Agent Substrate enum name. The kagent CLI trims the prefix from the Session’s state and prints `READY`, and the same value reaches you as `RUNTIME_STATE_READY` in a `grpcurl` response. Checkpoints have no CLI command yet, so the next section calls the API directly and reads the checkpoint’s state in full, as `CHECKPOINT_STATE_READY`.
{% endhint %}

### Pin the conversation with a checkpoint

Each suspend writes a snapshot**Snapshot**The stored state that an Actor suspends to, held in object storage. Resuming restores the Actor from its most recent snapshot, which is what makes suspending idle agents cheap.[Learn more](../../operations/substrate-runtime/suspend-and-resume.md#what-a-snapshot-captures), and Agent Substrate is free to collect that snapshot once a newer one supersedes it. A checkpoint**Checkpoint**A durable pin on the snapshot that a Session most recently suspended to, and a record of how far its transcript had advanced. Not a new state: tagging copies the snapshot so that Agent Substrate does not collect it, and a second Session can be forked from it.[Learn more](../../operations/substrate-runtime/suspend-and-resume.md#checkpoints) pins a snapshot so that you can come back to it.

1.  Create a checkpoint. A checkpoint keeps the conversation through the turn that you name. `expectedHeadTaskId` names the finished turn to pin. When the conversation has advanced past that task, the call fails rather than pinning the wrong turn. `requestId` is a required idempotency key of 1 to 128 characters. Repeating a `requestId` returns the checkpoint that the earlier call created rather than pinning a second one.

    ```bash
    grpcurl -plaintext \
      -d '{"sessionId":"'"$SESSION_ID"'","expectedHeadTaskId":"'"$TASK_ID"'","requestId":"'"$(uuidgen)"'"}' \
      localhost:8083 kagent.api.v1.CheckpointService/CreateCheckpoint
    ```

    Example output:

    ```json
    {
      "checkpoint": {
        "id": "0198c3e2-8a41-7d05-b6c2-1f4e9a7b3c58",
        "sessionId": "0198c3d7-4f2a-7b61-9c3e-5d8f7a2b4e10",
        "headTaskId": "0198c3d9-b7e3-7a24-8f10-6c2d5e8a1b47",
        "historySequence": "4",
        "state": "CHECKPOINT_STATE_READY",
        "createdAt": "2026-08-31T15:12:44Z",
        "name": "my-first-agent turn 4"
      }
    }
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>A checkpoint captures a turn boundary. The call succeeds only once every turn on the Session has reached a final state, meaning <code>TASK_STATE_COMPLETED</code>, <code>TASK_STATE_FAILED</code>, <code>TASK_STATE_CANCELED</code>, or <code>TASK_STATE_REJECTED</code>.</p><ul><li>When a turn on the Session is still running, the call fails with <code>checkpoint requires all tasks to be terminal</code>. Wait for the turn to finish, then send the request again.</li><li>When a newer turn has already started, the call fails with <code>conversation advanced beyond the expected task</code>. Name the current task ID and send the request again.</li><li>When Agent Substrate is still writing the snapshot, the call fails with <code>snapshot for the expected task is not ready</code>. Send the same request again.</li></ul></div>
2.  Save the checkpoint’s `id` so that you can delete it during cleanup.

    ```bash
    export CHECKPOINT_ID=<your-checkpoint-id>
    ```
3.  List the checkpoints on the Session at any time. Omit `limit` for the default page of 50, up to a maximum of 100.

    ```bash
    grpcurl -plaintext \
      -d '{"sessionId":"'"$SESSION_ID"'","page":{"limit":50}}' \
      localhost:8083 kagent.api.v1.CheckpointService/ListCheckpoints
    ```

Underneath, the checkpoint attaches a Tag**Tag**An Agent Substrate resource that gives one snapshot a stable, human-meaningful name, so callers do not need to track Substrate's internal snapshot identity. It also acts as a retention pin: Agent Substrate does not collect a snapshot while a tag names it, and only the tag's visibility scope can change afterward.[Learn more](../../overview/agent-substrate-architecture.md#suspend-snapshot-and-resume) named `checkpoint-<checkpoint-id>` to the snapshot, and Agent Substrate does not collect a snapshot while a tag names it. You can see the tag by running `kubectl ate get tags --atespace kagent`.

### Fork the checkpoint into a second Session

A fork starts a new Session from a checkpoint. The new Session replays the conversation through the pinned turn and then continues on its own. You can therefore take a conversation in a second direction without disturbing the first.

1.  Fork the checkpoint. `requestId` is an idempotency key of 1 to 128 characters. Repeating a `requestId` returns the Session that the earlier call created rather than forking a second one.

    ```bash
    grpcurl -plaintext \
      -d '{"checkpointId":"'"$CHECKPOINT_ID"'","requestId":"'"$(uuidgen)"'"}' \
      localhost:8083 kagent.api.v1.CheckpointService/ForkSession
    ```

    The fork takes the checkpoint’s name, and runs the revision that the source Session was created on. Example output:

    ```json
    {
      "session": {
        "id": "0198c3f1-2d7a-7c48-9e03-4b1f6a8d2c95",
        "creator": "admin@kagent.dev",
        "agent": {
          "namespace": "kagent",
          "name": "my-first-agent"
        },
        "state": "RUNTIME_STATE_READY",
        "createdAt": "2026-08-31T15:19:02Z",
        "name": "my-first-agent turn 4",
        "contextId": "0198c3f1-2d7a-7c48-9e03-4b1f6a8d2c95"
      }
    }
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>The fork receives its own conversation ID and its own task IDs, so <code>contextId</code> is the fork’s own ID rather than the source Session’s. The replayed turns keep the timestamps they had on the source Session. Agent Substrate measures the fork’s idle lifetime from its creation time instead, so a fork of an old conversation is not collected as idle.</p></div>
2.  Save the forked Session’s ID.

    ```bash
    export FORK_SESSION_ID=<your-forked-session-id>
    ```
3.  Ask the fork about the replayed conversation. The agent answers from the turns that the checkpoint pinned, which is what makes the fork a continuation rather than a new conversation.

    ```bash
    kagent agent invoke --session $FORK_SESSION_ID --task "What did I ask you first?"
    ```
4.  Confirm that the two Sessions are now independent. Send the source Session a message, and note that the fork’s transcript does not change.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "Remember the number 7."
    kagent agent invoke --session $FORK_SESSION_ID --task "What number did I ask you to remember?"
    ```

    The fork does not know the number, because the two conversations diverged at the checkpoint.

### Verify the checkpoint and the fork

1.  Check that the checkpoint still pins its snapshot. The listing includes a Tag named `checkpoint-<checkpoint-id>`, with the ID that you saved in `CHECKPOINT_ID`.

    ```bash
    kubectl ate get tags --atespace kagent
    ```
2.  Check that both Sessions exist. The listing shows the source Session and the fork, each with the state `READY`.

    ```bash
    kagent agent session list
    ```

### What you built

One conversation, pinned at a turn and forked into a second one, on top of an Actor that suspends between turns. Along the way, you used these features:

| Feature            | What you did                                                                   | Read more                                                                           |
| ------------------ | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| Suspend and resume | Watched the Actor give up its Worker between turns and resume for the next one | [Suspend and resume](../../operations/substrate-runtime/suspend-and-resume.md)      |
| Checkpoints        | Pinned a finished turn with `CreateCheckpoint`                                 | [Checkpoints](../../operations/substrate-runtime/suspend-and-resume.md#checkpoints) |
| Forked Sessions    | Started a second Session from the checkpoint with `ForkSession`                | [Checkpoints](../../operations/substrate-runtime/suspend-and-resume.md#checkpoints) |
| Sandboxing         | Every Actor in this example ran in its own gVisor sandbox                      | [Sandboxing](../../operations/substrate-runtime/sandboxing.md)                      |

### Clean up

1.  Delete the forked Session.

    ```bash
    kagent agent session delete $FORK_SESSION_ID
    ```
2.  Delete the checkpoint. Deleting removes the Tag and releases the pin, and Agent Substrate can collect the snapshot whenever no tag names it.

    ```bash
    grpcurl -plaintext \
      -d '{"checkpointId":"'"$CHECKPOINT_ID"'"}' \
      localhost:8083 kagent.api.v1.CheckpointService/DeleteCheckpoint
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Suspend and resume</strong></td><td>Understand the snapshot cycle that checkpoints pin.</td><td><a href="../../operations/substrate-runtime/suspend-and-resume.md">suspend-and-resume.md</a></td></tr><tr><td><strong>Sandboxing</strong></td><td>See what the sandbox around each Actor isolates.</td><td><a href="../../operations/substrate-runtime/sandboxing.md">sandboxing.md</a></td></tr><tr><td><strong>Identity</strong></td><td>See who owns a Session and the checkpoints taken on it.</td><td><a href="../../operations/substrate-runtime/identity.md">identity.md</a></td></tr></tbody></table>

[Set up a sandbox template](set-up-a-sandbox-template.md)[Create a policy](create-a-policy.md)
