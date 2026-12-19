---
description: >-
  Test your Serverless handlers locally before deploying to production. Review
  configuration and operations guidance for Runpod Serverless.
---

# Local testing

Testing your handler locally before deploying saves time and helps you catch issues early. The Runpod SDK provides multiple ways to test your handler function without consuming cloud resources. See the [Serverless development overview](serverless-development.md) for the complete development lifecycle.

## Basic testing <a href="#basic-testing" id="basic-testing"></a>

The simplest way to test your handler is by running it directly with test input.

### Inline JSON <a href="#inline-json" id="inline-json"></a>

Pass test input directly via the command line:

```
python handler.py --test_input '{"input": {"prompt": "Hello, world!"}}'
```

This runs your handler with the specified input and displays the output in your terminal.

### Test file <a href="#test-file" id="test-file"></a>

For more complex or reusable test inputs, create a `test_input.json` file in the same directory as your handler:

{% code title="test_input.json" %}
```
{
  "input": {
    "prompt": "This is a test input from a JSON file"
  }
}
```
{% endcode %}

Run your handler without any arguments:

```
python main.py
```

The SDK automatically detects and uses the `test_input.json` file.

{% hint style="info" %}
If you provide both a `test_input.json` file and the `--test_input` flag, the command-line input takes precedence.
{% endhint %}

## Local API server <a href="#local-api-server" id="local-api-server"></a>

For more comprehensive testing, start a local API server that simulates your Serverless endpoint. This lets you send HTTP requests to test your handler as if it were deployed. Start the local server:

```
python handler.py --rp_serve_api
```

This starts a FastAPI server on `http://localhost:8000`.

### Send requests to the server <a href="#send-requests-to-the-server" id="send-requests-to-the-server"></a>

Once your local server is running, send HTTP `POST` requests from another terminal to test your function:

```
curl -X POST http://localhost:8000/runsync \
     -H "Content-Type: application/json" \
     -d '{"input": {"prompt": "Hello, world!"}}'
```

{% hint style="info" %}
The `/run` endpoint only returns a fake request ID without executing your code, since async mode requires communication with Runpod’s system. For local testing, use `/runsync` to execute your handler and get results immediately.
{% endhint %}

## Testing concurrency <a href="#testing-concurrency" id="testing-concurrency"></a>

The local API server runs as a single process and handles every request on one event loop. To test how your handler behaves when several requests arrive at once, write it as an `async` function and send overlapping requests to the server. An async handler that awaits I/O works on overlapping requests at the same time, while a synchronous handler processes them one after another. The `--rp_api_concurrency` flag doesn’t start more server processes. If you set it above 1, the server logs a warning and starts a single worker process.

### Testing concurrent requests <a href="#testing-concurrent-requests" id="testing-concurrent-requests"></a>

Send multiple requests simultaneously to test concurrency:

```
for i in {1..10}; do
    curl -X POST http://localhost:8000/runsync \
         -H "Content-Type: application/json" \
         -d '{"input": {}}' &
done
```

### Handling concurrency in your code <a href="#handling-concurrency-in-your-code" id="handling-concurrency-in-your-code"></a>

If your handler uses shared state (like global variables), use proper synchronization to avoid race conditions:

```
import runpod
from threading import Lock

counter = 0
counter_lock = Lock()


def handler(event):
    global counter
    with counter_lock:
        counter += 1
        return {"counter": counter}


runpod.serverless.start({"handler": handler})
```

## Debugging <a href="#debugging" id="debugging"></a>

### Log levels <a href="#log-levels" id="log-levels"></a>

Control the verbosity of console output with the `--rp_log_level` flag:

```
python handler.py --rp_serve_api --rp_log_level DEBUG
```

Available log levels:

* `ERROR`: Only show error messages.
* `WARN`: Show warnings and errors.
* `INFO`: Show general information, warnings, and errors.
* `DEBUG`: Show all messages, including detailed debug information.

### Enable the debugger <a href="#enable-the-debugger" id="enable-the-debugger"></a>

Use the `--rp_debugger` flag for detailed troubleshooting:

```
python handler.py --rp_serve_api --rp_debugger
```

This enables the Runpod debugger, which provides additional diagnostic information to help you troubleshoot issues.

## Server configuration <a href="#server-configuration" id="server-configuration"></a>

Customize the local API server with these flags:

### Port <a href="#port" id="port"></a>

Set a custom port (default is 8000):

```
python handler.py --rp_serve_api --rp_api_port 8080
```

### Host <a href="#host" id="host"></a>

Set the hostname (default is “localhost”):

```
python handler.py --rp_serve_api --rp_api_host 0.0.0.0
```

{% hint style="warning" %}
Setting `--rp_api_host` to `0.0.0.0` allows connections from other devices on the network. This can be useful for testing but may have security implications.
{% endhint %}

## Flag reference <a href="#flag-reference" id="flag-reference"></a>

Here’s a complete reference of all available flags for local testing:

| Flag                   | Description                                                                                    | Default     | Example                        |
| ---------------------- | ---------------------------------------------------------------------------------------------- | ----------- | ------------------------------ |
| `--rp_serve_api`       | Starts the local API server                                                                    | N/A         | `--rp_serve_api`               |
| `--rp_api_port`        | Sets the server port                                                                           | 8000        | `--rp_api_port 8080`           |
| `--rp_api_host`        | Sets the server hostname                                                                       | ”localhost” | `--rp_api_host 0.0.0.0`        |
| `--rp_api_concurrency` | Number of server processes. The server runs one process and logs a warning for values above 1. | 1           | `--rp_api_concurrency 1`       |
| `--rp_log_level`       | Controls log verbosity                                                                         | INFO        | `--rp_log_level DEBUG`         |
| `--rp_debugger`        | Enables the debugger                                                                           | Disabled    | `--rp_debugger`                |
| `--test_input`         | Provides test input as JSON                                                                    | N/A         | `--test_input '{"input": {}}'` |

## Combined example <a href="#combined-example" id="combined-example"></a>

You can combine multiple flags to create a customized local testing environment:

```
python handler.py --rp_serve_api \
    --rp_api_port 8080 \
    --rp_log_level DEBUG \
    --rp_debugger
```

This command:

* Starts the local API server on port 8080.
* Sets the log level to `DEBUG` for maximum information.
* Enables the debugger for troubleshooting.

Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/development/local-testing.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/development/local-testing" target="_blank">Raise issue</a>
