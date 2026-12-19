---
description: >-
  Package your handler function for deployment. Review setup, configuration,
  deployment, and operations guidance for Runpod Serverless.
---

# Overview

Workers are containerized environments that run your code on Runpod Serverless.

## Deployment workflow <a href="#deployment-workflow" id="deployment-workflow"></a>

After creating your [handler function](overview-5.md), package it into a Docker image and deploy it to an endpoint: 1

Create a Dockerfile

Package your handler function and all its dependencies [into a Docker image](create-a-dockerfile.md).2

Deploy to an endpoint

Push your image and create an endpoint using one of two methods:

* [Deploy from Docker Hub](deploy-workers-from-docker-hub.md): Build locally and push to a container registry.
* [Deploy from GitHub](deploy-workers-from-github.md): Auto-build and deploy directly from your repository.

## Model deployment <a href="#model-deployment" id="model-deployment"></a>

To deploy workers with AI/ML models, follow this order of preference:

1. [**Use cached models**](cached-models.md): For models on Hugging Face (public or gated), this is the recommended approach. Cached models provide the fastest cold starts and persist across worker restarts.
2. [**Bake the model into your Docker image**](create-a-dockerfile.md#including-models-and-files): For private models not on Hugging Face, embed them directly in your container image. This increases image size and initialization time, but ensures the model is stored directly on machine disk before the worker starts, so it’s ready to serve requests quickly after billing begins.
3. [**Use network volumes**](https://docs.runpod.io/storage/network-volumes): For development workflows or very large models (500GB+), store models on a network volume. Reading from network volume will occur after a worker starts running and billing begins, and will be slower than reading cached or baked models directly from machine disk. However, worker initialization time will be faster, and changes to the underlying image will not require rebuilding and repushing the image with the model artifact, making it faster to iterate during development.

## Worker types <a href="#worker-types" id="worker-types"></a>

Workers can run in two modes depending on your latency and cost requirements:

* **Active workers** run continuously (24/7) and are always ready to process requests instantly. They eliminate cold starts entirely, making them ideal for latency-sensitive or high-traffic applications.
* **Flex workers** scale dynamically based on demand, scaling down to zero when there are no requests. They incur cold starts when scaling up but cost nothing when not in use, making them ideal for variable or sporadic workloads.

The system may also spin up **extra workers** during traffic spikes when Docker images are cached on hosts (default: 2).

## Worker lifecycle <a href="#worker-lifecycle" id="worker-lifecycle"></a>

A worker is always either **scaled down** or **running**. Billing follows that split: a worker is billed only while it is running.

1. **Scaled down**: Runpod prepares workers ahead of time on a host machine by pulling your image and downloading [cached models](cached-models.md). No container is running for you, so nothing is billed.
2. **Cold start**: When a request needs a worker, Runpod starts one and billing begins. Your container starts and your handler loads its model. The cold start ends when the handler is ready to take its first job.
3. **Processing**: The worker runs jobs from the queue back to back.
4. **Waiting**: When the queue is empty, the worker waits for the next job for up to the [idle timeout](endpoint-settings.md#idle-timeout). It is still running and still billed. A new job during this window starts immediately with no cold start.
5. **Scale down**: If no job arrives before the idle timeout expires, the worker stops and billing stops. With [FlashBoot](endpoint-settings.md#flashboot), Runpod tries to keep the stopped worker in a state that restarts faster.

[Active workers](overview-6.md#worker-types) skip step 5. They stay running, and billed, even when they have no jobs.

{% hint style="info" %}
The console state **Idle** means the worker has shut down and is not billed. The [idle timeout](endpoint-settings.md#idle-timeout), is the period a worker stays running after a job finishes, waiting to pick up the next one. During this period, the worker is still billed and shows as **Running** in the console.
{% endhint %}

## Worker states <a href="#worker-states" id="worker-states"></a>

The **Workers** tab shows each worker in one of these states:

| State            | Description                                                                                             | Billed |
| ---------------- | ------------------------------------------------------------------------------------------------------- | ------ |
| **Initializing** | Scaled down. Runpod is pulling the image or downloading cached models on the host.                      | No     |
| **Idle**         | Scaled down and ready to start. The image and cached models are on the host.                            | No     |
| **Running**      | Started. Covers the cold start, processing jobs, and waiting during the idle timeout.                   | Yes    |
| **Throttled**    | Scaled down. The host’s GPUs are in use by other workloads, so this worker can’t start there right now. | No     |
| **Unhealthy**    | The worker crashed or failed to initialize. Runpod retries it with increasing delays for up to 7 days.  | No     |

A worker marked **Outdated** in the version column is running an older version of your endpoint. Runpod replaces it with a worker on the latest version. It is billed while it is running, like any other worker. Image pulls are normally done while a worker is scaled down. If a worker starts before its image is on the host, the pull happens during the cold start and is billed. See [compute cost breakdown](pricing-2.md#compute-cost-breakdown).

{% hint style="info" %}
If an endpoint repeatedly produces unhealthy workers, Runpod automatically scales it down; see [My endpoint was scaled down unexpectedly](troubleshooting-1.md#my-endpoint-was-scaled-down-unexpectedly).
{% endhint %}

View worker states in the **Workers** tab of your endpoint in the <a href="https://www.console.runpod.io/serverless" target="_blank">Runpod console</a>.

## Max worker limits <a href="#max-worker-limits" id="max-worker-limits"></a>

Your account has a worker limit: the highest total of max workers (flex + active combined) across all your endpoints. To raise the limit, your account balance must meet the minimum for the next tier:

| Balance | Max workers |
| ------- | ----------- |
| Default | 5           |
| $100+   | 10          |
| $200+   | 20          |
| $300+   | 30          |
| $500+   | 40          |
| $700+   | 50          |
| $900+   | 60          |

To raise your limit, go to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a> of the Runpod console and upgrade your total workers. The limit does not go up automatically when you add funds. Each upgrade moves you to the highest tier your balance qualifies for. The balance requirement is a one-time check, not a charge or a hold:

* Runpod checks your balance only at the moment you upgrade.
* After you upgrade, the new limit is permanent. It does not go down if your balance later drops below the tier minimum.
* You can spend the balance as normal after you upgrade.

{% hint style="info" %}
These tiers apply to personal and team accounts. If your account belongs to an organization, the organization’s worker limit applies instead, and Runpod sets it.
{% endhint %}

The worker limit is separate from your [usage tier](https://docs.runpod.io/accounts-billing/usage-tiers), which limits how many GPUs and vCPUs your account can run at once. Running workers count toward those limits, so an endpoint stops scaling up when your account reaches its GPU or vCPU concurrency limit, even if its max workers setting is higher. Need more than 60 workers? <a href="https://www.runpod.io/contact" target="_blank">Contact support</a>.

## Best practices <a href="#best-practices" id="best-practices"></a>

| Practice                                      | Benefit                               |
| --------------------------------------------- | ------------------------------------- |
| [Optimize image size](create-a-dockerfile.md) | Faster downloads, reduced cold starts |
| [Use model caching](cached-models.md)         | Fastest cold starts                   |
| [Test locally first](local-testing.md)        | Catch issues before deployment        |
| [Use logs and SSH](monitor-logs.md)           | Debug and optimize effectively        |

Last modified on December 9, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/workers/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/workers/overview" target="_blank">Raise issue</a>
