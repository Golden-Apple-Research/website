---
description: >-
  Install and configure the Serverless SDK for Python, JavaScript, or Go to
  interact with Serverless endpoints programmatically.
---

# Install the Runpod Serverless SDK

## Python <a href="#python" id="python"></a>

The Python SDK requires Python 3.11 or higher. The same `runpod` package also includes the app SDK (formerly Flash) and the `rp` CLI. See the [Runpod SDK overview](https://docs.runpod.io/sdk/overview) for everything the package can do.

### Install <a href="#install" id="install"></a>

Create a virtual environment and install the SDK:

{% tabs %}
{% tab title="macOS/Linux" %}
```
python3 -m venv venv
source venv/bin/activate
pip install runpod
```
{% endtab %}

{% tab title="Windows" %}
```
python -m venv venv
venv\Scripts\activate
pip install runpod
```
{% endtab %}
{% endtabs %}

To verify the installation:

```
python -c "import runpod; print(runpod.__version__)"
```

### Configure your API key <a href="#configure-your-api-key" id="configure-your-api-key"></a>

Set your API key as an environment variable and reference it in your code:

```
import runpod
import os

runpod.api_key = os.getenv("RUNPOD_API_KEY")
```

{% hint style="warning" %}
Never hardcode your API key directly in your code. Always use environment variables or a secrets manager.
{% endhint %}

For more information, see the <a href="https://github.com/runpod/runpod-python" target="_blank">Python SDK on GitHub</a>.

## JavaScript <a href="#javascript" id="javascript"></a>

The JavaScript SDK supports Node.js and modern JavaScript environments using ES modules.

### Install <a href="#install-2" id="install-2"></a>

```
npm install --save runpod-sdk
# or
yarn add runpod-sdk
```

### Configure your API key <a href="#configure-your-api-key-2" id="configure-your-api-key-2"></a>

```
import runpodSdk from "runpod-sdk";
const { RUNPOD_API_KEY, ENDPOINT_ID } = process.env;

const runpod = runpodSdk(RUNPOD_API_KEY);
const endpoint = runpod.endpoint(ENDPOINT_ID);
```

For more information, see the <a href="https://github.com/runpod/js-sdk" target="_blank">JavaScript SDK on GitHub</a> and the <a href="https://www.npmjs.com/package/runpod-sdk" target="_blank">npm package</a>.

## Go <a href="#go" id="go"></a>

### Install <a href="#install-3" id="install-3"></a>

```
go get github.com/runpod/go-sdk
go mod tidy
```

### Configure your API key <a href="#configure-your-api-key-3" id="configure-your-api-key-3"></a>

```
package main

import (
    "os"

    "github.com/runpod/go-sdk/pkg/sdk/config"
    rpEndpoint "github.com/runpod/go-sdk/pkg/sdk/endpoint"
)

func main() {
    apiKey := os.Getenv("RUNPOD_API_KEY")
    endpointId := os.Getenv("ENDPOINT_ID")

    endpoint, err := rpEndpoint.New(
        &config.Config{ApiKey: &apiKey},
        &rpEndpoint.Option{EndpointId: &endpointId},
    )
    if err != nil {
        panic(err)
    }

    // Use the endpoint...
}
```

For more information, see the <a href="https://github.com/runpod/go-sdk" target="_blank">Go SDK on GitHub</a> and the <a href="https://pkg.go.dev/github.com/runpod/go-sdk/pkg/sdk" target="_blank">Go package documentation</a>.

## Use the SDKs <a href="#use-the-sdks" id="use-the-sdks"></a>

For detailed examples of how to use the SDKs to interact with Serverless endpoints, see [Send API requests](send-api-requests.md).

## Next steps <a href="#next-steps" id="next-steps"></a>

Once you’ve installed and configured the SDK, you’re ready to send requests to your Serverless endpoints:

* [Send API requests](send-api-requests.md): Learn how to submit jobs, check status, and stream results.
* [Create handler functions](overview-5.md): Build custom workers to process your jobs.
* [API reference](https://docs.runpod.io/api-reference-v2/overview): Explore the full Runpod API for managing Pods, endpoints, and other resources.

Last modified on December 3, 2026<a href="https://github.com/runpod/docs/edit/main/serverless/sdks.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/serverless/sdks" target="_blank">Raise issue</a>
