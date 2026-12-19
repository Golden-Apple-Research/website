# Workspace tags

<details open>

<summary>On this page</summary>



</details>

Template administrators can leverage static template tags to limit workspace provisioning to designated provisioner groups that have locally deployed credentials for creating workspace resources. While this method guarantees controlled access, it offers limited flexibility and does not permit users to select the nodes for their workspace creation.

By using `coder_workspace_tags` and `coder_parameter`s, template administrators can enable dynamic tag selection and modify static template tags.

## Dynamic tag selection <a href="#dynamic-tag-selection" id="dynamic-tag-selection"></a>

Here is a sample `coder_workspace_tags` data resource with a few workspace tags specified:

```
data "coder_workspace_tags" "custom_workspace_tags" {
  tags = {
    "az"          = var.az
    "zone"        = "developers"
    "runtime"     = data.coder_parameter.runtime_selector.value
    "project_id"  = "PROJECT_${data.coder_parameter.project_name.value}"
    "cache"       = data.coder_parameter.feature_cache_enabled.value == "true" ? "with-cache" : "no-cache"
  }
}
```

### Legend <a href="#legend" id="legend"></a>

* `zone` - static tag value set to `developers`
* `runtime` - supported by the string-type `coder_parameter` to select provisioner runtime, `runtime_selector`
* `project_id` - a formatted string supported by the string-type `coder_parameter`, `project_name`
* `cache` - a HashiCorp Configuration Language (HCL) condition involving boolean-type `coder_parameter`, `feature_cache_enabled`

Review the <a href="https://github.com/coder/coder/blob/release/2.40/examples/workspace-tags" target="_blank">full template example</a> using `coder_workspace_tags` and `coder_parameter`s.

## How it Works <a href="#how-it-works" id="how-it-works"></a>

In order to correctly import a template that defines tags in `coder_workspace_tags`, Coder needs to know the tags to assign the template import job ahead of time. To work around this chicken-and-egg problem, Coder performs static analysis of the Terraform to determine a reasonable set of tags to assign to the template import job. This happens _before_ the job is started.

When the template is imported, Coder will then store the _raw_ Terraform expressions for the values of the workspace tags for that template version. The next time a workspace is created from that template, Coder retrieves the stored raw values from the database and evaluates them using provided template variables and parameters. This is illustrated in the table below:

| Value Type | Template Import                                    | Workspace Creation      |
| ---------- | -------------------------------------------------- | ----------------------- |
| Static     | `{"region": "us"}`                                 | `{"region": "us"}`      |
| Variable   | `{"az": var.az}`                                   | `{"region": "us-east"}` |
| Parameter  | `{"cluster": data.coder_parameter.cluster.value }` | `{"cluster": "dev"}`    |

## Constraints <a href="#constraints" id="constraints"></a>

### Tagged provisioners <a href="#tagged-provisioners" id="tagged-provisioners"></a>

It is possible to choose tag combinations that no provisioner can handle. This will cause the provisioner job to get stuck in the queue until a provisioner is added that can handle its combination of tags.

Before releasing the template version with configurable workspace tags, make sure that every tag set is associated with at least one healthy provisioner.

{% hint style="info" %}
It can be useful to run at least one provisioner with no additional tag restrictions that is able to take on any job.

`coder_workspace_tags` are cumulative. Jobs will only match provisioners that have all tags defined in both your template configuration and `coder_workspace_tags`.
{% endhint %}

### Parameters types <a href="#parameters-types" id="parameters-types"></a>

Provisioners require job tags to be defined in plain string format. When a workspace tag refers to a `coder_parameter` without involving the string formatter, for example, (`"runtime" = data.coder_parameter.runtime_selector.value`), the Coder provisioner server can transform only the following parameter types to strings: _string_, _number_, and _bool_.

### Mutability <a href="#mutability" id="mutability"></a>

A mutable `coder_parameter` can be dangerous for a workspace tag as it allows the workspace owner to change a provisioner group (due to different tags). In most cases, `coder_parameter`s backing `coder_workspace_tags` should be marked as immutable and set only once, during workspace creation.

You can only specify the following as inputs for `coder_workspace_tags`:

| Input              | Example                                       |
| ------------------ | --------------------------------------------- |
| Static values      | `"developers"`                                |
| Template variables | `var.az`                                      |
| Coder parameters   | `data.coder_parameter.runtime_selector.value` |

Passing template tags in from other data sources or resources is not permitted.

### HCL syntax <a href="#hcl-syntax" id="hcl-syntax"></a>

When importing the template version with `coder_workspace_tags`, the Coder provisioner server extracts raw partial queries for each workspace tag and stores them in the database. During workspace build time, the control plane uses the <a href="https://github.com/hashicorp/hcl" target="_blank">HashiCorp HCL library</a> to evaluate these raw queries on-the-fly without processing the entire Terraform template. This evaluation is simpler but also limited in terms of available functions, variables, and references to other resources.

#### Supported syntax <a href="#supported-syntax" id="supported-syntax"></a>

* Static string: `foobar_tag = "foobaz"`
* Formatted string: `foobar_tag = "foobaz ${data.coder_parameter.foobaz.value}"`
* Reference to `coder_parameter`: `foobar_tag = data.coder_parameter.foobar.value`
* Boolean logic: `production_tag = !data.coder_parameter.staging_env.value`
* Condition: `cache = data.coder_parameter.feature_cache_enabled.value == "true" ? "with-cache" : "no-cache"`

#### Not supported <a href="#not-supported" id="not-supported"></a>

* Function calls that reference files on disk: `abspath`, `file*`, `pathexpand`
* Resources: `compute_instance.dev.name`
* Data sources other than `coder_parameter`: `data.local_file.hostname.content`

<a href="https://github.com/coder/coder/blob/release/2.40/docs/templates/extending-templates/workspace-tags.md" target="_blank">Edit on GitHub</a>
