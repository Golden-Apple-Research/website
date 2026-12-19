# Create a prompt library

## Create a prompt library

Create a library of reusable prompt fragments in the kagent UI.

## Create a prompt library

Create a library of reusable prompt fragments in the kagent UI.

### About this tutorial

A prompt library is a named set of prompt fragments, such as a tone of voice or a list of safety rules. Agents include a fragment by its key, so the text lives in one place and a change reaches every agent that uses it. kagent installs one library, `kagent-builtin-prompts`. In this tutorial, you create your own in the kagent UI. For how an agent’s prompt is built, see [System prompts](../../features/agents/system-prompts.md).

**Time:** about 10 minutes.

### Before you begin

1. [Install kagent](../../install-kagent/).

### Create the library

Follow each step in the kagent UI, or apply the same resources as YAML from the command line. The tab that you pick applies to every step on the page.

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then create the library.

<figure><img src="../../../.gitbook/assets/kagent ui prompt library.gif" alt="The kagent UI creating a prompt library named assistant-prompts with two fragments"><figcaption><p>Figure: Creating a prompt library with two fragments, sped up</p></figcaption></figure>

1. In the sidebar, click **Prompts**, and then click **New Library**.
2. In the **Name** field, enter `assistant-prompts`. Leave the **Namespace** as `kagent`.
3.  Click **Add fragment**, and enter a key and the fragment text.

    | Key    | Fragment text                                                      |
    | ------ | ------------------------------------------------------------------ |
    | `tone` | `Be friendly and concise. Use plain language and short sentences.` |
4.  Click **Add fragment** again, and add a second fragment.

    | Key            | Fragment text                                                           |
    | -------------- | ----------------------------------------------------------------------- |
    | `safety-rules` | `Never share personal data. Say so when you are not sure of an answer.` |

    Beside each fragment, the form shows the tag that pulls the fragment into a prompt, such as `{{ include "assistant-prompts/tone" }}`.
5. Click **Create library**. The **Prompts** page lists the library with its keys.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository. A prompt library is a ConfigMap with the `kagent.dev/prompt-library` label, and each fragment is one key.

<details open>

<summary>The assistant-prompts library</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: v1
kind: ConfigMap
metadata:
  name: assistant-prompts
  namespace: kagent
  labels:
    kagent.dev/prompt-library: "true"
data:
  tone: Be friendly and concise. Use plain language and short sentences.
  safety-rules: Never share personal data. Say so when you are not sure of an answer.
EOF
```

</details>
{% endtab %}
{% endtabs %}

### Use a fragment in an agent

kagent stores a library as a ConfigMap of the same name, in the namespace that you chose. An agent can use it in two ways.

{% tabs %}
{% tab title="kagent UI" %}
* **As the whole system prompt:** In the template form, set **System prompt** to **Read from a ConfigMap**, so that the prompt comes from one key of the library.
* **As part of a prompt:** List the library as a data source of the template, and place the `include` tag where the fragment belongs. For the YAML, see <a href="../../features/agents/system-prompts.md#template-the-prompt" target="_blank">Template the prompt</a>.
{% endtab %}

{% tab title="YAML" %}
* **As the whole system prompt:** Set `systemPromptFrom` in the template to the library and one of its keys. For the YAML, see <a href="../../features/agents/system-prompts.md#store-the-prompt-in-a-configmap" target="_blank">Store the prompt in a ConfigMap</a>.
* **As part of a prompt:** List the library in `dataSources`, and place the `include` tag where the fragment belongs. For the YAML, see <a href="../../features/agents/system-prompts.md#template-the-prompt" target="_blank">Template the prompt</a>.
{% endtab %}
{% endtabs %}

### Verify the library

1.  Check that kagent stored the library as a labeled ConfigMap.

    ```bash
    kubectl get configmap -n kagent -l kagent.dev/prompt-library=true
    ```

    The output lists `assistant-prompts`, beside the built-in `kagent-builtin-prompts` library.
2.  Read one fragment back.

    ```bash
    kubectl get configmap assistant-prompts -n kagent -o jsonpath='{.data.tone}'
    ```

    Example output:

    ```console
    Be friendly and concise. Use plain language and short sentences.
    ```

### What you built

A prompt library with two fragments that any agent in the namespace can include. Along the way, you used these features:

| Feature           | What you did                                              | Read more                                                                          |
| ----------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Prompt libraries  | Stored reusable prompt fragments in one labeled ConfigMap | [System prompts](../../features/agents/system-prompts.md)                          |
| Prompt templating | Saw the `include` tag that pulls a fragment into a prompt | [Template the prompt](../../features/agents/system-prompts.md#template-the-prompt) |

### Clean up

1.  Delete the library. If an agent still includes one of its fragments, change that agent first.

    ```bash
    kubectl delete configmap assistant-prompts -n kagent
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>System prompts</strong></td><td>Write, store, and template the prompt of an agent.</td><td><a href="../../features/agents/system-prompts.md">system-prompts.md</a></td></tr><tr><td><strong>Schedule an agent</strong></td><td>Run your agent automatically.</td><td><a href="schedule-an-agent.md">schedule-an-agent.md</a></td></tr></tbody></table>

[Schedule an agent](schedule-an-agent.md)
