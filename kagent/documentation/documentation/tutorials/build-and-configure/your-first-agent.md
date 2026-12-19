# Your first agent

## Your first agent

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Create and communicate with your first agent by using the kagent project.

## Your first agent

Create and communicate with your first agent by using the kagent project.

This guide walks you through creating an agent, from applying a Harness and an AgentTemplate to holding a conversation with the Agent that pairs them. You apply the Harness, the AgentTemplate, and the Agent as Kubernetes resources. Then, you create and talk to a Session with the kagent CLI. For definitions of each of these components, review the [core concepts](../../overview/core-concepts.md). For an overview of how each component fits together in kagent, review the [architecture](../../overview/kagent-architecture.md). For the complete schema of every field that this guide sets, see the [API reference](../../reference/api-reference.md).

### Before you begin

1. [Install kagent](../../install-kagent/).
2.  Download the latest kagent CLI.

    ```bash
    curl -sL https://kagent.dev/install | bash
    ```

    To install a particular version instead, run `curl -sL https://kagent.dev/install | bash -s -- --version v1.1.0`.

    On Windows, run `irm https://raw.githubusercontent.com/kagent-dev/kagent/main/scripts/get-kagent.ps1 | iex` in PowerShell instead. For details, see <a href="../../install-kagent/advanced-install.md#install-kagent" target="_blank">Install with the CLI</a>.
3. Install <a href="https://jqlang.org/download/" target="_blank">`jq`</a>, to read the Session ID out of the CLI’s JSON output.

{% hint style="info" %}
The CLI reaches the kagent controller at `localhost:8083`. When nothing serves that port, the CLI runs `kubectl port-forward` against the `kagent-controller` service, and closes the forward when the command exits. Keep `kubectl` on your path, and keep your kubeconfig pointed at the cluster that runs kagent. To reach a controller at another address, pass the `--api-url` flag. The CLI then needs a kubeconfig only for `kagent install`, `kagent uninstall`, `kagent dashboard`, and `kagent bug-report`.
{% endhint %}

### Create a Harness, an AgentTemplate, and an Agent

Three resources define a runnable agent: a Harness holds the runtime, an AgentTemplate holds the behavior, and an Agent pairs one of each.

1.  Apply a `Harness` that uses kagent’s native runtime. Its `substrate` section names the [WorkerPool](../../overview/agent-substrate-architecture.md#workers-and-workerpools) that this Harness’s Actors run on, and the object storage location for their [snapshots](../../overview/agent-substrate-architecture.md#suspend-snapshot-and-resume).

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: Harness
    metadata:
      name: my-first-harness
      namespace: kagent
    spec:
      kagent: {}
      workload:
        # kagent's native runtime image, pinned by digest
        image: ghcr.io/kagent-dev/kagent/golang-adk@sha256:bc9914f741a06f21cd440f8f7ddbc32b9c5bb1978e27f1c8d80d6da69ac08a7e
      substrate:
        workerPoolRef:
          name: kagent-default
        snapshotPolicy:
          # The bucket that the Agent Substrate chart creates in its bundled object store.
          # If your Substrate installation uses your own object storage, use that location instead.
          location: s3://ate-snapshots/kagent/
    EOF
    ```

    <div data-gb-custom-block data-tag="hint" data-style="success" class="hint hint-success"><p>Your installation also comes with the <code>kagent-default</code>, <code>codex-default</code>, and <code>claude-default</code> Harnesses in the kagent namespace, for the kagent, Codex, and Claude runtimes. An Agent in the kagent namespace can name one of them in <code>spec.harnessRef</code> instead of a Harness of your own. <code>spec.harnessRef</code> is namespace-local, so an Agent in another namespace needs its own Harness. This guide creates its own Harness so that you can see each field, and because later guides build on it.</p></div>
2.  Apply an `AgentTemplate`. The `modelConfig` field references the `default-model-config` ModelConfig**ModelConfig**A Kubernetes custom resource naming one model at one provider, along with the credentials to reach it. An AgentTemplate references one by name, and every agent compiled from that template calls the model that it names.[Learn more](../../install-kagent/configure-model-providers/about-model-providers.md#how-a-modelconfig-reaches-an-agent) that was automatically created for the model provider API key that you provided during kagent installation.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: AgentTemplate
    metadata:
      name: my-first-template
      namespace: kagent
    spec:
      description: My first kagent agent
      modelConfig:
        # Default config created by the kagent install guide
        name: default-model-config
      systemPrompt: You are a concise, helpful assistant.
    EOF
    ```
3.  Apply an `Agent` that pairs a Harness and an AgentTemplate.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: Agent
    metadata:
      name: my-first-agent
      namespace: kagent
    spec:
      template:
        ref:
          name: my-first-template
      harnessRef:
        name: my-first-harness
    EOF
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><code>spec.template</code> takes either a reference, as shown here, or a complete AgentTemplate spec under <code>inline</code>. An inline template is a complete value rather than an override, and kagent does not create a Kubernetes object to back it. <code>spec.harnessRef</code> takes a reference only, so a Harness must exist before an Agent can name it.</p></div>
4.  Confirm that the Agent is ready. `READY` reports whether kagent compiled and prepared a runtime revision**Revision**The compiled, immutable output of one Agent, identified by a content digest. Editing the Agent leaves existing Sessions on their revision. for the pair.

    ```bash
    kagent agent get my-first-agent
    ```

    Example output:

    ```console
    +----------------+-------+----------------------+
    | NAME           | READY | CREATED              |
    +----------------+-------+----------------------+
    | my-first-agent | True  | 2026-08-31T15:01:44Z |
    +----------------+-------+----------------------+
    ```

    A `READY` value of `UNKNOWN` means that the kagent controller has not yet reconciled the Agent. Wait a few seconds, then check again. A `READY` value of `False` right after you apply the Agent is also expected, because kagent builds a snapshot of the agent’s runtime before it reports the Agent ready. This step can take a minute. If `READY` stays `False`, inspect the individual conditions to find which stage failed.

    ```bash
    kubectl get agent my-first-agent -n kagent -o jsonpath='{.status.conditions}' | jq
    ```

    An Agent reports five conditions, ending in `Ready`. The `Accepted` condition covers the shape of the spec, `EgressPoliciesApplied` covers the egress policies attached to the Agent, and it is `True` when none are attached. `ResolvedRefs` covers the AgentTemplate, Harness, ModelConfig, and tool references. `Compatible` covers whether the resolved configuration suits the Harness runtime, and `Ready` covers the compiled revision itself. `status.warnings` lists non-blocking compatibility decisions that the compiler made.

### Create a Session

A Session is one running conversation with an Agent. Creating it starts an Actor on the WorkerPool from the Agent’s latest successful revision.

1.  Create a Session against the Agent, and save its ID to an environment variable.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent my-first-agent -o json | jq -r '.session.id')
    echo $SESSION_ID
    ```

    The command returns only after the Session reaches the `READY` state. Run it without `-o json` to see the table instead:

    ```console
    +--------------------------------------+----------------+-------+----------------------+
    | ID                                   | AGENT          | STATE | CREATED              |
    +--------------------------------------+----------------+-------+----------------------+
    | 0198c3d7-4f2a-7b61-9c3e-5d8f7a2b4e10 | my-first-agent | READY | 2026-08-31T15:02:10Z |
    +--------------------------------------+----------------+-------+----------------------+
    ```

    An error reporting that the Agent has no ready prepared revision means that the Agent is not `Ready` yet. Return to step 4 of the previous section to check the conditions.

### Talk to your agent

1.  Send a message to the Session. The CLI holds the conversation over the A2A**A2A**The Agent2Agent protocol, which callers and other agents use to talk to an Agent. The conversation's context identifier is the Session ID, so a second message on the same ID continues the same conversation.[Learn more](../connect-agents/call-an-agent-over-a2a.md) (Agent2Agent) protocol.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "What is 2+2?"
    ```

    The agent’s reply prints as text. The wording of the reply depends on the model.

    ```console
    2+2 equals 4.
    ```
2.  Send a follow-up message to the same Session. A Session holds the transcript**Transcript**The record of a Session's conversation, held server-side and append-only. It survives the Actor suspending between turns, and a resumed runtime cannot shrink it. of its conversation, so the agent answers with the earlier turns in context.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "What did I just ask you?"
    ```

    ```console
    You asked what 2+2 is.
    ```

{% hint style="info" %}
A Session gives its Worker back at the end of every turn. The Session itself stays `READY`, because suspension applies to the Actor running underneath it rather than to the conversation, and the next `kagent agent invoke` resumes that Actor automatically. To understand what happens to the Actor in between, see [Suspend and resume](../../operations/substrate-runtime/suspend-and-resume.md).
{% endhint %}

The `invoke` command takes a few more options that are useful beyond a first conversation.

| Option     | Description                                                                                             |
| ---------- | ------------------------------------------------------------------------------------------------------- |
| `--file`   | Read the task from a file, or from standard input with `-`, instead of passing it inline with `--task`. |
| `--stream` | Print the reply as the agent produces it, rather than waiting for the complete answer.                  |

{% hint style="success" %}
Run `kagent` with no arguments to open an interactive workspace in your terminal, where you can browse your Sessions and chat with them without passing an ID to each command.
{% endhint %}

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Your first MCP tool</strong></td><td>Bind a Model Context Protocol tool so that your agent can act on live cluster data.</td><td><a href="../add-tools-and-skills/your-first-mcp-tool.md">your-first-mcp-tool.md</a></td></tr><tr><td><strong>Agent Substrate architecture</strong></td><td>Understand what happens to your Session’s Actor when it sits idle.</td><td><a href="../../overview/agent-substrate-architecture.md">agent-substrate-architecture.md</a></td></tr><tr><td><strong>Agent harness</strong></td><td>Choose from the full set of Harness runtime options.</td><td><a href="../../features/agents/agent-harness.md">agent-harness.md</a></td></tr><tr><td><strong>Skills</strong></td><td>Give your agent capabilities beyond its system prompt.</td><td><a href="../../features/skills-and-mcp/skills.md">skills.md</a></td></tr></tbody></table>

### Optional: Clean up

{% hint style="warning" %}
Other guides build on the Harness, AgentTemplate, and Agent that you created here, including [Your first MCP tool](../add-tools-and-skills/your-first-mcp-tool.md) and [Agent Substrate](../run-agents-safely/agent-substrate.md). Unless you are finished with the kagent guides, leave the resources in place.
{% endhint %}

To remove the resources, follow these steps.

1.  Delete every Session that was created against the Agent. Later guides create their own sessions against the same Agent, so delete them all rather than only the one that you saved. Deleting the Agent does not delete the Sessions that were created against it, so delete the sessions first.

    ```bash
    kagent agent session list -o json \
      | jq -r '.sessions[] | select(.agent.ref.name == "my-first-agent") | .id' \
      | xargs -n1 kagent agent session delete
    ```
2.  Delete the Agent, the AgentTemplate, and the Harness.

    ```bash
    kubectl delete agent my-first-agent -n kagent
    kubectl delete agenttemplate my-first-template -n kagent
    kubectl delete harness my-first-harness -n kagent
    ```

[Human in the loop](human-in-the-loop.md)
