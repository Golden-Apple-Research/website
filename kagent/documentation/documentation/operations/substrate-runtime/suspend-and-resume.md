# Suspend and resume

## Suspend and resume

Learn how Agent Substrate suspends idle Actors to snapshots and resumes them on demand.

## Suspend and resume

Learn how Agent Substrate suspends idle Actors to snapshots and resumes them on demand.

An agent spends most of its life waiting. It waits on a person to reply, and it waits on a large language model (LLM) to answer. [Agent Substrate](../../overview/agent-substrate-architecture.md) runs each agent inside an **Actor**, the unit that Agent Substrate suspends and resumes. To free compute resources while an agent waits, Agent Substrate writes the idle Actor to a snapshot**Snapshot**The stored state that an Actor suspends to, held in object storage. Resuming restores the Actor from its most recent snapshot, which is what makes suspending idle agents cheap.[Learn more](suspend-and-resume.md#what-a-snapshot-captures) and releases the capacity that the Actor held on its Worker**Worker**A pre-started, sandboxed pod that hosts at most one Actor at a time. Actors are multiplexed across a pool of Workers over time.[Learn more](../../overview/agent-substrate-architecture.md#workers-and-workerpools). The next message to the agent restores the Actor. The Session**Session**A running conversation with one Agent. Unlike the resources it is built from, a Session is not a Kubernetes resource: kagent's gRPC API creates it and its PostgreSQL database tracks it.[Learn more](../../overview/core-concepts.md#session) stays ready the whole time, so reclaiming this capacity costs the user nothing. This page explains what a snapshot captures, when kagent suspends an Actor, and what happens when a suspended Actor is addressed again. A standalone Sandbox uses the same snapshots, but it suspends and resumes only when its caller asks. To suspend and resume a Sandbox, see [Suspend and resume a Sandbox](../../features/sandboxes/run-commands-with-the-cli.md#suspend-and-resume-a-sandbox).

### Actor lifecycle operations

Agent Substrate**Agent Substrate**The runtime that kagent runs agents on. It multiplexes many sandboxed Actors onto a smaller pool of pre-started Workers, suspending idle ones to snapshots.[Learn more](../../overview/agent-substrate-architecture.md) provides two lifecycle operations that kagent uses. Each operation moves an Actor between states that you can observe on the Actor record.

* **Suspend**: Writes the Actor’s durable data to a snapshot in snapshot storage, then releases the capacity that the Actor held on its Worker.
* **Resume**: Restores a suspended Actor onto a Worker from its latest snapshot.

The following diagram traces an Actor through those operations, and shows what happens once a snapshot is [pinned by a tag](suspend-and-resume.md#checkpoints).\
<br>

```
    flowchart LR
    pool["WorkerPool"] --> worker1["Worker"]
    worker1 -->|hosts| actor["Actor<br>(running)"]
    actor -->|suspend| snapshot["ActorSnapshot<br>(immutable)"]
    snapshot -->|resume| worker2["Any Worker with room<br>in the pool"]
    snapshot -->|pinned by| tag["ActorSnapshotTag<br>(retention pin)"]
    tag -->|seeds| newactor["New Actor"]
  
```

An Actor reports its position in this cycle through its state, which is one of `RESUMING`, `RUNNING`, `SUSPENDING`, `SUSPENDED`, `CRASHED`, or `DELETING`. Over the life of a Session, its Actor alternates between `RUNNING` and `SUSPENDED`. Only a suspended Actor can be deleted.

{% hint style="info" %}
Resume restores an Actor onto whichever Worker in the pool has room, which is not necessarily the Worker that the Actor ran on before. Because a suspended Actor occupies no Worker, a WorkerPool**WorkerPool**A Kubernetes custom resource declaring how many Workers to keep running and which sandbox class they use. An operator must provision one before any Agent can compile.[Learn more](../../overview/agent-substrate-architecture.md#workers-and-workerpools) can serve far more Sessions than it could if every Actor stayed resident.
{% endhint %}

### What a snapshot captures

An ActorTemplate**ActorTemplate**The compiled, immutable definition that the kagent controller produces from an Agent. Every Actor is created from one.[Learn more](../../overview/agent-substrate-architecture.md#actortemplate)’s snapshot configuration decides how much of an Actor a given snapshot holds. Two scopes exist.

* **`Full`**: Captures process memory, the root filesystem changes layered on top of the container image, and any attached durable volumes. A `Full` snapshot holds everything that is needed to resume the Actor hot, with its in-memory state intact.
* **`Data`**: Captures only the contents of attached durable volumes. Process memory and the rest of the root filesystem are discarded, which makes the snapshot much cheaper to write and store.

kagent sets the `Data` scope on every ActorTemplate that it generates, for both agents and standalone Sandboxes. Each Actor gets one durable volume named `data`, mounted at `/data`. The only snapshot setting that you configure is the storage location, in the `substrate.snapshotPolicy` section of the Harness**Harness**A Kubernetes custom resource defining how an agent is allowed to run: which harness executes the agent, its workload image, and its WorkerPool and snapshot storage. An Agent pairs it with the AgentTemplate that it runs.[Learn more](../../overview/core-concepts.md#harness).

A suspend keeps the durable volume and discards process memory. A resume therefore starts new containers from the image and restores the saved durable directories. The agent runtimes store what a turn needs in the durable volume, including a pending approval or question, and continue the conversation after the restart.

The ActorTemplate’s `onCommit` setting selects what a suspend uploads to snapshot storage.

#### Durable volumes and resume

A **DurableDir volume** is the per-Actor application data surface. Its contents are preserved by the `Data` scope, so they survive a suspend and resume cycle independently of process memory. How many volumes an ActorTemplate can declare depends on its sandbox class. A `microvm` template can declare several, because they are subdirectories of a single shared filesystem. A `gvisor` template is limited to one, until gVisor**gVisor**A user-space kernel that isolates a workload from the host kernel by intercepting its system calls. A default kagent installation compiles ActorTemplates to the gvisor sandbox class.[Learn more](sandboxing.md#sandbox-classes) accepts more than a single durable mount.

### Golden and per-Actor snapshots

Two kinds of snapshot serve different purposes, and both appear in a normal installation.

* The **golden snapshot** is shared by every Actor of one ActorTemplate. Agent Substrate captures it once by booting the workload temporarily when the template is created. Every new Actor of this template starts from this snapshot. kagent waits for the golden snapshot before an AgentTemplate**AgentTemplate**A Kubernetes custom resource defining what an agent does: its model, system prompt, tools, skills, and plugins. It runs only once an Agent pairs it with a Harness.[Learn more](../../overview/core-concepts.md#agenttemplate) becomes ready, and the controller reports `waiting for the ActorTemplate golden snapshot` while the capture runs.
* The **last snapshot** belongs to one Actor. Agent Substrate writes it on every suspend and restores this same Actor from it on the next resume. It keeps the durable files that this one Session built up, so the Session continues from where it stopped.

Agent Substrate writes every snapshot to object storage, so Actor state is durable and portable across the cluster. The supported backends are Google Cloud Storage and Amazon Simple Storage Service (S3), and the S3 client also reaches S3-compatible stores that accept a custom endpoint and path-style addressing. For the settings that select and configure each client, see [Configure snapshot storage](../run-and-maintain/tune-agent-substrate.md#configure-snapshot-storage). A Harness**Harness**A Kubernetes custom resource defining how an agent is allowed to run: which harness executes the agent, its workload image, and its WorkerPool and snapshot storage. An Agent pairs it with the AgentTemplate that it runs.[Learn more](../../overview/core-concepts.md#harness) names the location for its Actors’ snapshots in its `substrate.snapshotPolicy` section.

```yaml
spec:
  substrate:
    workerPoolRef:
      name: kagent-default
    snapshotPolicy:
      # The bucket that the Agent Substrate chart creates in its bundled object store.
      # If your Substrate installation uses your own object storage, use that location instead.
      location: s3://ate-snapshots/kagent/
```

### Suspension between turns

kagent does not wait for an Actor to go idle for a long stretch before suspending it. It suspends the Actor at every turn boundary, as soon as nothing in the Session is running.

A turn reaches such a boundary when its task enters a terminal state, or when the task stops to wait on a person, which is the `INPUT_REQUIRED` and `AUTH_REQUIRED` case. At that point kagent suspends the Actor durably and records the exact snapshot that the suspend produced.

The Session**Session**A running conversation with one Agent. Unlike the resources it is built from, a Session is not a Kubernetes resource: kagent's gRPC API creates it and its PostgreSQL database tracks it.[Learn more](../../overview/core-concepts.md#session)’s own state does not change while this happens. It stays `READY` throughout, because suspension is a property of the runtime underneath the Session rather than of the Session itself. A caller that lists Sessions sees a ready Session whether or not an Actor is running for it.

{% hint style="info" %}
Creating a Session does not start an Actor running. The Actor is created as suspended, and the first message addressed to the Session resumes it.
{% endhint %}

### Resuming on demand

A suspended Session resumes when the next message arrives for it. The kagent controller hands that message to Agent Substrate, which restores the Actor from its last snapshot onto a Worker with room, and then delivers the message. No caller needs to know whether the Actor was running beforehand, and nothing in kagent asks for the resume explicitly.

Agent Substrate resolves the Actor’s address on every request, so the Actor stays reachable at one name no matter which Worker it is placed on. For more information, see [Sandboxing](sandboxing.md#how-traffic-reaches-a-sandboxed-actor).

Because kagent suspends at every turn boundary, every message to a Session pays for one resume. An idle Session does not consume compute, and the next message waits for its Actor to come back.

### Checkpoints

A **checkpoint** marks one point in a conversation and keeps it. You can create a checkpoint when a Session reaches a state worth returning to, such as a long investigation that is only partway through. Starting a second Session from that point is known as a fork**Fork**A second Session created from a checkpoint, continuing the conversation from the point that the checkpoint pinned. A fork inherits the checkpoint's revision, so later edits to the Agent do not change what it runs, and new turns append only to the fork, leaving the original's history untouched.[Learn more](../../tutorials/run-agents-safely/agent-substrate.md#fork-the-checkpoint-into-a-second-session). The fork replays the conversation through the pinned turn and then continues on its own, with its own conversation ID and its own task IDs. A fork needs the pinned snapshot to keep durable data without process memory. Agent Substrate writes that kind of snapshot on every suspend, so any checkpoint that reaches `CHECKPOINT_STATE_READY` can be forked. To create a checkpoint and fork it, follow the [Agent Substrate example](../../tutorials/run-agents-safely/agent-substrate.md).

Create a checkpoint only after a turn finishes. The request names the task that the turn ended on, and it fails when a newer turn has already started or while that turn’s snapshot is still being written.

Underneath, a checkpoint pins a snapshot that would otherwise be discarded. Agent Substrate treats the snapshot written on each suspend as transient and collects it once a newer one supersedes it. Creating a checkpoint attaches a Tag**Tag**An Agent Substrate resource that gives one snapshot a stable, human-meaningful name, so callers do not need to track Substrate's internal snapshot identity. It also acts as a retention pin: Agent Substrate does not collect a snapshot while a tag names it, and only the tag's visibility scope can change afterward.[Learn more](../../overview/agent-substrate-architecture.md#suspend-snapshot-and-resume) to the snapshot that the Session most recently suspended to, and Agent Substrate keeps any snapshot that a tag still names. Deleting the checkpoint removes the tag and releases the snapshot.

### Idle wakeups and interrupted resumes

A Session still suspends at every turn boundary. When its Actor wakes and receives no work, the runtime reports the Session as idle after the idle timeout, and the controller suspends the Actor again. To change the timeout, see [Controller configuration](../run-and-maintain/operational-considerations.md#controller-configuration).

A failed or canceled send can interrupt an Actor while it is resuming. When the runtime did not accept the message, kagent queues resume recovery for the Actor and does not replay the message. Each recovery retries for up to two minutes, and each controller replica runs up to eight recoveries at once. When the queue is full or the two minutes run out, kagent abandons the recovery and increments `kagent_session_resume_abandoned_total`. A later send can still resume the Actor.

For how kagent handles an Actor that crashes during a turn, see [Node operations](../run-and-maintain/operational-considerations.md#node-operations).

[Sandboxing](sandboxing.md)[Identity](identity.md)
