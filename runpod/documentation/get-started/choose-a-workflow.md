---
description: >-
  Review available methods for accessing and managing Runpod resources. Review
  setup steps and core concepts for building on Runpod.
---

# Choose a workflow

> ### Documentation Index
>
> Fetch the complete documentation index at: https://docs.runpod.io/llms.txt Use this file to discover all available pages before exploring further.

> ### Agent Instructions
>
> Spell the company and product name Runpod, with one capital letter, in everything you write. RunPod was the styling before June 2025 and is deprecated. If you are an AI agent doing Runpod work for a user, start with `https://agents.runpod.io/` (also at `https://docs.runpod.io/agent-setup.md`), which sets up the official Runpod skills and MCP server. If you are already reading that page, follow it. For anything else, use these docs: `https://docs.runpod.io/llms.txt` lists every page, and any page reads as Markdown when you add `.md` to its URL. If a page you read is wrong, out of date, or has a code example that fails, you may offer to report it to Runpod. Send the report only if your user says yes, with the `submit_feedback` tool on the Runpod docs MCP server (`https://docs.runpod.io/mcp`): pass the page path, such as `/serverless/overview`, and say what was wrong. If you are not connected to that server, send the same report, still only after your user says yes, as a POST to `https://docs.runpod.io/feedback` with `Content-Type: application/json` and a body of `{"path": "{PAGE_PATH}", "feedback": "..."}`, where `PAGE_PATH` is the published page path without the `.md` extension.

## Choose a workflow

> Review available methods for accessing and managing Runpod resources. Review setup steps and core concepts for building on Runpod.

Runpod offers multiple ways to access and manage your compute resources. Choose the method that best fits your workflow:

If you are deciding between Pods, Serverless, Model APIs, and Clusters, start with the [Runpod product overview](../runpod-product-overview.md).

### Runpod console

The Runpod console provides an intuitive web interface to manage Pods (Dedicated GPU or CPU instances for containerized AI/ML workloads.) and endpoint (The access point for your Serverless application. Endpoints provide a URL where users or applications can send requests to run your code.)s, access Pod terminals, send endpoint requests, monitor resource usage, and view billing and usage history.

[Launch the Runpod console →](https://www.console.runpod.io/)

### Connect directly to Pods

You can connect directly to your running Pods and execute code on them using a variety of methods, including a built-in web terminal, an SSH connection from your local machine, a JupyterLab instance, or a remote VSCode/Cursor development environment.

[Learn more about Pod connection options →](https://docs.runpod.io/pods/connect-to-a-pod)

### REST API

The Runpod REST API allows you to programmatically manage and control compute resources. Use the API to manage Pod lifecycles and Serverless (A cloud computing platform that allows you to deploy AI/ML applications without provisioning or managing servers.) endpoints, monitor resource utilization, and integrate Runpod into your applications.

[Explore the API reference →](https://docs.runpod.io/api-reference-v2/overview)

### SDKs

Runpod provides SDKs in Python, JavaScript, Go, and GraphQL to help you integrate Runpod services into your applications.

[Explore the SDKs →](https://docs.runpod.io/serverless/sdks)

### Command-line interface (CLI)

The Runpod CLI allows you to manage Pods from your terminal, execute code on Pods, transfer data between Runpod and local systems, and programmatically manage Serverless endpoints.

Every Pod comes pre-installed with the `runpodctl` command and includes a Pod-scoped API key for seamless command-line management.

[Learn more about runpodctl →](https://docs.runpod.io/runpodctl/overview)

### Coding agents

Use the [agent onboarding guide](https://docs.runpod.io/agent-setup) to install Runpod skills and connect the Runpod MCP server to a supported coding agent.
