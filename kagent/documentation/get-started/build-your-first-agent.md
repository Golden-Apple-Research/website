# Build your first agent

## Build your first agent

Create a personal assistant agent, talk to it, run it on a model from another provider, and make its behavior reusable with a shared template.

## Build your first agent

Create a personal assistant agent, talk to it, run it on a model from another provider, and make its behavior reusable with a shared template.

### About this tutorial

Build your first agent on the installation that you just set up: a personal assistant that you create from one form or one manifest. Then talk to it, move it to a model from another provider, and turn its behavior into a shared template that other agents can reuse.

An agent has two halves. A **template** describes what the agent does: its model, its system prompt, and its tools. A **harness** describes where and how the agent runs. `kagent install` creates a `kagent-default` harness for you, so the first agent needs only the template half. For how templates, harnesses, and agents fit together, see [About agents](../documentation/features/agents/about-agents.md).

In each step, choose how you work: **kagent UI** to use the forms in the dashboard, or **YAML** to apply Kubernetes resources and talk to the agent with the kagent CLI. The tab that you pick applies to every step on the page. To build every resource yourself, including a Harness of your own, see [Your first agent](../documentation/tutorials/build-and-configure/your-first-agent.md).

**Time:** about 15 minutes.

### Before you begin

{% tabs %}
{% tab title="kagent UI" %}
1. <a href="../documentation/install-kagent/" target="_blank">Install kagent</a>.
2. For the step that runs the agent on another model, have an API key for a second provider. This tutorial uses Anthropic.
{% endtab %}

{% tab title="YAML" %}
1. [Install kagent](../documentation/install-kagent/).
2.  Download the latest kagent CLI.

    ```bash
    curl -sL https://kagent.dev/install | bash
    ```

    To install a particular version instead, run `curl -sL https://kagent.dev/install | bash -s -- --version v1.1.0`.

    On Windows, run `irm https://raw.githubusercontent.com/kagent-dev/kagent/main/scripts/get-kagent.ps1 | iex` in PowerShell instead. For details, see <a href="../documentation/install-kagent/advanced-install.md#install-kagent" target="_blank">Install with the CLI</a>.
3. Install <a href="https://jqlang.org/download/" target="_blank">`jq`</a>, to read the Session ID out of the CLI’s JSON output.

{% hint style="info" %}
The CLI reaches the kagent controller at `localhost:8083`. When nothing serves that port, the CLI runs `kubectl port-forward` against the `kagent-controller` service, and closes the forward when the command exits. Keep `kubectl` on your path, and keep your kubeconfig pointed at the cluster that runs kagent. To reach a controller at another address, pass the `--api-url` flag. The CLI then needs a kubeconfig only for `kagent install`, `kagent uninstall`, `kagent dashboard`, and `kagent bug-report`.
{% endhint %}

For the step that runs the agent on another model, also have an API key for a second provider. This tutorial uses Anthropic.
{% endtab %}
{% endtabs %}

### Create a personal assistant

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then create the agent.

<figure><img src="../.gitbook/assets/kagent ui build agent.gif" alt="The kagent UI creating an agent named personal-assistant with an inline template, then opening its chat page"><figcaption><p>Figure: Creating the personal-assistant agent in the UI, sped up</p></figcaption></figure>

1. In the sidebar, click **Agents**, and then click **New Agent**.
2. In the **Name** field, enter `personal-assistant`. Leave the **Namespace** as `kagent`.
3. In the **Harness** section, leave **Shared harness** set to `kagent-default`.
4. In the **Template** section, select **Inline**. An inline template belongs to this agent only, which is the shortest path to a working agent.
5.  Fill in the template.

    | Field                   | Value                                                                                                                |
    | ----------------------- | -------------------------------------------------------------------------------------------------------------------- |
    | **Model configuration** | `kagent/default-model-config`, the model that the installation set up from your API key.                             |
    | **Description**         | `My personal assistant`                                                                                              |
    | **System prompt**       | `You are my personal assistant. Be friendly and concise. Help me plan my day, draft messages, and answer questions.` |

    Leave the other fields as they are. You add tools in [Add an MCP server](../documentation/tutorials/add-tools-and-skills/add-an-mcp-server.md).
6. Click **Create agent**. The UI returns to the **Agents** list, where the agent shows the **Preparing** status while kagent builds a snapshot of its runtime.
7. Click **Refresh** until the status changes to **Ready**. This step usually takes less than a minute.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository.

<details open>

<summary>The personal-assistant agent, with its behavior inline</summary>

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
EOF
```

</details>

kagent builds a snapshot of the agent’s runtime before it reports the agent ready, which usually takes less than a minute.
{% endtab %}
{% endtabs %}

### Talk to your agent

Each conversation with an agent is a Session.

{% tabs %}
{% tab title="kagent UI" %}
1. On the **Agents** page, click the agent name, `personal-assistant`, to open its chat page.
2. Enter a message, such as `What can you help me with?`, and click **Send**. Each chat that you start is a Session with the agent.
{% endtab %}

{% tab title="YAML" %}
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
    kagent agent invoke --session $SESSION_ID --task "What can you help me with?"
    ```

    The agent answers as your personal assistant. The wording of the reply depends on the model.

To send a follow-up message, run `kagent agent invoke` again with the same Session ID. The Session keeps the earlier turns in context.
{% endtab %}
{% endtabs %}

### Run the agent on another model

An agent reaches its model through a model configuration, which names a provider, a model, and where the API key is stored. The installation created one, `default-model-config`, from the API key that you set. Add a configuration for a second provider, and move the personal assistant to it. For the settings of each provider, see <a href="../documentation/install-kagent/configure-model-providers/" target="_blank">Configure models</a>.

{% tabs %}
{% tab title="kagent UI" %}
<figure><img src="../.gitbook/assets/kagent ui add model.gif" alt="The kagent UI adding an Anthropic model configuration and listing it on the Models page"><figcaption><p>Figure: Adding an Anthropic model configuration, sped up</p></figcaption></figure>

1. In the sidebar, click **Models**, and then click **New Model**.
2. From the **Provider** list, choose a provider, such as **Anthropic**.
3. From the **Model** list, choose a model, such as `claude-sonnet-5-5`. To use a model that is not listed, type its name.
4. Leave **Name** empty to name the configuration after the model, and leave **Namespace** as `kagent`.
5. Under **Authentication**, leave **API key** selected, and enter your API key. kagent stores the key in a Kubernetes Secret that the controller creates.
6. Click **Create model**. The **Models** page lists the new configuration with its provider, its model, and the Secret that holds the key.
7. In the sidebar, click **Agents**, and open the edit form of the `personal-assistant` agent. Choose the new configuration, such as `kagent/claude-sonnet-5-5`, from the **Model configuration** list, and click **Save agent**.
{% endtab %}

{% tab title="YAML" %}
In the UI, kagent creates the Secret for you. From the command line, you create it yourself.

1. Create the Secret with the API key, and the model configuration.
2.  Apply the personal assistant again, with its `modelConfig` set to the new configuration.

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
            name: claude-sonnet-5-5
          systemPrompt: |-
            You are my personal assistant. Be friendly and concise. Help me plan my day, draft messages, and answer questions.
    EOF
    ```
{% endtab %}
{% endtabs %}

The agent reports **Ready** again once kagent has prepared it for the new model. A new conversation with the agent runs on the new model. To compare two models on the same task instead, keep the personal assistant on `default-model-config`, and create a second agent that uses the new configuration.

### Make the behavior reusable

The personal assistant keeps its behavior inline, so no other agent can use it. A shared **template** holds the same settings as an object of its own. Every agent that references the template gets its model, prompt, and tools, and a change to the template reaches all of them.

{% tabs %}
{% tab title="kagent UI" %}
<figure><img src="../.gitbook/assets/kagent ui agent template.gif" alt="The kagent UI creating an agent template named assistant-template, then an agent named team-assistant that references it"><figcaption><p>Figure: Creating a shared template and an agent that references it, sped up</p></figcaption></figure>

1. On the **Agents** page, click **New Template**.
2.  Fill in the template, and then click **Create template**.

    | Field                   | Value                                                                                                             |
    | ----------------------- | ----------------------------------------------------------------------------------------------------------------- |
    | **Name**                | `assistant-template`                                                                                              |
    | **Model configuration** | `kagent/default-model-config`                                                                                     |
    | **Description**         | `A friendly, concise assistant`                                                                                   |
    | **System prompt**       | `You are a personal assistant. Be friendly and concise. Help plan the day, draft messages, and answer questions.` |

    The template is listed on the **Templates** tab of the **Agents** page.
3. Click **New Agent**, and enter `team-assistant` in the **Name** field.
4. In the **Template** section, leave **Reference** selected, and choose `assistant-template` from the **Shared template** list.
5. Click **Create agent**, and then click **Refresh** until the agent is **Ready**.

The **Agents** list now shows both agents. The **Template** column reads `Inline` for `personal-assistant` and `assistant-template` for `team-assistant`.
{% endtab %}

{% tab title="YAML" %}
<details open>

<summary>The shared template, and the team-assistant agent that references it</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: AgentTemplate
metadata:
  name: assistant-template
  namespace: kagent
spec:
  description: A friendly, concise assistant
  modelConfig:
    name: default-model-config
  systemPrompt: You are a personal assistant. Be friendly and concise. Help plan the day, draft messages, and answer questions.
---
apiVersion: api.kagent.dev/v1alpha3
kind: Agent
metadata:
  name: team-assistant
  namespace: kagent
spec:
  harnessRef:
    name: kagent-default
  template:
    ref:
      name: assistant-template
EOF
```

</details>
{% endtab %}
{% endtabs %}

Both agents run on the `kagent-default` harness. A harness sets the runtime that compiles and runs a template, the image, and the worker pool that the agent’s sessions are scheduled on. `kagent install` also creates the `codex-default` and `claude-default` harnesses, which run a template on those runtimes. For the options, see <a href="../documentation/features/agents/agent-harness.md" target="_blank">Agent harness</a>.

### Verify the agents

1.  Check that both agents are ready.

    ```bash
    kubectl get agent personal-assistant team-assistant -n kagent
    ```

    Example output:

    ```console
    NAME                READY   AGE
    personal-assistant  True    2m
    team-assistant      True    2m
    ```
2.  Check that the model configuration and the shared template exist.

    ```bash
    kubectl get modelconfig claude-sonnet-5-5 -n kagent
    kubectl get agenttemplate assistant-template -n kagent
    ```
3. Send each agent a message, in the kagent UI or with `kagent agent invoke`. Both answer in the same friendly, concise style, from their own models.

### What you built

Two agents: a personal assistant that keeps its behavior inline and runs on a model from a second provider, and a team assistant that takes its behavior from a shared template. Along the way, you used these features:

| Feature                     | What you did                                                                                       | Read more                                                                      |
| --------------------------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Agents and inline templates | Created an agent whose model and prompt live in the Agent itself                                   | [About agents](../documentation/features/agents/about-agents.md)               |
| Sessions                    | Talked to the agent, in the UI or with the kagent CLI                                              | [Core concepts](../documentation/overview/core-concepts.md)                    |
| Model configurations        | Added a ModelConfig for a second provider, with its API key in a Secret, and moved the agent to it | [Configure models](../documentation/install-kagent/configure-model-providers/) |
| Shared AgentTemplates       | Moved the behavior into a template that several agents reference                                   | [Core concepts](../documentation/overview/core-concepts.md)                    |
| Harnesses                   | Ran both agents on the `kagent-default` harness                                                    | [Agent harness](../documentation/features/agents/agent-harness.md)             |

### Clean up

The next tutorials, such as [Add an MCP server](../documentation/tutorials/add-tools-and-skills/add-an-mcp-server.md) and [Schedule an agent](../documentation/tutorials/build-and-configure/schedule-an-agent.md), reuse the `personal-assistant` agent. Keep it if you go on to them, and keep the model configuration that it runs on.

1.  Delete the agent that references the template, and then the template.

    ```bash
    kubectl delete agent team-assistant -n kagent
    kubectl delete agenttemplate assistant-template -n kagent
    ```
2.  Optional: Delete the personal assistant, the model configuration, and the Secret that holds its API key. If you created the configuration in the UI, note the name of its Secret on the **Models** page first. The YAML tab names the Secret `claude-sonnet-5-5`.

    ```bash
    kubectl delete agent personal-assistant -n kagent
    kubectl delete modelconfig claude-sonnet-5-5 -n kagent
    kubectl delete secret claude-sonnet-5-5 -n kagent
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Add an MCP server</strong></td><td>Give the personal assistant a weather tool.</td><td><a href="../documentation/tutorials/add-tools-and-skills/add-an-mcp-server.md">add-an-mcp-server.md</a></td></tr><tr><td><strong>Schedule an agent</strong></td><td>Run the personal assistant automatically.</td><td><a href="../documentation/tutorials/build-and-configure/schedule-an-agent.md">schedule-an-agent.md</a></td></tr><tr><td><strong>Human in the loop</strong></td><td>Make an agent ask before it runs a tool.</td><td><a href="../documentation/tutorials/build-and-configure/human-in-the-loop.md">human-in-the-loop.md</a></td></tr></tbody></table>

For more use cases and tutorials, see [Tutorials](../documentation/tutorials/).

[Overview](../documentation/overview/)[Plugin for AI assistants](plugin-for-ai-assistants.md)
