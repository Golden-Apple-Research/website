---
description: >-
  Build, test, and deploy your worker image from Docker Hub. Review setup,
  configuration, deployment, and operations guidance for Runpod Serverless.
---

# Deploy workers from Docker Hub

After [creating a Dockerfile](create-a-dockerfile.md) for your worker, you can build the image, test it locally, and deploy it to a Serverless endpoint.

## Requirements <a href="#requirements" id="requirements"></a>

* A [Dockerfile](create-a-dockerfile.md) that packages your handler function.
* <a href="https://docs.docker.com/get-started/get-docker/" target="_blank">Docker</a> installed on your development machine.
* A <a href="https://hub.docker.com/" target="_blank">Docker Hub</a> account.

## Build the Docker image <a href="#build-the-docker-image" id="build-the-docker-image"></a>

From your terminal, navigate to your project directory and build the Docker image:

```
docker build --platform linux/amd64 \
    -t DOCKER_USERNAME/WORKER_NAME:VERSION .
```

Replace `DOCKER_USERNAME` with your Docker Hub username, `WORKER_NAME` with a descriptive name for your worker, and `VERSION` with an appropriate version tag.

{% hint style="warning" %}
The `--platform linux/amd64` flag is required to ensure compatibility with Runpod’s infrastructure. This is especially important if you’re building on an ARM-based system (like Apple Silicon Macs), as the default platform would be incompatible with Runpod’s infrastructure.
{% endhint %}

## Test the image locally <a href="#test-the-image-locally" id="test-the-image-locally"></a>

Before pushing it to the registry, you should test your Docker image locally:

```
docker run -it DOCKER_USERNAME/WORKER_NAME:VERSION
```

If your handler is properly configured with a [test input](overview-5.md#local-testing), you should see it process the test input and provide output.

## Push the image to Docker Hub <a href="#push-the-image-to-docker-hub" id="push-the-image-to-docker-hub"></a>

Make your image available to Runpod by pushing it to Docker Hub:

```
# Log in to Docker Hub
docker login

# Push the image
docker push DOCKER_USERNAME/WORKER_NAME:VERSION
```

Once your image is in the Docker container registry, you can [create a Serverless endpoint](overview-7.md#create-an-endpoint) through the Runpod console.

## Image versioning <a href="#image-versioning" id="image-versioning"></a>

For production workloads, use SHA tags for absolute reproducibility:

```
# Get the SHA after pushing
docker inspect --format='{{index .RepoDigests 0}}' DOCKER_USERNAME/WORKER_NAME:VERSION

# Use the SHA when deploying
# DOCKER_USERNAME/WORKER_NAME:VERSION@sha256:4d3d4b3c5a5c2b3a5a5c3b2a5a4d2b3a2b3c5a3b2a5d2b3a3b4c3d3b5c3d4a3
```

Versioning best practices:

* **Avoid the `:latest` tag for production.** The `:latest` tag is mutable—it changes every time you push a new image without specifying a version. This creates several problems:
  * **Unpredictable deployments**: You can’t guarantee which version of your code is running, making it difficult to reproduce issues or roll back to a known-good state.
  * **Debugging difficulties**: When problems occur, you won’t know which exact image version caused them.
  * **Caching conflicts**: Runpod caches images for faster worker startup. If you push a new `:latest` image, workers may continue using the cached version, leading to confusion about which code is actually running.
* Use semantic versioning (e.g., `v1.0.0`, `v1.0.1`) for clarity and easy rollbacks.
* Use SHA tags for absolute reproducibility in critical deployments.
* Document the specific image version or SHA in your deployment documentation.
* Keep images as small as possible for faster startup times.

Runpod validates your image name when you create an endpoint, and a reference that doesn’t resolve to a published image is rejected at creation time. For example, `runpod/pytorch:latest` is rejected because `:latest` is not a published tag for Runpod’s base images. When you deploy a Runpod base image, specify a tag that actually exists. You can browse the available tags for each image on <a href="https://hub.docker.com/u/runpod" target="_blank">Docker Hub</a>. For your own worker images, use a specific version or SHA tag as described above rather than `:latest`.

## Deploy an endpoint <a href="#deploy-an-endpoint" id="deploy-an-endpoint"></a>

{% hint style="success" %}
If your files are hosted on GitHub, you can [deploy your worker directly from a GitHub repository](deploy-workers-from-github.md) through the Runpod console.
{% endhint %}

You can deploy your worker image directly from a Docker registry through the Runpod console:

1. Navigate to the <a href="https://www.console.runpod.io/serverless" target="_blank">Serverless section</a> of the Runpod console.
2. Click **New Endpoint**.
3. Click **Import from Docker Registry**.
4. In the **Container Image** field, enter your Docker image URL (e.g., `docker.io/yourusername/worker-name:v1.0.0`), then click **Next**.
5. Configure your endpoint settings:
   * Enter an **Endpoint Name**.
   * Choose your **Endpoint Type**: select **Queue** for traditional queue-based processing or **Load Balancer** for direct HTTP access (see [Load balancing endpoints](overview-9.md) for details).
   * Under **GPU Configuration**, select the appropriate GPU types for your workload.
   * Configure [other settings](endpoint-settings.md) as needed (active/max workers, timeouts, environment variables).
6. Click **Deploy Endpoint** to deploy your worker.

## Troubleshoot deployment issues <a href="#troubleshoot-deployment-issues" id="troubleshoot-deployment-issues"></a>

If your worker fails to start or process requests:

1. Check the [logs](monitor-logs.md) in the Runpod console for error messages.
2. Verify your handler function works correctly in [local testing](local-testing.md).
3. Ensure all dependencies are properly installed in the [Docker image](create-a-dockerfile.md).
4. Check that your Docker image is compatible with the selected GPU type.
5. Verify your [input format](send-api-requests.md) matches what your handler expects.

Last modified on July 20, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/workers/deploy.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/workers/deploy" target="_blank">Raise issue</a>
