---
description: >-
  Test, debug, and optimize your Serverless applications. Review setup,
  configuration, deployment, and operations guidance for Runpod Serverless.
---

# Serverless development

When developing for Runpod Serverless, you’ll typically start by writing handler functions, test them locally, and then deploy to production. This guide introduces the development workflow and tools that help you test, debug, and optimize your Serverless applications effectively.

## Development lifecycle <a href="#development-lifecycle" id="development-lifecycle"></a>

The typical workflow starts with writing your handler function. Your handler receives an event object with input data and returns a response. Once you have a handler function, test it locally using the Runpod SDK’s testing environment. You can test with inline JSON inputs, use a local API server, or simulate concurrency, all without actually deploying your code and incurring charges. When your handler is working correctly, package it into a Docker image and deploy it to a Serverless endpoint. Your worker will auto-scale based on demand. Once deployed, use logs, metrics, and SSH access to troubleshoot issues and optimize performance in production.

{% hint style="success" %}
For faster iteration and debugging of GPU-intensive applications, you can develop on a Pod first before deploying to Serverless. This “Pod-first” workflow gives you direct access to the GPU environment with tools like Jupyter Notebooks and SSH, letting you iterate faster than deploying repeatedly to Serverless. Learn more in [Pod-first development](pod-first-development.md).
{% endhint %}

## Local testing <a href="#local-testing" id="local-testing"></a>

The Runpod SDK provides a comprehensive local testing environment:

* **Basic testing**: Run your handler with inline JSON or test files.
* **Local API server**: Simulate HTTP requests to your Serverless endpoint.
* **Concurrency testing**: Test how your handler performs under parallel execution.
* **Debug mode**: Enable detailed logging and troubleshooting output.

Learn more in [Local testing](local-testing.md).

## Error handling <a href="#error-handling" id="error-handling"></a>

Implement robust error handling to ensure your workers remain stable and return useful error messages. Learn more in [Error handling](overview-5.md#error-handling).

## SDK utilities <a href="#sdk-utilities" id="sdk-utilities"></a>

The Runpod SDK includes helper functions to make your handlers more robust:

* **Input validation**: Validate request data against a schema.
* **Cleanup utilities**: Automatically remove temporary files after processing.

Learn more in [Validate inputs](validate-inputs.md) and [Clean up files](clean-up-temporary-files.md).

## Benchmarking and optimization <a href="#benchmarking-and-optimization" id="benchmarking-and-optimization"></a>

Optimize your workers for performance and cost:

* **Benchmark response times**: Measure cold start and execution time.
* **Optimize your workers**: Reduce startup and execution times.

Learn more in the [Benchmarking](benchmark-workers-and-requests.md) and [Optimization](optimize-your-endpoints.md) guides.

## Pod-first development <a href="#pod-first-development" id="pod-first-development"></a>

For faster iteration and debugging of GPU-intensive applications, develop on a Pod first, then deploy the same Docker image to Serverless. This workflow provides:

* Interactive development with Jupyter Notebooks.
* Direct SSH access to the GPU environment.
* Faster iteration compared to deploying repeatedly to Serverless.

Learn more in [Pod-first development](pod-first-development.md).

## Debugging and observability <a href="#debugging-and-observability" id="debugging-and-observability"></a>

Runpod provides several tools for debugging and monitoring:

* **Logs**: View real-time and historical logs from your workers.
* **Metrics**: Monitor execution time, delay time, and resource usage.
* **SSH access**: Connect directly to running workers for live debugging.

Learn more in [Logs and monitoring](monitor-logs.md) and [Connect to workers with SSH](connect-to-workers-with-ssh.md).

## Environment variables <a href="#environment-variables" id="environment-variables"></a>

Use to configure your workers without hardcoding credentials or settings in your code. Environment variables are set in the Runpod console and are available to your handler at runtime. Learn more in [Environment variables](environment-variables-1.md).Last modified on November 2, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/development/overview.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/development/overview" target="_blank">Raise issue</a>
