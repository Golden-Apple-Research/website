---
description: >-
  Create, start, stop, restart, and terminate Pods using the Runpod console or
  CLI. Review setup, configuration, and operations guidance for Runpod Pods.
---

# Manage Pods

This page covers the core Pod management operations. For CLI usage, first [install the Runpod CLI](https://docs.runpod.io/runpodctl/overview) and configure your API key:

```
runpodctl config --apiKey RUNPOD_API_KEY
```

## Quick reference <a href="#quick-reference" id="quick-reference"></a>

| Action        | Web UI                                                                              | CLI                                                               |
| ------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| **Deploy**    | <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a> → Deploy | `runpodctl pod create --name NAME --gpu-id "GPU" --image "IMAGE"` |
| **Start**     | Expand Pod → Play icon                                                              | `runpodctl pod start POD_ID`                                      |
| **Stop**      | Expand Pod → Stop icon                                                              | `runpodctl pod stop POD_ID`                                       |
| **Restart**   | Three-dot menu → Restart Pod                                                        | `runpodctl pod restart POD_ID`                                    |
| **Update**    | Three-dot menu → Edit Pod                                                           | `runpodctl pod update POD_ID`                                     |
| **Terminate** | Expand Pod → Trash icon                                                             | `runpodctl pod delete POD_ID`                                     |
| **List**      | <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a>          | `runpodctl pod list`                                              |

## Deploy a Pod <a href="#deploy-a-pod" id="deploy-a-pod"></a>

{% hint style="success" %}
Deploy preconfigured Pods from the [Runpod Hub](https://docs.runpod.io/hub/overview#deploy-as-a-pod) for quick setup.
{% endhint %}

{% tabs %}
{% tab title="Web" %}
1. Open the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a> and click **Deploy**.
2. (Optional) Attach a [network volume](https://docs.runpod.io/storage/network-volumes) for persistent storage.
3. Select **GPU** or **CPU**, then configure:

**GPU**: Select GPU type → Name your Pod → (Optional) Choose a template → Set GPU count → Click **Deploy On-DemandCPU**: Select CPU type → Choose instance configuration → Name your Pod → Click **Deploy On-Demand**

{% hint style="warning" %}
**CUDA compatibility**: Ensure the host CUDA version matches your requirements. If you see “OCI runtime create failed” errors, use **Additional filters → CUDA Versions** to select compatible machines.
{% endhint %}
{% endtab %}

{% tab title="CLI" %}
```
runpodctl pod create \
  --name hello-world \
  --gpu-id "NVIDIA A40" \
  --image "runpod/pytorch:3.10-2.0.0-117" \
  --container-disk-in-gb 10 \
  --volume-in-gb 100
```
{% endtab %}

{% tab title="REST API" %}
```
curl --request POST \
  --url https://api.runpod.io/v2/pods \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "my-pod",
    "image": "runpod/pytorch:2.1.0-py3.10-cuda11.8.0-devel-ubuntu22.04",
    "gpu": {"id": "NVIDIA GeForce RTX 4090", "count": 1},
    "disk": 50,
    "mounts": {"persistent": {"size": 20, "path": "/workspace"}}
  }'
```

To deploy a Pod from an existing template, use the `templateId` parameter instead of specifying individual configuration options:

```
curl --request POST \
  --url https://api.runpod.io/v2/pods \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "my-pod-from-template",
    "templateId": "YOUR_TEMPLATE_ID",
    "gpu": {"id": "NVIDIA GeForce RTX 4090", "count": 1}
  }'
```

See the [Create a Pod reference](https://docs.runpod.io/api-reference-v2/pods/create-a-pod) for all parameters.
{% endtab %}
{% endtabs %}

## Stop a Pod <a href="#stop-a-pod" id="stop-a-pod"></a>

Stopping a Pod releases the GPU and preserves data in `/workspace` (volume disk). Container disk data is cleared.

{% hint style="warning" %}
You’ll still be charged for [volume disk storage](storage-options.md#volume-disk) while stopped. Terminate the Pod if you don’t need to retain your environment.
{% endhint %}

{% hint style="success" %}
When using a [network volume](https://docs.runpod.io/storage/network-volumes), your `/workspace` data is preserved whether you stop or terminate the Pod.
{% endhint %}

{% tabs %}
{% tab title="Web" %}
1. Open the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a> and expand your Pod.
2. Click the **Stop** button (square icon) and confirm.
{% endtab %}

{% tab title="CLI" %}
```
runpodctl pod stop $RUNPOD_POD_ID
```

**Schedule a stop** (e.g., after 2 hours):

```
sleep 2h; runpodctl pod stop $RUNPOD_POD_ID &
```
{% endtab %}

{% tab title="REST API" %}
```
curl --request POST \
  --url "https://api.runpod.io/v2/pods/$RUNPOD_POD_ID/action" \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{"action":"stop"}'
```
{% endtab %}
{% endtabs %}

## Start a Pod <a href="#start-a-pod" id="start-a-pod"></a>

Resume a stopped Pod. Note: You may be allocated [zero GPUs](zero-gpu-pods-on-restart.md) if capacity has changed.

{% tabs %}
{% tab title="Web" %}
1. Open the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a> and expand your Pod.
2. Click the **Start** button (play icon).
{% endtab %}

{% tab title="CLI" %}
```
runpodctl pod start $RUNPOD_POD_ID
```
{% endtab %}

{% tab title="REST API" %}
```
curl --request POST \
  --url "https://api.runpod.io/v2/pods/$RUNPOD_POD_ID/action" \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{"action":"start"}'
```

Unlike the console, the REST `start` action does not offer a zero-GPU start. If the GPUs on the Pod’s host machine are no longer free, the request fails with `400` and a message saying there are not enough free GPUs on the host.
{% endtab %}
{% endtabs %}

## Restart a Pod <a href="#restart-a-pod" id="restart-a-pod"></a>

Restarting reboots a running Pod’s container on the same machine. The Pod keeps its GPU, so it’s a safe way to reload a process, such as one running as PID 1. Unlike stopping and starting, restarting can’t leave you with [zero GPUs](zero-gpu-pods-on-restart.md).

{% tabs %}
{% tab title="Web" %}
1. Open the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a>.
2. Open the Pod’s three-dot menu and click **Restart Pod**.
{% endtab %}

{% tab title="CLI" %}
```
runpodctl pod restart $RUNPOD_POD_ID
```
{% endtab %}

{% tab title="REST API" %}
```
curl --request POST \
  --url "https://api.runpod.io/v2/pods/$RUNPOD_POD_ID/action" \
  --header 'Authorization: Bearer RUNPOD_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"action": "restart"}'
```
{% endtab %}
{% endtabs %}

## Update a Pod <a href="#update-a-pod" id="update-a-pod"></a>

Modify an existing Pod’s configuration, such as storage size, image, ports, or environment variables.

{% hint style="warning" %}
Editing a running Pod resets it completely, erasing all data not stored in `/workspace` or a network volume.
{% endhint %}

{% tabs %}
{% tab title="Web" %}
1. Open the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a>.
2. Click the three-dot menu next to the Pod you want to update.
3. Click **Edit Pod** and modify your configuration.
4. Click **Save** to apply changes.
{% endtab %}

{% tab title="REST API" %}
```
curl --request PATCH \
  --url "https://api.runpod.io/v2/pods/$RUNPOD_POD_ID" \
  --header "Authorization: Bearer $RUNPOD_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{
    "disk": 100,
    "mounts": {"persistent": {"size": 200, "path": "/workspace"}}
  }'
```

See the [Update a Pod reference](https://docs.runpod.io/api-reference-v2/pods/update-a-pod) for all editable fields.
{% endtab %}
{% endtabs %}

## Terminate a Pod <a href="#terminate-a-pod" id="terminate-a-pod"></a>

{% hint style="danger" %}
Terminating permanently deletes all data not stored in a [network volume](https://docs.runpod.io/storage/network-volumes). Export important data first.
{% endhint %}

{% tabs %}
{% tab title="Web" %}
1. Open the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a> and expand your Pod.
2. Stop the Pod if running, then click **Terminate** (trash icon) and confirm.
{% endtab %}

{% tab title="CLI" %}
```
runpodctl pod delete $RUNPOD_POD_ID
```
{% endtab %}

{% tab title="REST API" %}
```
curl --request DELETE \
  --url "https://api.runpod.io/v2/pods/$RUNPOD_POD_ID" \
  --header "Authorization: Bearer $RUNPOD_API_KEY"
```
{% endtab %}
{% endtabs %}

## View logs <a href="#view-logs" id="view-logs"></a>

Pods provide two log types:

* **Container logs**: Application output (stdout)
* **System logs**: Pod lifecycle events (startup, shutdown, errors)

Access logs from the <a href="https://www.console.runpod.io/pods" target="_blank">Pods page</a> by expanding your Pod and clicking **Logs**.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

| Issue                          | Solution                                                                                         |
| ------------------------------ | ------------------------------------------------------------------------------------------------ |
| **Zero GPUs on restart**       | See [Zero GPU Pods](zero-gpu-pods-on-restart.md)                                                 |
| **Pod stuck initializing**     | Check logs for command errors; ensure you have an idle job (e.g., `sleep infinity`) if using SSH |
| **Docker Compose not working** | Not supported. Use a [custom template](overview-3.md) with your dependencies baked in.           |

Need help? <a href="https://www.runpod.io/contact" target="_blank">Contact support</a>.Last modified on October 30, 2026<a href="https://github.com/runpod/docs/edit/main/pods/manage-pods.mdx" target="_blank">Suggest edits</a><a href="https://github.com/runpod/docs/issues/new?title=Issue%20on%20docs&amp;body=Path:%20/pods/manage-pods" target="_blank">Raise issue</a>
