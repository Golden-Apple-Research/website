---
description: >-
  Package your handler function for deployment. Review setup, configuration,
  deployment, and operations guidance for Runpod Serverless.
---

# Create a Dockerfile

A Dockerfile defines the build process for a Docker image containing your and all its dependencies. This page explains how to organize your project files and create a Dockerfile for your Serverless worker.

{% hint style="info" %}
New to Docker? Learn the fundamentals with the [introduction to containers](https://docs.runpod.io/tutorials/introduction/containers) tutorial series, which covers [creating Dockerfiles](https://docs.runpod.io/tutorials/introduction/containers/create-dockerfiles), [essential Docker commands](https://docs.runpod.io/tutorials/introduction/containers/docker-commands), and [data persistence](https://docs.runpod.io/tutorials/introduction/containers/persist-data).
{% endhint %}

## Project organization <a href="#project-organization" id="project-organization"></a>

Organize your project files in a clear directory structure: project\_directoryDockerfilesrchandler.pyrequirements.txt `/Dockerfile/` contains the instructions for building your worker image. `/src/handler.py/` is your . `/requirements.txt/` lists the Python dependencies required by your handler. For example:

{% code title="requirements.txt" %}
```
# Example requirements.txt
runpod~=1.7.6
torch==2.0.1
pillow==9.5.0
transformers==4.30.2
```
{% endcode %}

## Basic Dockerfile structure <a href="#basic-dockerfile-structure" id="basic-dockerfile-structure"></a>

A basic Dockerfile for a Runpod Serverless worker follows this structure:

{% code title="Dockerfile" %}
```
FROM python:3.11.1-slim

WORKDIR /

# Copy and install requirements
COPY builder/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your handler code
COPY src/handler.py .

# Command to run when the container starts
CMD ["python", "-u", "/handler.py"]
```
{% endcode %}

This Dockerfile:

1. Starts with a Python base image.
2. Sets the working directory to the root.
3. Copies and installs Python dependencies.
4. Copies your handler code.
5. Specifies the command to run when the container starts.

## Choosing a base image <a href="#choosing-a-base-image" id="choosing-a-base-image"></a>

The base image you choose affects your image size, startup time, and available system dependencies. Common options include:

### Python slim images <a href="#python-slim-images" id="python-slim-images"></a>

Recommended for most use cases. These images are smaller and faster to download:

```
FROM python:3.11.1-slim
```

### Python full images <a href="#python-full-images" id="python-full-images"></a>

Include more system tools and libraries but are larger:

```
FROM python:3.11.1
```

### CUDA images <a href="#images" id="images"></a>

Required if you need libraries for GPU-accelerated workloads:

```
FROM nvidia/cuda:12.1.0-runtime-ubuntu22.04

# Install Python
RUN apt-get update && apt-get install -y python3.11 python3-pip
```

### Custom base images <a href="#custom-base-images" id="custom-base-images"></a>

You can build on top of specialized images for specific frameworks:

```
FROM pytorch/pytorch:2.0.1-cuda11.7-cudnn8-runtime
```

## Including models and files <a href="#including-models-and-files" id="including-models-and-files"></a>

{% hint style="success" %}
If your model is available on Hugging Face, we strongly recommend enabling [cached models](cached-models.md) instead of baking/downloading the model into your Docker image. Cached models provide faster startup times, lower costs, and uses less storage.
{% endhint %}

### Baking models into the image <a href="#baking-models-into-the-image" id="baking-models-into-the-image"></a>

If you need to include model files or other assets in your image, use the `COPY` instruction:

{% code title="Dockerfile" %}
```
FROM python:3.11.1-slim

WORKDIR /

# Copy and install requirements
COPY builder/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your code and model files
COPY src/handler.py .
COPY models/ /models/

# Set environment variables if needed
ENV MODEL_PATH=/models/my_model.pt

# Command to run when the container starts
CMD ["python", "-u", "/handler.py"]
```
{% endcode %}

### Downloading models during build <a href="#downloading-models-during-build" id="downloading-models-during-build"></a>

You can download models during the Docker build process:

{% code title="Dockerfile" %}
```
# Download model files
RUN wget -q URL_TO_YOUR_MODEL -O /models/my_model.pt

# Or use a script to download from Hugging Face
RUN python -c "from transformers import AutoModel; AutoModel.from_pretrained('model-name')"
```
{% endcode %}

## Environment variables <a href="#environment-variables" id="environment-variables"></a>

Set environment variables to configure your application without hardcoding values:

{% code title="Dockerfile" %}
```
ENV MODEL_PATH=/models/my_model.pt
ENV LOG_LEVEL=INFO
ENV MAX_BATCH_SIZE=4
```
{% endcode %}

You can override these at runtime through the Runpod console when configuring your endpoint. For details on how to access environment variables in your handler functions, see [Environment variables](environment-variables-1.md).

## Optimizing image size <a href="#optimizing-image-size" id="optimizing-image-size"></a>

Smaller images download and start faster, reducing cold start times. Use these techniques to minimize image size:

### Use multi-stage builds <a href="#use-multi-stage-builds" id="use-multi-stage-builds"></a>

Multi-stage builds let you compile dependencies in one stage and copy only the necessary files to the final image:

{% code title="Dockerfile" %}
```
# Build stage
FROM python:3.11.1 AS builder

WORKDIR /build
COPY builder/requirements.txt .
RUN pip install --no-cache-dir --target=/build/packages -r requirements.txt

# Runtime stage
FROM python:3.11.1-slim

WORKDIR /
COPY --from=builder /build/packages /usr/local/lib/python3.11/site-packages
COPY src/handler.py .

CMD ["python", "-u", "/handler.py"]
```
{% endcode %}

### Clean up build artifacts <a href="#clean-up-build-artifacts" id="clean-up-build-artifacts"></a>

Remove unnecessary files after installation:

{% code title="Dockerfile" %}
```
RUN apt-get update && apt-get install -y build-essential \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get remove -y build-essential \
    && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*
```
{% endcode %}

### Use .dockerignore <a href="#use-dockerignore" id="use-dockerignore"></a>

Create a `.dockerignore` file to exclude unnecessary files from the build context:

{% code title=".dockerignore" %}
```
.git
.gitignore
README.md
tests/
*.pyc
__pycache__/
.venv/
venv/
```
{% endcode %}

## Next steps <a href="#next-steps" id="next-steps"></a>

After creating your Dockerfile, you can:

* [Build and deploy your image from Docker Hub](deploy-workers-from-docker-hub.md).
* [Deploy directly from GitHub](deploy-workers-from-github.md).
* [Test your handler locally](local-testing.md) before building the image.

Last modified on July 20, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/workers/create-dockerfile.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/workers/create-dockerfile" target="_blank">Raise issue</a>
