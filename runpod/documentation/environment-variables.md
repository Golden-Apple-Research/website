---
description: >-
  Configure Pods with environment variables for settings, secrets, and runtime
  information. See setup and usage details for Runpod Pods.
---

# Environment variables

Environment variables are key-value pairs accessible within your container. Use them to pass configuration settings, secrets, and runtime information without hardcoding values into your code or container image.

## Set environment variables <a href="#set-environment-variables" id="set-environment-variables"></a>

You can configure up to 50 environment variables per Pod. **During Pod creation:**

1. Click **Edit Template** and expand **Environment Variables**.
2. Click **Add Environment Variable** and enter the key-value pair.

**In Pod templates:**

1. Navigate to <a href="https://www.console.runpod.io/user/templates" target="_blank">My Templates</a>.
2. Create or edit a template and add variables in the **Environment Variables** section.

**Using secrets:** Reference [Runpod secrets](manage-secrets.md) for sensitive data:

```
API_KEY={{ RUNPOD_SECRET_my_api_key }}
DATABASE_PASSWORD={{ RUNPOD_SECRET_db_password }}
```

## Update environment variables <a href="#update-environment-variables" id="update-environment-variables"></a>

1. Go to <a href="https://www.console.runpod.io/user/pods" target="_blank">Pods</a> and click the three dots next to your Pod.
2. Select **Edit Pod** and expand **Environment Variables**.
3. Add or update variables and click **Save**.

{% hint style="warning" %}
Updating environment variables restarts your Pod, clearing all data outside your volume mount path (`/workspace` by default).
{% endhint %}

## Access environment variables <a href="#access-environment-variables" id="access-environment-variables"></a>

**In your Pod’s terminal:**

```
echo $VARIABLE_NAME     # View specific variable
env | grep RUNPOD       # List Runpod variables
```

**In your code:**

{% tabs %}
{% tab title="Python" %}
```
import os

model_name = os.environ.get('MODEL_NAME', 'default-model')
api_key = os.environ['API_KEY']  # Raises error if not set
```
{% endtab %}

{% tab title="JavaScript" %}
```
const modelName = process.env.MODEL_NAME || 'default-model';
const apiKey = process.env.API_KEY;
```
{% endtab %}

{% tab title="Bash" %}
```
MODEL_NAME=${MODEL_NAME:-"default-model"}
echo "Using model: $MODEL_NAME"
```
{% endtab %}
{% endtabs %}

## Runpod-provided variables <a href="#runpod-provided-variables" id="runpod-provided-variables"></a>

Runpod automatically sets these environment variables:

| Variable              | Description                       |
| --------------------- | --------------------------------- |
| `RUNPOD_POD_ID`       | Unique Pod identifier.            |
| `RUNPOD_DC_ID`        | Data center identifier.           |
| `RUNPOD_POD_HOSTNAME` | Server hostname.                  |
| `RUNPOD_GPU_COUNT`    | Number of GPUs available.         |
| `RUNPOD_CPU_COUNT`    | Number of CPUs available.         |
| `RUNPOD_PUBLIC_IP`    | Public IP address (if available). |
| `RUNPOD_TCP_PORT_22`  | Public port mapped to SSH.        |
| `RUNPOD_VOLUME_ID`    | Attached network volume ID.       |
| `RUNPOD_API_KEY`      | Pod-scoped API key.               |
| `PUBLIC_KEY`          | Authorized SSH public keys.       |
| `CUDA_VERSION`        | Installed CUDA version.           |
| `PYTORCH_VERSION`     | Installed PyTorch version.        |

## Best practices <a href="#best-practices" id="best-practices"></a>

* **Use secrets for sensitive data**: Never hardcode API keys or passwords. Use [Runpod secrets](manage-secrets.md).
* **Validate required variables**: Check that critical variables are set before your application starts.
* **Provide defaults**: Use fallback values for non-critical configuration.
* **Use descriptive names**: Prefer `DATABASE_PASSWORD` over `DB_PASS`.
* **Group related variables**: Use consistent prefixes like `DB_HOST`, `DB_PORT`, `DB_NAME`.

Last modified on July 20, 2026<a href="https://github.com/runpod/docs/edit/main/pods/templates/environment-variables.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/templates/environment-variables" target="_blank">Raise issue</a>
