---
description: >-
  Understand how Runpod rolls out Serverless endpoint updates without downtime,
  including worker replacement, version tracking, and rollback behavior.
---

# Rolling releases

When you update an endpoint’s Docker image or configuration, Runpod deploys the change as a rolling release. Workers are replaced progressively rather than all at once, so your endpoint continues to handle requests throughout the update.

## When a rolling release happens <a href="#when-a-rolling-release-happens" id="when-a-rolling-release-happens"></a>

A rolling release starts automatically whenever you save a change to an endpoint that has active workers. This includes:

* Updating the Docker image (for example, pushing a new image version and saving the endpoint)
* Changing any endpoint configuration setting that requires workers to restart

## How it works <a href="#how-it-works" id="how-it-works"></a>

When a rolling release starts, Runpod distinguishes between workers that are processing a job and workers that are not. **Workers without a job** on the old version, whether scaled down or running and waiting for work, are terminated immediately and replaced with new workers running the updated image. **Workers processing a job** are allowed to finish their current job. Once the job completes, the worker is replaced with a new one on the updated image. During the rollout, your endpoint continues to accept and process requests. New requests are routed to workers on the updated image when available.

## Best practices <a href="#best-practices" id="best-practices"></a>

**Use versioned image tags, not `:latest`.** If you deploy with `:latest`, Runpod may serve the cached version on existing workers rather than your updated image. Workers only pick up a new image when they are replaced. Using an explicit version tag (for example, `v1.2.0` or a SHA digest) ensures a clean rollout.

```
# Tag with a version
docker build -t yourusername/your-worker:v1.2.0 .
docker push yourusername/your-worker:v1.2.0
```

Then update your endpoint to reference the new tag. This triggers a rolling release and guarantees all new workers use the correct image. **Expect a short overlap period.** During a rolling release, some workers run the old image and some run the new one. If your update changes request or response behavior in a breaking way, plan for this transition. For strict version consistency, scale your endpoint to zero workers before updating and then scale back up.

{% hint style="info" %}
To scale an endpoint to zero workers before updating, set **Max workers** to 0, wait for all running jobs to complete and workers to terminate, then update the image and restore your max workers setting.
{% endhint %}

## Checking rollout status <a href="#checking-rollout-status" id="checking-rollout-status"></a>

You can monitor which workers are running during a rollout from the **Workers** tab on your endpoint’s detail page in the Runpod console. Workers on the previous image version will show as terminating as they finish their jobs and are replaced.Last modified on October 15, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/endpoints/rolling-releases.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/endpoints/rolling-releases" target="_blank">Raise issue</a>
