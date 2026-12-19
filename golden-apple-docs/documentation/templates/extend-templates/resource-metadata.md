# Resource metadata

<details open>

<summary>On this page</summary>



</details>

Expose key workspace information to your users with <a href="https://registry.terraform.io/providers/coder/coder/latest/docs/resources/metadata" target="_blank">`coder_metadata`</a> resources in your template code.

You can use `coder_metadata` to show Terraform resource attributes like these:

* Compute resources
* IP addresses
* [Secrets](/broken/pages/1da33199efd84a645546e07b2c8bacd2c2dd9671#display-secrets)
* Important file paths

<img src="https://coder.com/docs/images/admin/templates/coder-metadata-ui.png" alt="ui" height="1156" width="2558">

{% hint style="info" %}
Coder automatically generates the `type` metadata.
{% endhint %}

You can also present automatically updating, dynamic values with [agent metadata](agent-metadata.md).

## Example <a href="#example" id="example"></a>

Expose the disk size, deployment name, and persistent directory in a Kubernetes template with:

```
resource "kubernetes_persistent_volume_claim" "root" {
    ...
}

resource "kubernetes_deployment" "coder" {
  # My deployment is ephemeral
  count = data.coder_workspace.me.start_count
  ...
}

resource "coder_metadata" "pvc" {
  resource_id = kubernetes_persistent_volume_claim.root.id
  item {
    key = "size"
    value = kubernetes_persistent_volume_claim.root.spec[0].resources[0].requests.storage
  }
  item {
    key = "dir"
    value = "/home/coder"
  }
}

resource "coder_metadata" "deployment" {
  count = data.coder_workspace.me.start_count
  resource_id = kubernetes_deployment.coder[0].id
  item {
    key = "name"
    value = kubernetes_deployment.coder[0].metadata[0].name
  }
}
```

## Hide resources in the dashboard <a href="#hide-resources-in-the-dashboard" id="hide-resources-in-the-dashboard"></a>

Some resources don't need to be exposed in the dashboard's UI. This helps keep the workspace view clean for developers. To hide a resource, use the `hide` attribute:

```
resource "coder_metadata" "hide_serviceaccount" {
  count = data.coder_workspace.me.start_count
  resource_id = kubernetes_service_account.user_data.id
  hide = true
  item {
    key = "name"
    value = kubernetes_deployment.coder[0].metadata[0].name
  }
}
```

## Use a custom resource icon <a href="#use-a-custom-resource-icon" id="use-a-custom-resource-icon"></a>

To use custom icons for your resource metadata, use the `icon` attribute. It must be a valid path or URL.

```
resource "coder_metadata" "resource_with_icon" {
  count = data.coder_workspace.me.start_count
  resource_id = kubernetes_service_account.user_data.id
  icon = "/icon/database.svg"
  item {
    key = "name"
    value = kubernetes_deployment.coder[0].metadata[0].name
  }
}
```

To make it easier for you to customize your resource we added some built-in icons:

* Folder `/icon/folder.svg`
* Memory `/icon/memory.svg`
* Image `/icon/image.svg`
* Widgets `/icon/widgets.svg`
* Database `/icon/database.svg`

We also have other icons related to the IDEs. You can see more information on how to use the builtin icons [here](icons.md).

## Up next <a href="#up-next" id="up-next"></a>

* [Secrets](/broken/pages/1da33199efd84a645546e07b2c8bacd2c2dd9671)
* [Agent metadata](agent-metadata.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/extending-templates/resource-metadata.md" target="_blank">Edit on GitHub</a>
