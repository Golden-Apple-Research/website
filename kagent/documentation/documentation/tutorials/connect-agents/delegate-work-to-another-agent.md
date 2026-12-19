# Delegate work to another agent

## Delegate work to another agent

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Bind one AgentTemplate to another as a subagent tool, and watch a front-line agent hand a conversation to a specialist.

## Delegate work to another agent

Bind one AgentTemplate to another as a subagent tool, and watch a front-line agent hand a conversation to a specialist.

### About this tutorial

An AgentTemplate**AgentTemplate**A Kubernetes custom resource defining what an agent does: its model, system prompt, tools, skills, and plugins. It runs only once an Agent pairs it with a Harness.[Learn more](../../overview/core-concepts.md#agenttemplate) can bind another AgentTemplate as a tool, so that a general agent passes work to a specialist instead of answering itself. This example builds a front-line incident agent with two specialists behind it, and shows what a caller sees when a hand-off happens.

For the binding fields and the rules that constrain a tree, see [About tools](../../features/skills-and-mcp/about-tools.md). For the Harness that all of these templates run on, see [Agent harness](../../features/agents/agent-harness.md).

{% hint style="info" %}
**Command line only.** This guide runs entirely from a terminal and has no steps in the kagent UI.
{% endhint %}

{% hint style="warning" %}
**This tutorial uses the default `Handoff` mode, which hands over the conversation rather than returning an answer.** Once the front-line agent transfers a turn, the specialist answers that turn and the turns that follow in the same conversation. To have a parent collect a specialist’s result instead, set the binding’s `mode` to `AsTool`. For the binding fields, see <a href="../../features/skills-and-mcp/about-tools.md#subagents-as-tools" target="_blank">Subagents as tools</a>.
{% endhint %}

Only the front-line template needs an Agent**Agent**A Kubernetes custom resource that pairs one AgentTemplate with one Harness. Each side takes either an inline spec or a reference to an existing resource, and the controller compiles the pair into a revision.[Learn more](../../overview/core-concepts.md#agent). The specialists compile under its Agent and its Harness, so they need neither of their own. For how Agents, AgentTemplates, and Harnesses fit together, see [Core concepts](../../overview/core-concepts.md).

**Time:** about 15 minutes.

### Before you begin

1. [Install kagent](../../install-kagent/).
2. [Create your first agent](../build-and-configure/your-first-agent.md), so that you have a Harness to pair with. This example uses a Harness named `my-first-harness` in the `kagent` namespace.

### Create specialist agents

Apply two ordinary AgentTemplates. Nothing marks them as bound, because a template does not know that something binds it.

1.  Create the specialists. Each system prompt makes its replies recognizable so that you can tell which agent answered.

    ```bash
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: AgentTemplate
    metadata:
      name: incident-researcher
      namespace: kagent
    spec:
      description: Gathers evidence about an incident.
      modelConfig:
        name: default-model-config
      systemPrompt: |
        You research incidents. Given a symptom, list at most three concrete
        things to check, and label your reply "RESEARCHER:".
    ---
    apiVersion: api.kagent.dev/v1alpha3
    kind: AgentTemplate
    metadata:
      name: incident-reviewer
      namespace: kagent
    spec:
      description: Reviews a conclusion for unsupported claims.
      modelConfig:
        name: default-model-config
      systemPrompt: |
        You review incident conclusions. Point out any claim that the evidence
        does not support, and label your reply "REVIEWER:".
    EOF
    ```
2.  Confirm that both templates exist. An AgentTemplate does not report status of its own, because the Agent that pairs it with a Harness owns readiness.

    ```bash
    kagent agent template list
    ```

    Example output:

    ```console
    +----------------------+----------------------+
    | NAME                 | CREATED              |
    +----------------------+----------------------+
    | incident-researcher  | 2026-09-08T20:22:33Z |
    | incident-reviewer    | 2026-09-08T20:22:33Z |
    +----------------------+----------------------+
    ```

### Bind specialists to a front-line agent

Each binding renames the specialist that it points to, so the coordinator’s system prompt names a researcher and a reviewer rather than `incident-researcher` and `incident-reviewer`. One Session on the coordinator’s Agent then runs the whole tree, and the specialists never need Agents of their own.

1.  Create the agent that routes work, binding both specialists under `tools`.

    ```bash
    kubectl apply -f - <<EOF
    apiVersion: api.kagent.dev/v1alpha3
    kind: AgentTemplate
    metadata:
      name: incident-coordinator
      namespace: kagent
    spec:
      description: Routes an incident to the right specialist.
      modelConfig:
        name: default-model-config
      systemPrompt: |
        You triage incidents. Hand a request for evidence to the researcher,
        and a request to check a conclusion to the reviewer.
      tools:
      - subAgent:
          name: researcher
          description: Research the available evidence before conclusions are drawn.
          templateRef:
            name: incident-researcher
      - subAgent:
          name: reviewer
          description: Review a proposed conclusion for unsupported claims.
          templateRef:
            name: incident-reviewer
    ---
    apiVersion: api.kagent.dev/v1alpha3
    kind: Agent
    metadata:
      name: incident-coordinator
      namespace: kagent
    spec:
      template:
        ref:
          name: incident-coordinator
      harnessRef:
        name: my-first-harness
    EOF
    ```
2.  Confirm that the coordinator compiled. Binding a template that binds another, or introducing a cycle, fails here rather than at run time.

    ```bash
    kubectl get agent incident-coordinator -n kagent \
      -o jsonpath='{range .status.conditions[?(@.type=="Ready")]}{.status} {.reason} {.message}{end}'
    ```

    Example output:

    ```console
    True Ready ActorTemplate golden snapshot is ready
    ```
3.  Create a Session on the coordinator’s Agent, and save its ID.

    ```bash
    export SESSION_ID=$(kagent agent session create --agent incident-coordinator -o json | jq -r '.session.id')
    echo $SESSION_ID
    ```

### Verify the hand-off

1.  Send a request that matches one specialist’s description.

    ```bash
    kagent agent invoke --session $SESSION_ID \
      --task "The checkout service is returning 503s. Investigate."
    ```

    The reply comes back from the researcher, in the researcher’s own voice, rather than from the coordinator. Example output:

    ```console
    RESEARCHER: To investigate the checkout service returning 503 errors, check these three concrete things:

    1. Service Health and Resource Usage: Verify if the checkout service instances are running properly...
    2. Dependency Status: Confirm that all external services or databases that the checkout service depends on...
    3. Load and Traffic Patterns: Look for an unusual spike in requests...
    ```
2.  Send a second message, and note which agent answers it.

    ```bash
    kagent agent invoke --session $SESSION_ID --task "Who are you? Answer with just your label."
    ```

    Example output:

    ```console
    RESEARCHER
    ```

    The conversation stayed with the researcher. A hand-off is not scoped to one turn: the specialist that took the conversation keeps it. To reach a different specialist, start a new conversation by creating a second Session on the coordinator’s Agent.

### What you built

A front-line incident agent that hands a conversation to one of two specialists. Along the way, you used these features:

| Feature                 | What you did                                                              | Read more                                                                                                      |
| ----------------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| Subagent bindings       | Bound two AgentTemplates to a coordinator under `tools[].subAgent`        | [Subagents as tools](../../features/skills-and-mcp/about-tools.md#subagents-as-tools)                          |
| AgentTemplate and Agent | Gave only the coordinator an Agent, and ran the whole tree on one Harness | [About agents](../../features/agents/about-agents.md), [Agent harness](../../features/agents/agent-harness.md) |
| Sessions                | Watched the specialist keep the conversation across turns                 | [Core concepts](../../overview/core-concepts.md)                                                               |

### Clean up

1.  Delete the Session.

    ```bash
    kagent agent session delete $SESSION_ID
    ```
2.  Delete the Agent, then the three AgentTemplates, starting with the coordinator.

    ```bash
    kubectl delete agent incident-coordinator -n kagent
    kubectl delete agenttemplate incident-coordinator -n kagent
    kubectl delete agenttemplate incident-researcher incident-reviewer -n kagent
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>Deleting a bound specialist while the coordinator still binds it breaks the coordinator rather than the specialist. Its <code>ResolvedRefs</code> condition reports <code>resolve AgentTemplate "incident-researcher": not found</code>, and <code>Compatible</code> and <code>Ready</code> both report <code>blocked by ResolvedRefs</code>. Recreating the specialist, or removing the binding, clears it.</p></div>

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>About tools</strong></td><td>Read the binding fields and the rules that constrain a subagent tree.</td><td><a href="../../features/skills-and-mcp/about-tools.md">about-tools.md</a></td></tr><tr><td><strong>Agent harness</strong></td><td>Understand the Harness that every template in the tree runs on.</td><td><a href="../../features/agents/agent-harness.md">agent-harness.md</a></td></tr><tr><td><strong>Call an agent over A2A</strong></td><td>Reach the same agents directly, and see what a hand-off looks like on the wire.</td><td><a href="call-an-agent-over-a2a.md">call-an-agent-over-a2a.md</a></td></tr></tbody></table>

[Call an agent over A2A](call-an-agent-over-a2a.md)
