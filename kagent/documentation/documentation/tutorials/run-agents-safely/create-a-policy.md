# Create a policy

## Create a policy

Create an egress policy in the kagent UI and attach it to an agent, so that the agent can call an external API.

## Create a policy

Create an egress policy in the kagent UI and attach it to an agent, so that the agent can call an external API.

### About this tutorial

An agent runs in a sandbox that cannot reach arbitrary hosts. It can always reach its model and its registered MCP servers. For any other HTTP or HTTPS host, you list the host in an egress policy, and attach the policy to the agent. In this tutorial, you allow an agent to reach the GitHub API, as you would for an agent that reads issues or pull requests.

For how the egress gateway enforces a policy, see [Egress policies](../../features/egress-policies.md) and [Core concepts](../../overview/core-concepts.md).

**Time:** about 5 minutes.

### Before you begin

1. Complete [Build your first agent](../../../get-started/build-your-first-agent.md), so that you have an agent to attach the policy to. The steps use its `personal-assistant` agent. Any agent works.

### Create the policy

Follow each step in the kagent UI, or apply the same resources as YAML from the command line. The tab that you pick applies to every step on the page.

{% tabs %}
{% tab title="kagent UI" %}
Open the kagent UI.

```bash
kagent dashboard
```

The command forwards the UI to `http://localhost:8082` and opens it in your browser. Leave it running while you work. When the command cannot open a browser, open `http://localhost:8082` yourself.

Then create the policy.

<figure><img src="../../../.gitbook/assets/kagent ui egress policy.gif" alt="The kagent UI creating an egress policy named github-api and attaching it to the personal-assistant agent"><figcaption><p>Figure: Creating an egress policy and attaching it to the agent, sped up</p></figcaption></figure>

1. In the sidebar, click **Policies**, and then click **Create egress policy**.
2. In the **Name** field, enter `github-api`. Leave the **Namespace** as `kagent`.
3. Under **Destination 1**, in the **Origin** field, enter `https://api.github.com`. An origin is a scheme, a host, and an optional port, without a path. A value such as `https://*.example.com` matches one level of subdomain.
4. Leave **Authentication** set to **None**. To have the gateway add a credential to each request, so that the agent never sees it, choose **Secret key** instead.
5. Click **Create policy**. The page of the policy lists its destinations and, under **Used by**, the agents that list it.
{% endtab %}

{% tab title="YAML" %}
Every step in the kagent UI creates Kubernetes resources. Apply the same resources from the command line instead, for example to keep them in a Git repository.

<details open>

<summary>The github-api egress policy</summary>

```yaml
kubectl apply -f - <<EOF
apiVersion: api.kagent.dev/v1alpha3
kind: EgressPolicy
metadata:
  name: github-api
  namespace: kagent
spec:
  destinations:
    - origin: https://api.github.com
EOF
```

</details>
{% endtab %}
{% endtabs %}

### Attach the policy to your agent

{% tabs %}
{% tab title="kagent UI" %}
1. In the sidebar, click **Agents**. In the row of the `personal-assistant` agent, click the edit icon.
2. From the **Egress policies** list at the end of the form, choose `github-api`.
3. Click **Save agent**, and wait for the agent to return to **Ready**.
{% endtab %}

{% tab title="YAML" %}
<details open>

<summary>The personal-assistant agent, with the policy attached</summary>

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
  egressPolicyRefs:
    - name: github-api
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
{% endtab %}
{% endtabs %}

The agent can now send requests to `https://api.github.com`. Requests to hosts that no policy lists are still blocked.

### Verify the policy

1.  Check that kagent applied the policy to the agent.

    ```bash
    kubectl get agent personal-assistant -n kagent \
      -o jsonpath='{range .status.conditions[?(@.type=="EgressPoliciesApplied")]}{.status} {.reason}: {.message}{end}'
    ```

    Example output:

    ```console
    True Applied: All requested egress grants are admitted
    ```
2.  Check that the agent is ready.

    ```bash
    kubectl get agent personal-assistant -n kagent
    ```

    The `READY` column shows `True`.

### What you built

An agent that can reach one external API, while every other host stays blocked. Along the way, you used these features:

| Feature                 | What you did                           | Read more                                            |
| ----------------------- | -------------------------------------- | ---------------------------------------------------- |
| Egress policies         | Listed an origin that agents may reach | [Egress policies](../../features/egress-policies.md) |
| Agent egress references | Attached the policy to one agent       | [Egress policies](../../features/egress-policies.md) |

### Clean up

1. Detach the policy from the agent. In the kagent UI, edit `personal-assistant`, clear `github-api` from the **Egress policies** list, and click **Save agent**. If you applied the YAML, reapply the agent without `egressPolicyRefs`.
2.  Delete the policy.

    ```bash
    kubectl delete egresspolicy github-api -n kagent
    ```

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Egress policies</strong></td><td>Read how policies, credentials, and the egress gateway work.</td><td><a href="../../features/egress-policies.md">egress-policies.md</a></td></tr><tr><td><strong>Schedule an agent</strong></td><td>Run your agent automatically.</td><td><a href="../build-and-configure/schedule-an-agent.md">schedule-an-agent.md</a></td></tr></tbody></table>

[Agent Substrate](agent-substrate.md)[Block PII in an agent's model requests](block-pii-in-an-agents-model-requests.md)
