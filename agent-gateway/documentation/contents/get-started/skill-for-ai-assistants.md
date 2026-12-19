# Skill for AI assistants

Verified : Automated tests passed for: End-to-end run: Every step ran in a fresh test environment and the results were checked.

Install a skill that teaches your AI coding assistant, such as Claude Code or Codex, to set up, configure, and verify the agentgateway Kubernetes controller and Gateway API for you.

Let your AI coding assistant set up agentgateway for you. Unlike the other getting-started guides, this guide does not route traffic through agentgateway to an AI backend. Instead, you install a skill: a packaged set of instructions that teaches your assistant, such as Claude Code or Codex, how to install, configure, and troubleshoot agentgateway for your edition and deployment mode.

After you install the skill, your assistant reads the current public documentation, inspects your actual runtime, and verifies the behavior that you request.

**Target: OSS Kubernetes controller and Gateway API.** Work in the selected cluster through its existing Helm or GitOps owner. For host/container deployment or standalone configuration hosted with Helm, use the [standalone skill guide](https://agentgateway.dev/docs/standalone/latest/documentation/quickstart/ai-assistant/).

{% hint style="info" %}
These skills are a preview. Review generated changes and verify them in your environment. To set up agentgateway yourself instead, follow the other [getting-started guides](./).
{% endhint %}

## Why use a skill?

The skill gives your assistant a repeatable workflow: identify the deployment, retrieve applicable documentation, make the requested change, and check the result. It separates configuration generation from a running deployment and keeps OSS and Enterprise capabilities explicit.

It has no fixed gateway release requirement or expiry date. Your assistant discovers the actual runtime and selects the corresponding documentation and schemas. A new gateway release does not require a new skill release. Public documentation and workshops provide the source material; no Solo account or internal support tools are needed. Public <a href="https://search.solo.io/" target="_blank">Solo documentation search</a> is optional.

Installing a skill adds instructions to your assistant. Gateway changes happen when you request them, through the assistant’s existing tools and permissions.

## Before you begin

Use Claude Code, Codex, or another assistant that can load a complete `SKILL.md` folder. Setup needs file/shell access to the selected environment and access to public HTTPS documentation. Choose your provider and credential source; keep secret values out of prompts.

Identify the cluster context, gateway and controller namespaces, and existing Helm/GitOps owner. Have the necessary cluster access, `kubectl`, and Helm available. Provider credentials must work inside the proxy workload; credentials on the operator’s workstation are separate.

## Install and load the skill

From your project directory, use a current Node.js LTS to install the selected skill from agentgateway.dev. Review the installer’s proposed changes. The commands follow the website’s current skill content; there is no skill or gateway version to bump. You can also install from <a href="https://github.com/agentgateway/website/tree/main/skills" target="_blank">the source repository</a> when working on the skill itself.

{% tabs %}
{% tab title="Claude Code" %}
```sh
npx skills add https://agentgateway.dev --skill agentgateway-oss-kubernetes --agent claude-code --project -y
```
{% endtab %}

{% tab title="Codex CLI" %}
```sh
npx skills add https://agentgateway.dev --skill agentgateway-oss-kubernetes --agent codex --project -y
```
{% endtab %}

{% tab title="Other assistants" %}
Use your client’s identifier from the <a href="https://github.com/vercel-labs/skills" target="_blank">skills installer</a>, or install the complete ZIP in its documented skill directory. A client must load relative references as well as `SKILL.md`.
{% endtab %}
{% endtabs %}

The `--project` flag installs the skill into the current project and the `-y` flag skips the installer’s confirmation prompts. For a personal installation across projects, replace `--project` with `-g`. Codex uses `.agents/skills`, which other compatible assistants can also discover.

### ZIP alternative

Download the [current agentgateway-oss-kubernetes package](https://agentgateway.dev/downloads/agent-skills/current/agentgateway-oss-kubernetes.zip). [Checksums and content fingerprints](https://agentgateway.dev/downloads/agent-skills/current/manifest.json) identify the exact contents without dates or release numbers. Extract the whole folder, including `references/`, `scripts/`, and `package.json`.

{% tabs %}
{% tab title="Claude Code" %}
```sh
mkdir -p .claude/skills
unzip -n "$HOME/Downloads/agentgateway-oss-kubernetes.zip" -d .claude/skills
```
{% endtab %}

{% tab title="Codex CLI" %}
```sh
mkdir -p .agents/skills
unzip -n "$HOME/Downloads/agentgateway-oss-kubernetes.zip" -d .agents/skills
```
{% endtab %}

{% tab title="Other assistants" %}
Copy the complete `agentgateway-oss-kubernetes` directory into your client’s documented project skill location. Manual extraction needs no Node.js.
{% endtab %}
{% endtabs %}

For an existing installation, use the update instructions below instead of merging files into an older folder.

### Load and check the skill

Open your assistant in the project and enter the following at its prompt:

{% tabs %}
{% tab title="Claude Code" %}
```
/agentgateway-oss-kubernetes Identify your edition, deployment mode, content fingerprint, and documentation sources. Do not change the deployment yet.
```
{% endtab %}

{% tab title="Codex CLI" %}
```
$agentgateway-oss-kubernetes Identify your edition, deployment mode, content fingerprint, and documentation sources. Do not change the deployment yet.
```
{% endtab %}

{% tab title="Other assistants" %}
Select `agentgateway-oss-kubernetes` through your client’s skill mechanism and ask it to identify the same information.
{% endtab %}
{% endtabs %}

If discovery fails, check that the skill directory directly contains `SKILL.md` and start a new session in that project.

## Set up your first provider

Choose the provider you use. The assistant should resolve missing target/provider inputs, preserve existing configuration, run one bounded request, and return the verified API endpoint and protected UI access path. A test request can incur normal provider charges.

**OpenAI**

```
Set up agentgateway in my selected deployment environment for OpenAI.
Use my chosen model and existing provider secret source; ask for either if missing.
Preserve the configuration owner. Verify a request through the gateway and show
me the reachable API endpoint, protected UI access path, and rollback commands.
```

**Gemini through Vertex AI**

```
Connect Gemini through Google Cloud Vertex AI in my selected deployment environment.
Confirm the Google Cloud project, region/location, model, and workload identity or ADC.
Use Vertex AI authentication, rather than a Gemini Developer API key.
Verify a request from the actual gateway workload and show API and UI access details.
```

**Amazon Bedrock**

```
Connect my Bedrock models in the selected deployment environment.
Confirm AWS region, model or inference-profile IDs, and the gateway's IAM identity.
Verify a request through the gateway and return the reachable API endpoint,
protected UI access path, and stop or rollback commands for these changes.
```

For preparation only, begin with “Prepare the files without deploying or starting anything.” If access or credentials are missing, the assistant should finish independent preparation and identify the checks it could not perform.

## Check versions and behavior

Ask the assistant to inspect the actual gateway version before validating configuration. In controller mode it also checks the deployed controller, proxy images, and CRDs. The skill has no maintained release allowlist. It uses the discovered runtime to choose documentation and validation methods, preserving your existing deployment version.

The optional bundled helpers need Python 3.10+. They inspect package integrity/runtime evidence, classify captured MCP tool responses, and check controlled masking examples. Results distinguish a passed check, failure, and an inconclusive result. Neither a version observation nor valid YAML proves a working deployment.

## Continue with your own tasks

**Independent identities and budgets**

```
Give five agents separate identities and a $10 budget each per fixed 24-hour window.
Check what my edition and deployment mode can enforce. Verify independent accounting,
model prices, persistence, and a bounded enforcement test. Keep credentials out of chat.
If the requested dollar enforcement is unavailable, explain the gap before choosing an alternative.
```

Standalone and controller cost-control surfaces can differ. A token quota is not an exact dollar allowance, and post-response charging/concurrent requests can overshoot a threshold. Consult the current budget documentation for your deployment before relying on enforcement.

**JWT identity and MCP code mode**

```
I want budgets tied to authenticated JWT identities and MCP code mode.
Check native OSS support for each requirement in this deployment. Distinguish
claim-keyed token limits from dollar enforcement. Keep implementation OSS and
explain any relevant Enterprise capability with a public source.
```

A relevant Enterprise availability note is informational. It does not change editions or install licensed components. The skill checks capabilities separately rather than treating all JWT or MCP features as Enterprise-only.

**Troubleshooting**

```
Requests through my gateway fail. Inspect the actual runtime and configuration,
identify the failed layer, make the smallest authorized correction, and verify it.
Preserve unrelated settings and report any remaining unrun checks.
```

## Update, remove, or share

For repository installations, inspect installed packages and update the selected skill:

```sh
npx skills list --json
npx skills update agentgateway-oss-kubernetes --project
```

Back up local customizations outside skill directories first: updates can replace them. Start a new assistant session afterward. Use `--global` instead of `--project` for an intentional personal installation.

For manual ZIP installations, download the current ZIP and replace the complete folder after backing it up. Keep its content fingerprint with any bug report. Sharing that ZIP gives another person the same reviewed instructions without requiring a repository commit.

```sh
npx skills remove agentgateway-oss-kubernetes
```

This removes the selected skill across project clients. Client-specific removal can leave `.agents/skills` present because several clients share it. Removing a skill does not stop a gateway or remove its configuration, credentials, resources, or accounting data.

For feedback, <a href="https://github.com/agentgateway/website/issues/new" target="_blank">open a website issue</a> with the content fingerprint, assistant/runtime information, deployment mode, sanitized request, and observed result. Keep credentials and customer data out of the report.

[Install agentgateway](install-agentgateway.md)
