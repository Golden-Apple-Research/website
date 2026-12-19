---
description: >-
  Deploy and manage Serverless endpoints using the Runpod console or REST API.
  Review configuration and operations guidance for Runpod Serverless.
---

# Overview

Endpoints are the foundation of Runpod Serverless, serving as the gateway for deploying and managing your [Serverless workers](overview-6.md). Each endpoint provides a unique URL that accepts [HTTP requests](send-api-requests.md), processes them using your [handler function](overview-5.md), and returns results.

## Send requests <a href="#r_4aimndq6lkn4t9" id="r_4aimndq6lkn4t9"></a>

Learn how to send requests to your endpoints.

## Endpoint settings <a href="#r_8aimndq6lkn4t9" id="r_8aimndq6lkn4t9"></a>

Configure scaling, timeouts, and GPU selection.

## Job states <a href="#r_caimndq6lkn4t9" id="r_caimndq6lkn4t9"></a>

Monitor job status and metrics.

## Model caching <a href="#r_gaimndq6lkn4t9" id="r_gaimndq6lkn4t9"></a>

Reduce cold starts with cached models.

## Endpoint types <a href="#endpoint-types" id="endpoint-types"></a>

|                       | Queue-based                                | Load balancing                |
| --------------------- | ------------------------------------------ | ----------------------------- |
| **Processing**        | Requests queued and processed sequentially | Direct HTTP access to workers |
| **Execution modes**   | Async (`/run`) or sync (`/runsync`)        | Custom HTTP endpoints         |
| **Retries**           | Automatic retries on failure               | No automatic retries          |
| **Handler required?** | Yes                                        | No (use any HTTP framework)   |
| **Best for**          | Batch jobs, guaranteed execution           | Real-time apps, streaming     |

Learn more about [load balancing endpoints](overview-9.md).

## Create an endpoint <a href="#create-an-endpoint" id="create-an-endpoint"></a>

Before creating an endpoint, ensure you have a [handler function](overview-5.md) and [Dockerfile](create-a-dockerfile.md).

{% tabs %}
{% tab title="Web" %}
1. Navigate to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a> and click **New Endpoint**.
2. Choose your deployment path:
   * **Hello World**: Runpod forks a starter worker template into a new GitHub repo in your account. Choose Queue-based or Load balancing, then click **Deploy**.
   * **Hugging Face LLM**: Search for any text-generation model on Hugging Face (for example, type “Gemma” to find Gemma 4), select it, and click **Create Endpoint**. Runpod deploys a vLLM endpoint for you. Models marked **Overdrive** get tuned serving settings automatically. See [Overdrive](overdrive.md).
   * **Docker**: Deploy from a container image. Select a saved Serverless template to fill in the container configuration automatically, or skip the template and enter an image name manually. See [Deploy from Docker](deploy-workers-from-docker-hub.md).
   * **GitHub**: Select a repository, filtering by code owner if needed. Runpod checks for a Dockerfile and runs a background check on your handler: queue-based endpoints check for handler files, and load balancing endpoints check for a `/ping` path. See [Deploy from GitHub](deploy-workers-from-github.md).
   * **Hub**: Opens the Hub browser, where you can browse and deploy prebuilt workers. This replaces the previous “Ready-to-Deploy Repos” option. See [Hub overview](https://docs.runpod.io/hub/overview).
   * **Flash**: A guided setup flow for [Flash](https://docs.runpod.io/flash/overview) that walks you through installing the SDK, initializing your project, and sending your first command. Steps complete automatically as you progress.
3. For the GitHub, Docker, and Hello World paths, configure your endpoint before deploying:
   * **Endpoint name** and **type** ([Queue-based](https://docs.runpod.io/flash/create-endpoints#queue-based-endpoints) or [Load balancing](https://docs.runpod.io/flash/create-endpoints#load-balanced-endpoints))
   * **GPU** configuration and worker scaling
   * **Model** (optional): Enter a Hugging Face URL for [cached models](cached-models.md)
   * **Environment variables** and container configuration. See [environment variables](environment-variables-1.md).
4. Click **Deploy Endpoint**.
{% endtab %}

{% tab title="REST API" %}
```
curl --request POST \
  --url https://api.runpod.io/v2/serverless \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "my-endpoint",
    "templateId": "30zmvf89kd",
    "type": "QUEUE",
    "gpu": {"pools": ["ADA_24"], "count": 1},
    "workers": {"min": 0, "max": 3, "idleTimeout": 5},
    "scaling": {"type": "QUEUE_DELAY", "queueDelay": 4}
  }'
```

REST v2 endpoints select GPU pools, not individual GPU types. The `ADA_24` pool holds the RTX 4090. Pools can include more than one card, so check the `pool` field in the [GPU catalog](https://docs.runpod.io/api-reference-v2/catalog/list-gpu-types), and use `gpu.excludedTypes` to leave out cards you don’t want. See the [Create a Serverless endpoint reference](https://docs.runpod.io/api-reference-v2/serverless/create-a-serverless-endpoint) for all parameters.
{% endtab %}
{% endtabs %}

{% hint style="success" %}
In the console, optimize cost and availability by specifying multiple GPU types in priority order. For REST v2, list multiple `gpu.pools` to make more GPU capacity available.
{% endhint %}

After deployment, your endpoint displays a unique API URL: `https://api.runpod.ai/v2/{endpoint_id}/`

## Edit an endpoint <a href="#edit-an-endpoint" id="edit-an-endpoint"></a>

1. Navigate to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a>.
2. Click the three dots on your endpoint → **Edit Endpoint**.
3. Update [endpoint settings](endpoint-settings.md) and click **Save Endpoint**.

Changes to GPU types or worker counts may require restarting active workers.

## Delete an endpoint <a href="#delete-an-endpoint" id="delete-an-endpoint"></a>

1. Navigate to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a>.
2. Click the three dots on your endpoint → **Delete Endpoint**.
3. Type the endpoint name to confirm.

{% hint style="warning" %}
Deleting an endpoint permanently removes all configuration, logs, and job history.
{% endhint %}

Last modified on December 11, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/endpoints/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/endpoints/overview" target="_blank">Raise issue</a>
