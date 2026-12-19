---
description: >-
  Monitor, debug, and troubleshoot Flash deployments. Review setup,
  configuration, deployment, and usage guidance for Runpod Flash.
---

# Troubleshooting

{% hint style="warning" %}
Flash is now part of the [Runpod SDK](https://docs.runpod.io/sdk/overview). This page documents the standalone `runpod-flash` package, which stops getting fixes and updates after its [deprecation date](overview.md). For new projects, use the [Runpod SDK](https://docs.runpod.io/sdk/overview). To see how Flash commands and imports map to the SDK, see [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash).
{% endhint %}

This guide covers how to monitor your Flash deployments, debug issues, and resolve common errors.

## Monitoring and debugging <a href="#monitoring-and-debugging" id="monitoring-and-debugging"></a>

### Viewing logs <a href="#viewing-logs" id="viewing-logs"></a>

When running Flash functions, logs are displayed in your terminal:

```
2025-11-19 12:35:15,109 | INFO  | Created endpoint: rb50waqznmn2kg - flash-quickstart
2025-11-19 12:35:15,114 | INFO  | Endpoint:rb50waqznmn2kg | API /run
2025-11-19 12:35:15,655 | INFO  | Endpoint:rb50waqznmn2kg | Started Job:b0b341e7-...
2025-11-19 12:35:15,762 | INFO  | Job:b0b341e7-... | Status: IN_QUEUE
2025-11-19 12:36:09,983 | INFO  | Job:b0b341e7-... | Status: COMPLETED
2025-11-19 12:36:10,068 | INFO  | Worker:icmkdgnrmdf8gz | Delay Time: 51842 ms
2025-11-19 12:36:10,068 | INFO  | Worker:icmkdgnrmdf8gz | Execution Time: 1533 ms
```

Control log verbosity with the `LOG_LEVEL` environment variable:

```
LOG_LEVEL=DEBUG python your_script.py
```

Available levels: `DEBUG`, `INFO`, `WARNING`, `ERROR`.

### Runpod console <a href="#runpod-console" id="runpod-console"></a>

View detailed metrics and logs in the <a href="https://console.runpod.io/serverless" target="_blank">Runpod console</a>:

1. Navigate to the **Serverless** section.
2. Click on your endpoint to view:
   * Active workers and queue depth.
   * Request history and job status.
   * Worker logs and execution details.

The console provides metrics including request rate, queue depth, latency, worker count, and error rate.

### View worker logs <a href="#view-worker-logs" id="view-worker-logs"></a>

Access detailed logs for specific workers:

1. Go to the <a href="https://console.runpod.io/serverless" target="_blank">Serverless console</a>.
2. Select your endpoint.
3. Click on a worker to view its logs.

Logs include dependency installation output, function execution output (print statements, errors), and system-level messages.

### Add logging to functions <a href="#add-logging-to-functions" id="add-logging-to-functions"></a>

Include print statements in your endpoint functions for debugging:

```
@Endpoint(name="processor", gpu=GpuGroup.ANY)
async def process(data: dict) -> dict:
    print(f"Received data: {data}")  # Visible in worker logs

    result = do_processing(data)
    print(f"Processing complete: {result}")

    return result
```

## Configuration errors <a href="#configuration-errors" id="configuration-errors"></a>

### Deprecation notice <a href="#deprecation-notice" id="deprecation-notice"></a>

**Message:** A notice on stderr that begins with:

```
Deprecation notice: Flash is moving into the Runpod Python SDK 2.0.
```

**Cause:** `runpod-flash` is deprecated. For the date, see the [Flash overview](overview.md). The `flash` CLI prints this notice to stderr, and the Python package raises it as a `FutureWarning`. It appears once per process and doesn’t change how Flash runs. Deployed workers don’t show it. **Solution:** To keep getting fixes and updates, move your project to the Runpod SDK by following [Migrating from Flash](https://docs.runpod.io/sdk/migrate-from-flash). To hide the notice in the meantime, for example in CI, set `RUNPOD_FLASH_SILENCE_DEPRECATION=1`.

### API key not set <a href="#api-key-not-set" id="api-key-not-set"></a>

**Error:**

```
No Runpod API key found. Set one with:

  flash login                              # interactive setup
                 or
  export RUNPOD_API_KEY=<your-api-key>     # environment variable
                 or
  echo 'RUNPOD_API_KEY=<your-api-key>' >> .env

Get a key: https://docs.runpod.io/get-started/credentials
```

**Cause:** Flash requires a valid Runpod API key to provision and manage endpoints. **Solution:**

1. Generate an API key from <a href="https://console.runpod.io/user/settings" target="_blank">Settings > API Keys</a> in the Runpod console. The key needs **All** access permissions.
2.  Authenticate using one of these methods: **Option 1: Use `flash login` (recommended)**

    ```
    flash login
    ```

    Opens your browser for authentication and saves your credentials. **Option 2: Environment variable**

    ```
    export RUNPOD_API_KEY="your_api_key"
    ```

    **Option 3: .env file for local CLI use**

    ```
    echo "RUNPOD_API_KEY=your_api_key" >> .env
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>Values in your <code>.env</code> file are only available locally for CLI commands. They are not passed to deployed endpoints.</p></div>

    **Option 4: Shell profile for persistent local access**

    ```
    echo 'export RUNPOD_API_KEY="your_api_key"' >> ~/.bashrc
    source ~/.bashrc
    ```

### Corrupted credentials file <a href="#corrupted-credentials-file" id="corrupted-credentials-file"></a>

**Error:**

```
Error: ~/.runpod/config.toml is corrupted and cannot be parsed.
Run 'flash login' to re-authenticate, or delete the file and retry.
```

**Cause:** The credentials file at `~/.runpod/config.toml` contains invalid TOML and cannot be read. This can also appear as “No API key found” even after a successful `flash login`. **Solution:** Delete the credentials file and re-authenticate:

```
rm ~/.runpod/config.toml
flash login
```

### Invalid route configuration <a href="#invalid-route-configuration" id="invalid-route-configuration"></a>

**Error:**

```
Load-balanced endpoints require route decorators
```

**Cause:** Load-balanced endpoints require HTTP method decorators for each route. **Solution:** Ensure all routes use the correct decorator pattern:

```
from runpod_flash import Endpoint

api = Endpoint(name="api", cpu="cpu5c-4-8", workers=(1, 5))

# Correct - using route decorators
@api.post("/process")
async def process_data(data: dict) -> dict:
    return {"result": "processed"}

@api.get("/health")
async def health_check() -> dict:
    return {"status": "healthy"}
```

### Invalid HTTP method <a href="#invalid-http-method" id="invalid-http-method"></a>

**Error:**

```
method must be one of {'GET', 'POST', 'PUT', 'DELETE', 'PATCH'}
```

**Cause:** The HTTP method specified is not supported. **Solution:** Use one of the supported HTTP methods: `GET`, `POST`, `PUT`, `DELETE`, or `PATCH`.

### Invalid path format <a href="#invalid-path-format" id="invalid-path-format"></a>

**Error:**

```
path must start with '/'
```

**Cause:** HTTP paths must begin with a forward slash. **Solution:** Ensure paths start with `/`:

```
# Correct
@api.get("/health")

# Incorrect
@api.get("health")
```

### Duplicate routes <a href="#duplicate-routes" id="duplicate-routes"></a>

**Error:**

```
Duplicate route 'POST /process' in endpoint 'my-api'
```

**Cause:** Two functions define the same HTTP method and path combination. **Solution:** Ensure each route is unique within an endpoint. Either change the path or method of one function.

## Build errors <a href="#build-errors" id="build-errors"></a>

### Unsupported Python version <a href="#unsupported-python-version" id="unsupported-python-version"></a>

**Error:**

```
✗ Python 3.14 is not supported. Supported versions: 3.10, 3.11, 3.12, 3.13
```

**Cause:** You passed a `--python-version` value that Flash workers don’t support. Workers support Python 3.10, 3.11, 3.12, and 3.13. Your local Python version doesn’t matter: you can run Flash from Python 3.10 to 3.14. **Solution:** Pass a supported version, or omit the flag to use the default (3.12):

```
flash deploy --python-version 3.12
```

{% hint style="success" %}
Python 3.12 is recommended for best performance with no cold-start overhead. Python 3.10, 3.11, and 3.13 incur additional cold-start overhead on GPU workers because PyTorch is reinstalled for the selected interpreter.
{% endhint %}

### Local module could not be resolved <a href="#local-module-could-not-be-resolved" id="local-module-could-not-be-resolved"></a>

**Error:**

```
endpoint.py: relative import (level=1, module='helpers') could not be resolved to a local file under /path/to/project
```

Or, for an ignore-excluded import:

```
Shipped code imports local modules that the build ignore rules (.gitignore or built-in defaults) exclude:
  utils/helpers.py (imported by endpoint.py)

Shipping them would silently override a deliberate exclusion, and omitting them would break the worker with ModuleNotFoundError. Remove the matching ignore pattern or stop importing these modules from shipped code.
```

**Cause:** This `LocalModuleResolutionError` has two variants: an `@Endpoint` file imports a local module that Flash can’t resolve, or shipped code imports a local module that an ignore pattern excludes. **Solution:** For an unresolvable import:

1. Fix the import so it points to a file that exists under your project root.
2. Move the imported module under the project directory if it lives outside it.
3. Confirm that package imports have an `__init__.py` file.

For an ignore-excluded import, remove the matching ignore pattern, or stop importing that module from your shipped code. For how Flash resolves and bundles local imports, see [Import local modules](create-endpoints.md#import-local-modules).

## Deployment errors <a href="#deployment-errors" id="deployment-errors"></a>

### Tarball too large <a href="#tarball-too-large" id="tarball-too-large"></a>

**Error:**

```
Tarball exceeds maximum size. File size: 1.6GB, Max: 1.5GB
```

**Cause:** The deployment package exceeds the 1.5GB limit. **Solution:**

1. Check for large files that shouldn’t be included (datasets, model weights, logs).
2. Add large files to `.gitignore` to exclude them from the build.
3. Use [network volumes](storage-1.md) to store large models instead of bundling them.

### Invalid tarball format <a href="#invalid-tarball-format" id="invalid-tarball-format"></a>

**Error:**

```
File is not a valid gzip file. Expected magic bytes (31, 139)
```

**Cause:** The build artifact is corrupted or not a valid gzip file. **Solution:** Delete the `.flash` directory and rebuild:

```
rm -rf .flash
flash build
```

### SSL certificate verification failed <a href="#ssl-certificate-verification-failed" id="ssl-certificate-verification-failed"></a>

**Error:**

```
SSL certificate verification failed. This usually means Python cannot find your system's CA certificates.
```

**Cause:** Python cannot locate the system’s trusted CA certificates, preventing secure connections during deployment. This commonly occurs on fresh Python installations, especially on macOS. **Solution:** Try one of these fixes:

1.  **Install certifi and set the certificate bundle path:**

    ```
    pip install certifi
    export REQUESTS_CA_BUNDLE=$(python -c "import certifi; print(certifi.where())")
    ```
2. **macOS only:** Run the certificate installer that comes with Python. Find it in your Python installation folder (typically `/Applications/Python 3.x/`) and run `Install Certificates.command`.
3.  **Add to shell profile for persistence:**

    ```
    echo 'export REQUESTS_CA_BUNDLE=$(python -c "import certifi; print(certifi.where())")' >> ~/.bashrc
    source ~/.bashrc
    ```

{% hint style="info" %}
Transient SSL errors (like connection resets) are automatically retried during upload. The certificate verification error requires manual intervention because it indicates a system configuration issue.
{% endhint %}

### Resource provisioning failed <a href="#resource-provisioning-failed" id="resource-provisioning-failed"></a>

**Error:**

```
Failed to provision resources: [error details]
```

**Cause:** Flash couldn’t create the Serverless endpoint on Runpod. **Solutions:**

1.  **Check GPU availability**: The requested GPU types may not be available. Add fallback options:

    ```
    gpu=[GpuType.NVIDIA_A100_80GB_PCIe, GpuType.NVIDIA_RTX_A6000, GpuType.NVIDIA_GEFORCE_RTX_4090]
    ```
2. **Check account limits**: You may have hit worker capacity limits. Contact <a href="https://www.runpod.io/contact" target="_blank">Runpod support</a> to increase limits.
3. **Check network volume**: If using `volume=`, verify the volume exists and is in a compatible datacenter.

## Runtime errors <a href="#runtime-errors" id="runtime-errors"></a>

### Endpoint not deployed <a href="#endpoint-not-deployed" id="endpoint-not-deployed"></a>

**Error:**

```
RuntimeError: endpoint 'my-endpoint' not found in app 'my-app' environment 'production'. deploy it first with 'flash deploy'.
```

**Cause:** Calling an `@Endpoint` function sends the request to an endpoint that’s already deployed. Flash doesn’t create the endpoint when a script calls it. Flash looks up the endpoint by the app name (the current directory name), the environment, and the endpoint `name`. **Solutions:**

1. Run `flash deploy` from the directory that contains your script, then run the script from that same directory.
2. If you deployed to an environment other than `production` (`flash deploy --env staging`), set the same environment when you run the script: `FLASH_ENV=staging python your_script.py`.
3. **Check endpoint status**: View your endpoints in the <a href="https://console.runpod.io/serverless" target="_blank">Serverless console</a>, or run `flash undeploy list`.

### Execution timeout <a href="#execution-timeout" id="execution-timeout"></a>

**Error:**

```
Execution timeout on [endpoint] after [N]s
```

**Cause:** The endpoint function took longer than the configured timeout. **Solutions:**

1.  **Increase timeout**: Set `execution_timeout_ms` in your configuration:

    ```
    @Endpoint(
        name="long-running",
        gpu=GpuType.NVIDIA_A100_80GB_PCIe,
        execution_timeout_ms=600000  # 10 minutes
    )
    ```
2. **Optimize function**: Profile your function to identify bottlenecks.
3. **Use queue-based endpoints**: For long-running tasks, use the `@Endpoint` decorator pattern. Queue-based endpoints are designed for longer operations.

### Connection failed <a href="#connection-failed" id="connection-failed"></a>

**Error:**

```
Failed to connect to endpoint [name] ([url])
```

**Cause:** Network connectivity issue between your local environment and the Runpod endpoint. **Solutions:**

1. **Check internet connection**: Verify you have network access.
2. **Retry**: Transient network issues often resolve on retry. Flash includes automatic retry logic.
3. **Check endpoint status**: Verify the endpoint is running in the <a href="https://console.runpod.io/serverless" target="_blank">Serverless console</a>.

### HTTP errors from endpoint <a href="#http-errors-from-endpoint" id="http-errors-from-endpoint"></a>

**Error:**

```
HTTP error from endpoint [name]: 500 - Internal Server Error
```

**Cause:** The endpoint function raised an exception during execution. **Solutions:**

1. **Check logs**: View worker logs in the <a href="https://console.runpod.io/serverless" target="_blank">Serverless console</a> for detailed error messages.
2. **Test locally**: Use `flash dev` to test your function locally before deploying.
3.  **Add error handling**: Wrap your function logic in try/except to provide better error messages:

    ```
    @Endpoint(name="processor", gpu=GpuGroup.ANY)
    async def process(data: dict) -> dict:
        try:
            # Your logic here
            return {"result": "success"}
        except Exception as e:
            return {"error": str(e)}
    ```

### Serialization errors <a href="#serialization-errors" id="serialization-errors"></a>

**Error:**

```
Failed to deserialize result: [error]
```

**Cause:** The function’s return value cannot be serialized/deserialized. **Solutions:**

1. **Use simple types**: Return dictionaries, lists, strings, numbers, and other JSON-serializable types.
2.  **Avoid complex objects**: Don’t return PyTorch tensors, NumPy arrays, or custom classes directly. Convert them first:

    ```
    # Correct
    return {"result": tensor.tolist()}
    # Incorrect - tensor is not serializable
    return {"result": tensor}
    ```
3. **Check argument types**: Input arguments must also be serializable.

### Payload too large <a href="#payload-too-large" id="payload-too-large"></a>

**Error:**

```
Payload size X MB exceeds limit of 10.0 MB
```

**Cause:** The serialized argument exceeds the 10 MB limit. Flash uses base64 encoding, which expands data by approximately 33%, so roughly 7.5 MB of raw data becomes 10 MB when encoded. **Solutions:**

1.  **Use network volumes for large data**: Save large data to a network volume and pass the file path:

    ```
    @Endpoint(name="processor", gpu=GpuGroup.ANY, volume="vol_abc123")
    async def process(file_path: str) -> dict:
        import numpy as np
        data = np.load(file_path)  # Load from volume
        return {"result": process_data(data)}
    ```
2.  **Compress data before sending**: For data that must be passed directly, use compression:

    ```
    import gzip
    compressed = gzip.compress(data.tobytes())
    # Pass compressed bytes instead
    ```
3. **Split large requests**: Break large datasets into smaller chunks and process them in multiple requests.

### Local module payload too large <a href="#local-module-payload-too-large" id="local-module-payload-too-large"></a>

**Error:**

```
Inline module payload is X bytes, over the 8388608-byte live-serverless cap.
Use `flash deploy` for endpoints with large local dependencies.
```

**Cause:** On the live execution path (calling an `@Endpoint` function directly or during `flash dev`), Flash ships your local module source inline with the request, and the combined source exceeds the 8 MiB cap. **Solution:** Deploy the app with `flash deploy`, which bundles local modules into the build artifact instead of the request payload:

```
flash deploy

# If using uv:
uv run flash deploy
```

See [Live execution size limit](create-endpoints.md#live-execution-size-limit) for details on how local module source is shipped.

### Deserialization timeout <a href="#deserialization-timeout" id="deserialization-timeout"></a>

**Error:**

```
Deserialization timed out after 30s
```

**Cause:** The deserialization process took longer than 30 seconds. This usually indicates malformed or corrupted serialized data that causes the unpickle operation to hang. **Solution:** Verify your input data is properly serialized. If you’re manually constructing payloads, ensure the data was serialized using `cloudpickle` and encoded with base64. The Flash SDK handles this automatically for programmatic calls.

### Circuit breaker open <a href="#circuit-breaker-open" id="circuit-breaker-open"></a>

**Error:**

```
Circuit breaker is open. Retry in [N] seconds
```

**Cause:** Too many consecutive failures to the endpoint triggered the circuit breaker protection. **Solutions:**

1. **Wait and retry**: The circuit breaker will automatically attempt recovery after the timeout (typically 60 seconds).
2. **Check endpoint health**: Multiple failures usually indicate an underlying issue. Check logs and endpoint status.
3. **Fix the root cause**: Address whatever is causing the repeated failures before retrying.

## GPU availability issues <a href="#gpu-availability-issues" id="gpu-availability-issues"></a>

### Job stuck in queue <a href="#job-stuck-in-queue" id="job-stuck-in-queue"></a>

**Symptom:** Job status shows `IN_QUEUE` for extended periods. **Cause:** The requested GPU types are not available. **Solutions:**

1.  **Add fallback GPUs**: Expand your `gpu` list with additional options:

    ```
    @Endpoint(
        name="flexible",
        gpu=[
            GpuType.NVIDIA_A100_80GB_PCIe,
            GpuType.NVIDIA_RTX_A6000,
            GpuType.NVIDIA_GEFORCE_RTX_4090
        ]
    )
    ```

    A list requests any card in the set — the SDK does not preserve list order. See [GPU selection behavior](gpu-types-1.md#gpu-selection-behavior) for details.
2.  **Use GpuGroup.ANY**: For development, accept any available GPU:

    ```
    gpu=GpuGroup.ANY
    ```
3. **Check availability**: View GPU availability in the <a href="https://console.runpod.io/serverless" target="_blank">Serverless console</a>.
4. **Contact support**: For guaranteed capacity, contact <a href="https://www.runpod.io/contact" target="_blank">Runpod support</a>.

## Dependency errors <a href="#dependency-errors" id="dependency-errors"></a>

### Module not found <a href="#module-not-found" id="module-not-found"></a>

**Error (in worker logs):**

```
ModuleNotFoundError: No module named 'transformers'
```

**Cause:** A required dependency was not specified in the `@Endpoint` decorator. **Solution:** Add all required packages to the `dependencies` parameter:

```
@Endpoint(
    name="processor",
    gpu=GpuGroup.ANY,
    dependencies=["transformers", "torch", "pillow"]
)
async def process(data: dict) -> dict:
    from transformers import pipeline
    # ...
```

### Version conflicts <a href="#version-conflicts" id="version-conflicts"></a>

**Symptom:** Function fails with import errors or unexpected behavior. **Cause:** Dependency version conflicts between packages. **Solution:** Pin specific versions:

```
@Endpoint(
    name="processor",
    gpu=GpuGroup.ANY,
    dependencies=[
        "transformers==4.36.0",
        "torch==2.1.0",
        "accelerate>=0.25.0"
    ]
)
```

## Getting help <a href="#getting-help" id="getting-help"></a>

If you’re still stuck:

1. **Discord**: Join the <a href="https://discord.com/invite/cUpRmau42V" target="_blank">Runpod Discord</a> for community support.
2. **GitHub Issues**: Report bugs or request features on the <a href="https://github.com/runpod/flash" target="_blank">Flash repository</a>.
3. **Support**: Contact <a href="https://www.runpod.io/contact" target="_blank">Runpod support</a> for account-specific issues.

Last modified on November 1, 2026<a href="https://github.com/runpod/docs/edit/main/flash/troubleshooting.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/flash/troubleshooting" target="_blank">Raise issue</a>
