# API reference

Look up every field in the kagent v1alpha3 custom resources, including Agent, AgentTemplate, Harness, SandboxTemplate, ModelConfig, and RemoteMCPServer.

## Packages

* [api.kagent.dev/v1alpha3](api-reference.md#apikagentdevv1alpha3)

## api.kagent.dev/v1alpha3

Package v1alpha3 contains API Schema definitions for the api.kagent.dev v1alpha3 API group.

### Resource Types

* [Agent](api-reference.md#agent)
* [AgentTemplate](api-reference.md#agenttemplate)
* [EgressPolicy](api-reference.md#egresspolicy)
* [Harness](api-reference.md#harness)
* [ModelConfig](api-reference.md#modelconfig)
* [ModelProviderConfig](api-reference.md#modelproviderconfig)
* [RemoteMCPServer](api-reference.md#remotemcpserver)
* [SandboxTemplate](api-reference.md#sandboxtemplate)

#### ActorJWT

ActorJWT identifies the executing Actor independently of the invocation caller. The gateway injects the token; its value never enters the runtime.

_Appears in:_

* [EgressRule](api-reference.md#egressrule)
* [ModelConfigSpec](api-reference.md#modelconfigspec)
* [ModelInvocationAuth](api-reference.md#modelinvocationauth)
* [RemoteMCPServerSpec](api-reference.md#remotemcpserverspec)

| Field                         | Description                                                                                                                                               | Default | Validation                                                                                                        |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------- |
| `audiences` _string array_    | <p>Audiences names the services permitted to accept this token. The runtime<br>control-plane audience is reserved and cannot be exported downstream.</p>  |         | <p>MaxItems: 16<br>MinItems: 1<br>items:MaxLength: 512<br>items:MinLength: 1<br><strong>Required</strong><br></p> |
| `expirationSeconds` _integer_ | <p>ExpirationSeconds requests a token lifetime. Substrate refreshes tokens at<br>the gateway independently of the invocation caller’s token lifetime.</p> | 900     | <p>Maximum: 3600<br>Minimum: 300<br></p>                                                                          |

#### Agent

Agent is a runnable definition with an explicit template and harness.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                           |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                      |
| `kind` _string_                                                                                                                               | `Agent`                                                                                                                                                                                                                                                                                                                                                                                                                                             |         |                                      |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                      |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                      |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                      |
| `spec` [_AgentSpec_](api-reference.md#agentspec)                                                                                              |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p><strong>Required</strong><br></p> |
| `status` [_AgentStatus_](api-reference.md#agentstatus)                                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |                                      |

#### AgentSpec

AgentSpec pairs portable behavior with a platform-managed runtime. References are local to the Agent’s namespace, including references nested in inline template specs.

_Appears in:_

* [Agent](api-reference.md#agent)

| Field                                                                                                                                                               | Description                                                                                                                                                                                                                                                                                                                                   | Default | Validation                                                         |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------ |
| `workspace` [_WorkspaceSpec_](api-reference.md#workspacespec)                                                                                                       | <p>Workspace selects the initial repository captured during preparation.<br>Omit it to start with an empty workspace.</p>                                                                                                                                                                                                                     |         |                                                                    |
| `template` [_AgentTemplateSource_](api-reference.md#agenttemplatesource)                                                                                            | Template selects the portable behavior this Agent exposes.                                                                                                                                                                                                                                                                                    |         | <p>ExactlyOneOf: [inline ref]<br><strong>Required</strong><br></p> |
| `harnessRef` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#localobjectreference-v1-core" target="_blank">_LocalObjectReference_</a> | <p>HarnessRef selects the platform-managed runtime configuration that executes<br>the behavior. It is immutable: an existing Session can only be upgraded to<br>a revision that runs on the Harness its conversation was written under.</p>                                                                                                   |         | <p><strong>Required</strong><br></p>                               |
| `egressPolicyRefs` [_EgressPolicyReference_](api-reference.md#egresspolicyreference) _array_                                                                        | <p>EgressPolicyRefs grants additional access to the whole runtime, including<br>shared subagents. Policies resolve in this Agent’s namespace. Integration<br>access inferred from models and tools is always included. Changes update<br>existing Sessions without a new invocation or runtime restart. Names are<br>unique across kinds.</p> |         | <p>MaxItems: 16<br></p>                                            |

#### AgentStatus

AgentStatus reports compilation and preparation of an Agent.

_Appears in:_

* [Agent](api-reference.md#agent)

| Field                                                                                                                                                 | Description                                                                                                                                                                                                                                                                             | Default | Validation                                                              |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------- |
| `observedGeneration` _integer_                                                                                                                        |                                                                                                                                                                                                                                                                                         |         |                                                                         |
| `desiredRevision` _string_                                                                                                                            |                                                                                                                                                                                                                                                                                         |         | <p>MinLength: 1<br></p>                                                 |
| `latestSuccessfulRevision` _string_                                                                                                                   |                                                                                                                                                                                                                                                                                         |         | <p>MinLength: 1<br></p>                                                 |
| `workloadImage` _string_                                                                                                                              | <p>WorkloadImage is the digest-pinned image selected for the desired revision.<br>Existing Sessions may still use an older revision and image.</p>                                                                                                                                      |         | <p>Pattern: <code>^[^[:space:]@]+@sha256:[a-f0-9]\{64\}$</code><br></p> |
| `warnings` _string array_                                                                                                                             | <p>Warnings reports non-blocking compatibility decisions made while compiling<br>this Agent.</p>                                                                                                                                                                                        |         | <p>MaxItems: 100<br></p>                                                |
| `conditions` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#condition-v1-meta" target="_blank">_Condition_</a> _array_ | <p>Conditions report runtime readiness and independent egress grant admission.<br>EgressPoliciesApplied is False for EgressPolicyNotFound, InvalidEgressPolicy,<br>InvalidKind, or EgressGrantConflict; Applied means all grants are admitted.<br>Grant issues do not affect Ready.</p> |         | <p>MaxItems: 5<br></p>                                                  |

#### AgentTemplate

AgentTemplate defines portable agent behavior.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                                                                           |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------ |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                                                                      |
| `kind` _string_                                                                                                                               | `AgentTemplate`                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                                                      |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                                                                      |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                                                                      |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                                                      |
| `spec` [_AgentTemplateSpec_](api-reference.md#agenttemplatespec)                                                                              |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p>AtMostOneOf: [outputSchema outputSchemaFrom]<br><strong>Required</strong><br></p> |

#### AgentTemplatePromptSource

AgentTemplatePromptSource makes a same-namespace ConfigMap available to a prompt template.

_Appears in:_

* [AgentTemplatePromptTemplateSpec](api-reference.md#agenttemplateprompttemplatespec)

| Field            | Description                                                                 | Default | Validation                                           |
| ---------------- | --------------------------------------------------------------------------- | ------- | ---------------------------------------------------- |
| `name` _string_  |                                                                             |         | <p>MinLength: 1<br><strong>Required</strong><br></p> |
| `alias` _string_ | Alias is the name used by include. The ConfigMap name is used when omitted. |         | <p>MinLength: 1<br></p>                              |

#### AgentTemplatePromptTemplateSpec

AgentTemplatePromptTemplateSpec enables Go template rendering and ConfigMap includes.

_Appears in:_

* [AgentTemplateSpec](api-reference.md#agenttemplatespec)

| Field                                                                                           | Description                                                                   | Default | Validation              |
| ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ------- | ----------------------- |
| `dataSources` [_AgentTemplatePromptSource_](api-reference.md#agenttemplatepromptsource) _array_ | DataSources are same-namespace ConfigMaps available to include(“source/key”). |         | <p>MaxItems: 20<br></p> |

#### AgentTemplateSkill

AgentTemplateSkill identifies one standalone skill and its immutable source.

_Appears in:_

* [AgentTemplateSpec](api-reference.md#agenttemplatespec)

| Field                                                        | Description | Default | Validation                                                             |
| ------------------------------------------------------------ | ----------- | ------- | ---------------------------------------------------------------------- |
| `name` _string_                                              |             |         | <p>MinLength: 1<br><strong>Required</strong><br></p>                   |
| `source` [_ArtifactSource_](api-reference.md#artifactsource) |             |         | <p>ExactlyOneOf: [oci git bucket]<br><strong>Required</strong><br></p> |

#### AgentTemplateSource

AgentTemplateSource selects portable behavior inline or by local reference.

_Validation:_

* ExactlyOneOf: \[inline ref]

_Appears in:_

* [AgentSpec](api-reference.md#agentspec)

| Field                                                                                                                                                        | Description                                                                                           | Default | Validation                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------- |
| `inline` [_AgentTemplateSpec_](api-reference.md#agenttemplatespec)                                                                                           | <p>Inline defines the Agent’s portable behavior directly. It cannot be set<br>together with Ref.</p>  |         | <p>AtMostOneOf: [outputSchema outputSchemaFrom]<br></p> |
| `ref` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#localobjectreference-v1-core" target="_blank">_LocalObjectReference_</a> | <p>Ref names an AgentTemplate in the Agent’s namespace. It cannot be set<br>together with Inline.</p> |         |                                                         |

#### AgentTemplateSpec

AgentTemplateSpec defines portable agent behavior.

_Validation:_

* AtMostOneOf: \[outputSchema outputSchemaFrom]

_Appears in:_

* [AgentTemplate](api-reference.md#agenttemplate)
* [AgentTemplateSource](api-reference.md#agenttemplatesource)

| Field                                                                                                  | Description                                                                                                                                                                                                           | Default | Validation                                              |
| ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------- |
| `modelConfig` [_ModelConfigReference_](api-reference.md#modelconfigreference)                          | ModelConfig is required by managed harnesses and optional for BYO harnesses.                                                                                                                                          |         |                                                         |
| `description` _string_                                                                                 |                                                                                                                                                                                                                       |         |                                                         |
| `systemPrompt` _string_                                                                                |                                                                                                                                                                                                                       |         |                                                         |
| `systemPromptFrom` [_ConfigMapKeyReference_](api-reference.md#configmapkeyreference)                   | SystemPromptFrom references prompt text in a same-namespace ConfigMap.                                                                                                                                                |         |                                                         |
| `outputSchema` [_JSON_](api-reference.md#json)                                                         | <p>OutputSchema constrains successful terminal output when this template is<br>compiled as the root agent.</p>                                                                                                        |         | <p>Type: object<br></p>                                 |
| `outputSchemaFrom` [_ConfigMapKeyReference_](api-reference.md#configmapkeyreference)                   | <p>OutputSchemaFrom references a JSON Schema stored as JSON in a<br>same-namespace ConfigMap key.</p>                                                                                                                 |         |                                                         |
| `outputSchemaStrict` _boolean_                                                                         | <p>OutputSchemaStrict tells OpenAI, Azure OpenAI, and Foundry (openai format)<br>to limit generation to the output schema. kagent then checks the schema<br>against OpenAI’s strict mode rules on every provider.</p> |         |                                                         |
| `promptTemplate` [_AgentTemplatePromptTemplateSpec_](api-reference.md#agenttemplateprompttemplatespec) |                                                                                                                                                                                                                       |         |                                                         |
| `tools` [_ToolBinding_](api-reference.md#toolbinding) _array_                                          |                                                                                                                                                                                                                       |         | <p>ExactlyOneOf: [mcp subAgent]<br>MaxItems: 50<br></p> |
| `skills` [_AgentTemplateSkill_](api-reference.md#agenttemplateskill) _array_                           |                                                                                                                                                                                                                       |         | <p>MaxItems: 50<br></p>                                 |
| `plugins` [_PluginBundle_](api-reference.md#pluginbundle) _array_                                      |                                                                                                                                                                                                                       |         | <p>MaxItems: 20<br></p>                                 |

#### AllowedNamespaces

AllowedNamespaces defines which namespaces are allowed to reference this resource. This mechanism provides a bidirectional handshake for cross-namespace references, following the pattern used by Gateway API for cross-namespace route attachments.

By default (when not specified), only references from the same namespace are allowed.

_Appears in:_

* [DiscoveredModelConfigTemplate](api-reference.md#discoveredmodelconfigtemplate)
* [ModelConfigSpec](api-reference.md#modelconfigspec)
* [RemoteMCPServerSpec](api-reference.md#remotemcpserverspec)

| Field                                                                                                                                               | Description                                                                                                                                                                                                                                                                                                 | Default | Validation                           |
| --------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `from` [_FromNamespaces_](api-reference.md#fromnamespaces)                                                                                          | <p>From indicates where references to this resource can originate.<br>Possible values are:<br>* All: References from all namespaces are allowed.<br>* Same: Only references from the same namespace are allowed (default).<br>* Selector: References from namespaces matching the selector are allowed.</p> | Same    | <p>Enum: [All Same Selector]<br></p> |
| `selector` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#labelselector-v1-meta" target="_blank">_LabelSelector_</a> | <p>Selector is a label selector for namespaces that are allowed to reference this resource.<br>Only used when From is set to “Selector”.</p>                                                                                                                                                                |         |                                      |

#### AnthropicConfig

AnthropicConfig contains Anthropic-specific configuration options

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                     | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation               |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------ |
| `baseUrl` _string_        | Base URL for the Anthropic API (overrides default)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |         |                          |
| `maxTokens` _integer_     | Maximum tokens to generate                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |         |                          |
| `temperature` _string_    | Temperature for sampling                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |         |                          |
| `topP` _string_           | Top-p sampling parameter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |         |                          |
| `topK` _integer_          | Top-k sampling parameter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |         |                          |
| `promptCaching` _boolean_ | <p>PromptCaching enables Anthropic prompt caching by marking the reusable<br>prefix of every Messages API request with <code>cache_control</code> breakpoints:<br>the last tool definition, the last system prompt block and the last<br>content block of the most recent conversation turn. Anthropic caches the<br>prefix up to each breakpoint and bills a cache hit at a fraction of the<br>normal input price on later requests within the TTL. Because the<br>conversation breakpoint moves with every turn, each call of an agent<br>loop reads the whole previous history from the cache and writes only<br>the new turn.<br>Recommended for tool-using agents that make many model calls per task<br>with a stable system prompt and tool set — without it the full history<br>is billed as fresh input on every call. Cache writes are billed at a<br>premium over normal input, so a prefix has to be read at least once to<br>pay off, and each model has a minimum cacheable prefix (1024–4096<br>tokens depending on the model) below which the markers are silently<br>ignored.<br>See <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching" target="_blank">https://platform.claude.com/docs/en/build-with-claude/prompt-caching</a><br>for the current list of supported models, minimum prefix sizes and<br>pricing.</p> | false   |                          |
| `cacheTTL` _string_       | <p>CacheTTL controls how long Anthropic retains a cached prefix when<br>PromptCaching is enabled. Only meaningful when PromptCaching is true.<br>- “5m” (default): the standard 5-minute cache. Each cache hit refreshes<br>the window, so an agent loop whose calls are less than 5 minutes<br>apart keeps its prefix cached for the whole task.<br>- “1h”: the extended 1-hour cache, useful for tasks whose model calls<br>are spaced more than 5 minutes apart.<br>NOTE: “1h” is NOT strictly better than “5m”. 1-hour cache writes are<br>billed at a higher per-token rate than 5-minute writes. Only choose<br>“1h” when calls are spaced far enough apart that a 5-minute cache would<br>expire between them; otherwise the higher write cost is wasted. See the<br>Anthropic prompt-caching docs above.</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 5m      | <p>Enum: [5m 1h]<br></p> |

#### AnthropicVertexAIConfig

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                          | Description                | Default | Validation                           |
| ------------------------------ | -------------------------- | ------- | ------------------------------------ |
| `projectID` _string_           | The project ID             |         | <p><strong>Required</strong><br></p> |
| `location` _string_            | The project location       |         | <p><strong>Required</strong><br></p> |
| `temperature` _string_         | Temperature                |         |                                      |
| `topP` _string_                | Top-p sampling parameter   |         |                                      |
| `topK` _string_                | Top-k sampling parameter   |         |                                      |
| `stopSequences` _string array_ | Stop sequences             |         |                                      |
| `maxTokens` _integer_          | Maximum tokens to generate |         |                                      |

#### ArtifactSource

ArtifactSource selects exactly one immutable artifact.

_Validation:_

* ExactlyOneOf: \[oci git bucket]

_Appears in:_

* [AgentTemplateSkill](api-reference.md#agenttemplateskill)
* [PluginBundle](api-reference.md#pluginbundle)

| Field                                                        | Description                                             | Default | Validation                                                              |
| ------------------------------------------------------------ | ------------------------------------------------------- | ------- | ----------------------------------------------------------------------- |
| `oci` _string_                                               | OCI is a digest-pinned image reference.                 |         | <p>Pattern: <code>^[^[:space:]@]+@sha256:[0-9a-f]\{64\}$</code><br></p> |
| `git` [_GitArtifact_](api-reference.md#gitartifact)          |                                                         |         |                                                                         |
| `bucket` [_BucketArtifact_](api-reference.md#bucketartifact) |                                                         |         |                                                                         |
| `path` _string_                                              | Path selects a directory within the immutable artifact. |         | <p>MaxLength: 1024<br></p>                                              |

#### AzureOpenAIConfig

AzureOpenAIConfig contains Azure OpenAI-specific configuration options

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                                                             | Description                                                                                                                                                                 | Default         | Validation                                   |
| ----------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | -------------------------------------------- |
| `azureEndpoint` _string_                                          | Endpoint for the Azure OpenAI API                                                                                                                                           |                 | <p><strong>Required</strong><br></p>         |
| `apiVersion` _string_                                             | API version for the Azure OpenAI API. Required unless apiFormat is responses.                                                                                               |                 |                                              |
| `azureDeployment` _string_                                        | Deployment name for the Azure OpenAI API                                                                                                                                    |                 |                                              |
| `temperature` _string_                                            | Temperature for sampling                                                                                                                                                    |                 |                                              |
| `maxTokens` _integer_                                             | Maximum tokens to generate                                                                                                                                                  |                 | <p>Minimum: 1<br></p>                        |
| `topP` _string_                                                   | Top-p sampling parameter                                                                                                                                                    |                 |                                              |
| `apiFormat` [_OpenAIAPIFormat_](api-reference.md#openaiapiformat) | <p>APIFormat selects chatCompletions (default, the dated deployments path) or<br>responses (the /openai/v1 surface, which needs no apiVersion and reads files by link).</p> | chatCompletions | <p>Enum: [chatCompletions responses]<br></p> |

#### BYOHarness

BYOHarness selects an image that implements kagent’s private A2A contract.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

#### BaseVertexAIConfig

_Appears in:_

* [AnthropicVertexAIConfig](api-reference.md#anthropicvertexaiconfig)
* [GeminiVertexAIConfig](api-reference.md#geminivertexaiconfig)

| Field                          | Description              | Default | Validation                           |
| ------------------------------ | ------------------------ | ------- | ------------------------------------ |
| `projectID` _string_           | The project ID           |         | <p><strong>Required</strong><br></p> |
| `location` _string_            | The project location     |         | <p><strong>Required</strong><br></p> |
| `temperature` _string_         | Temperature              |         |                                      |
| `topP` _string_                | Top-p sampling parameter |         |                                      |
| `topK` _string_                | Top-k sampling parameter |         |                                      |
| `stopSequences` _string array_ | Stop sequences           |         |                                      |

#### BedrockConfig

BedrockConfig contains AWS Bedrock-specific configuration options.

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                                                                           | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                           |
| ------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `region` _string_                                                               | AWS region where the Bedrock model is available (e.g., us-east-1, us-west-2)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |         | <p><strong>Required</strong><br></p> |
| `additionalModelRequestFields` [_JSON_](api-reference.md#json)                  | <p>AdditionalModelRequestFields passes model-specific parameters to Bedrock’s<br>additionalModelRequestFields in the Converse API. Use this for provider-specific<br>options that are not part of the standard InferenceConfiguration block, such as<br>Claude extended thinking or top_k. Values are forwarded as-is to the API.<br>Example: {“top_k”: 5, “thinking”: {“type”: “enabled”, “budget_tokens”: 16000}}</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |         | <p>Type: object<br></p>              |
| `promptCaching` _boolean_                                                       | <p>PromptCaching enables Bedrock prompt caching by appending a CachePoint<br>block at the end of the Converse request’s <code>system</code> content array and<br>the end of the <code>toolConfig.tools</code> array. Bedrock will cache the prefix up to and<br>including those cache points across requests in the same region for<br>roughly 5 minutes after first use, billing the cached portion at a<br>reduced rate on cache hits.<br>Recommended for tool-using agents that make many Converse calls per<br>task with a stable system prompt and tool set — the per-call input<br>token count can drop by 70-90% on hit. Has no effect on models that<br>don’t support caching; the marker is ignored by Bedrock for those.<br>See <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html" target="_blank">https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html</a><br>for the current list of supported models and minimum prefix sizes.</p> | false   |                                      |
| `cacheTTL` _string_                                                             | <p>CacheTTL controls how long Bedrock retains a cached prefix when<br>PromptCaching is enabled. Only meaningful when PromptCaching is true.<br>- “5m” (default): Bedrock’s standard 5-minute sliding cache. Each cache<br>hit refreshes the window. Supported by all prompt-caching models.<br>- “1h”: extended-TTL caching, useful for tasks whose Converse calls are<br>spaced more than 5 minutes apart.<br>NOTE: “1h” is NOT strictly better than “5m”. Extended-TTL cache writes are<br>billed at a higher per-token rate than 5-minute writes, and 1h is supported<br>on a narrower set of models. Only choose “1h” when calls are spaced far<br>enough apart that a 5-minute cache would expire between them; otherwise the<br>higher write cost is wasted. See the AWS prompt-caching docs above.</p>                                                                                                                                                                                       | 5m      | <p>Enum: [5m 1h]<br></p>             |
| `guardrail` [_BedrockGuardrailConfig_](api-reference.md#bedrockguardrailconfig) |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |                                      |
| `readTimeout` _integer_                                                         | <p>ReadTimeout is the Bedrock HTTP client read timeout in seconds, applied by<br>both the Python and Go ADK runtimes. Raise this for agents that make long<br>Converse calls (large tool-augmented turns, extended reasoning). On the<br>Python ADK it overrides botocore’s ~60s read timeout, which otherwise<br>aborts long completions with a ReadTimeoutError; on the Go ADK it bounds<br>the whole Converse request (default 30m). When unset, each runtime’s<br>default is used.</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |         | <p>Minimum: 1<br></p>                |
| `connectTimeout` _integer_                                                      | <p>ConnectTimeout is the Bedrock HTTP client connection-establishment timeout<br>in seconds, applied by both the Python and Go ADK runtimes. It bounds<br>connection setup only, not the response read. When unset, each runtime’s<br>default is used (Python ADK: botocore; Go ADK: net dialer).</p>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |         | <p>Minimum: 1<br></p>                |

#### BedrockGuardrailConfig

_Appears in:_

* [BedrockConfig](api-reference.md#bedrockconfig)

| Field                 | Description                                                                                                                                                                                                                     | Default  | Validation                                                              |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------- |
| `identifier` _string_ | <p>Identifier is the guardrail ID or full ARN. AWS accepts either a bare<br>guardrail ID or an arn:aws:bedrock:…:guardrail/… ARN, so the value is<br>only length-bounded here (AWS caps guardrailIdentifier at 2048 chars).</p> |          | <p>MaxLength: 2048<br>MinLength: 1<br><strong>Required</strong><br></p> |
| `version` _string_    | Version is the guardrail version: a numeric version (e.g. “1”) or “DRAFT”.                                                                                                                                                      |          | <p>MaxLength: 8<br>MinLength: 1<br><strong>Required</strong><br></p>    |
| `trace` _string_      |                                                                                                                                                                                                                                 | disabled | <p>Enum: [disabled enabled enabled_full]<br></p>                        |

#### BucketArtifact

BucketArtifact selects the supported object-store provider.

_Appears in:_

* [ArtifactSource](api-reference.md#artifactsource)

| Field                                        | Description | Default | Validation                           |
| -------------------------------------------- | ----------- | ------- | ------------------------------------ |
| `s3` [_S3Object_](api-reference.md#s3object) |             |         | <p><strong>Required</strong><br></p> |

#### ClaudeHarness

ClaudeHarness selects the Claude runtime adapter.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

#### CodexHarness

CodexHarness selects the Codex runtime adapter.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

#### ConfigMapKeyReference

ConfigMapKeyReference identifies a key in a same-namespace ConfigMap.

_Appears in:_

* [AgentTemplateSpec](api-reference.md#agenttemplatespec)

| Field           | Description | Default | Validation                                           |
| --------------- | ----------- | ------- | ---------------------------------------------------- |
| `name` _string_ |             |         | <p>MinLength: 1<br><strong>Required</strong><br></p> |
| `key` _string_  |             |         | <p>MinLength: 1<br><strong>Required</strong><br></p> |

#### DiscoveredModelConfigTemplate

DiscoveredModelConfigTemplate supplies shared settings for discovered ModelConfigs.

_Appears in:_

* [ModelProviderConfigSpec](api-reference.md#modelproviderconfigspec)

| Field                                                                         | Description                                                                                                                                                             | Default | Validation                                                    |
| ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------- |
| `auth` [_ModelInvocationAuth_](api-reference.md#modelinvocationauth)          | <p>Auth configures invocation credentials. Omit to add no explicit credentials.<br>Discovery credentials are not inherited.</p>                                         |         | <p>AtMostOneOf: [actorJwt secretRef tokenPassthrough]<br></p> |
| `allowedNamespaces` [_AllowedNamespaces_](api-reference.md#allowednamespaces) | <p>AllowedNamespaces controls which namespaces may reference discovered models<br>and their invocation credentials. Omitted policy permits only the same namespace.</p> |         |                                                               |

#### EgressCredentialProvider

EgressCredentialProvider names one credential of an external credential provider. The gateway asks the provider for \<name>/\<resource namespace>/\<path>, where the namespace is that of the resource naming the provider, and passes the executing Actor’s identity, which the provider must authorize.

_Appears in:_

* [EgressRule](api-reference.md#egressrule)
* [GitWorkspaceSource](api-reference.md#gitworkspacesource)

| Field           | Description                                                                                                                                                                                                                                    | Default | Validation                                                                                                                                                      |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name` _string_ | <p>Name is the provider’s name as registered with the egress gateway, a<br>lowercase DNS name. k8s.io and kagent.dev names are reserved.</p>                                                                                                   |         | <p>MaxLength: 253<br>Pattern: <code>^[a-z0-9]([-a-z0-9]\{0,61\}[a-z0-9])?(\.[a-z0-9]([-a-z0-9]\{0,61\}[a-z0-9])?)*$</code><br><strong>Required</strong><br></p> |
| `path` _string_ | <p>Path identifies the credential within the provider, as one or more<br>segments separated by “/”. The provider defines its meaning. The<br>namespace of the resource naming the provider always precedes it and<br>cannot be overridden.</p> |         | <p>MaxLength: 512<br>Pattern: <code>^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)*$</code><br><strong>Required</strong><br></p>                      |

#### EgressDestination

EgressDestination grants access to one HTTP(S) origin, including all its paths.

_Appears in:_

* [EgressPolicySpec](api-reference.md#egresspolicyspec)

| Field                                                        | Description                                                                                                                                                                                                                                                                | Default | Validation                                                                                                                                                                                                                                                                                                              |
| ------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `origin` _string_                                            | <p>Origin is a scheme, DNS hostname, and optional port. A wildcard replaces<br>exactly one leftmost DNS label, for example https://*.example.com.</p>                                                                                                                      |         | <p>MaxLength: 270<br>Pattern: <code>^https?://(\*\.([a-z0-9]([-a-z0-9]\{0,61\}[a-z0-9])?\.)+|([a-z0-9]([-a-z0-9]\{0,61\}[a-z0-9])?\.)*)[a-z]([-a-z0-9]\{0,61\}[a-z0-9])?(:([1-9][0-9]\{0,3\}|[1-5][0-9]\{4\}|6[0-4][0-9]\{3\}|65[0-4][0-9]\{2\}|655[0-2][0-9]|6553[0-5]))?$</code><br><strong>Required</strong><br></p> |
| `authentication` [_EgressRule_](api-reference.md#egressrule) | <p>Authentication is a single rule.<br>Deprecated: use Rules. Authentication is mutually exclusive with Rules.</p>                                                                                                                                                         |         | <p>ExactlyOneOf: [secretKeyRef actorJwt credentialProvider]<br></p>                                                                                                                                                                                                                                                     |
| `rules` [_EgressRule_](api-reference.md#egressrule) _array_  | <p>Rules inject credentials at the gateway. Each rule applies to every<br>request to the origin and replaces one placeholder header that the request<br>must send; credential values are never supplied to the runtime. Header<br>names must be unique, ignoring case.</p> |         | <p>ExactlyOneOf: [secretKeyRef actorJwt credentialProvider]<br>MaxItems: 16<br>MinItems: 1<br></p>                                                                                                                                                                                                                      |

#### EgressPolicy

EgressPolicy is a reusable grant of additional network access. Workloads in its namespace select it explicitly; changes update their existing runtime Actors.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                           |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                      |
| `kind` _string_                                                                                                                               | `EgressPolicy`                                                                                                                                                                                                                                                                                                                                                                                                                                      |         |                                      |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                      |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                      |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                      |
| `spec` [_EgressPolicySpec_](api-reference.md#egresspolicyspec)                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p><strong>Required</strong><br></p> |

#### EgressPolicyReference

EgressPolicyReference identifies an egress policy in the owner’s namespace.

_Appears in:_

* [AgentSpec](api-reference.md#agentspec)
* [SandboxTemplateSpec](api-reference.md#sandboxtemplatespec)

| Field            | Description                                                       | Default | Validation                                                                                                                                                        |
| ---------------- | ----------------------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `group` _string_ | Group is the referenced API group. It defaults to api.kagent.dev. |         | <p>MaxLength: 253<br>Pattern: <code>^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$</code><br></p>                                              |
| `kind` _string_  | Kind is the referenced kind. It defaults to EgressPolicy.         |         | <p>MaxLength: 63<br>MinLength: 1<br>Pattern: <code>^[a-zA-Z]([-a-zA-Z0-9]*[a-zA-Z0-9])?$</code><br></p>                                                           |
| `name` _string_  | Name is the referenced policy’s name.                             |         | <p>MaxLength: 253<br>MinLength: 1<br>Pattern: <code>^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$</code><br><strong>Required</strong><br></p> |

#### EgressPolicySpec

EgressPolicySpec grants additional HTTP(S) access to workloads in its namespace.

_Appears in:_

* [EgressPolicy](api-reference.md#egresspolicy)

| Field                                                                            | Description                                                 | Default | Validation                                                          |
| -------------------------------------------------------------------------------- | ----------------------------------------------------------- | ------- | ------------------------------------------------------------------- |
| `destinations` [_EgressDestination_](api-reference.md#egressdestination) _array_ | Destinations are additional origins the workload may reach. |         | <p>MaxItems: 64<br>MinItems: 1<br><strong>Required</strong><br></p> |

#### EgressRule

EgressRule replaces one request header with a prefix and credential on every request to the destination’s origin.

_Validation:_

* ExactlyOneOf: \[secretKeyRef actorJwt credentialProvider]

_Appears in:_

* [EgressDestination](api-reference.md#egressdestination)

| Field                                                                                                                                                           | Description                                                                                                                                                                                          | Default | Validation                                                                                                        |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------- |
| `header` _string_                                                                                                                                               | <p>Header is the request header carrying the credential, for example<br>Authorization or X-API-Key.</p>                                                                                              |         | <p>MaxLength: 256<br>Pattern: <code>^[!#$%&#x26;'*+.^_|~0-9A-Za-z-]+$</code><br><strong>Required</strong><br></p> |
| `prefix` _string_                                                                                                                                               | <p>Prefix is prepended verbatim to the credential value, for example “Bearer “.<br>Include any separating space. Omitted or empty means no prefix.</p>                                               |         | <p>MaxLength: 256<br>Pattern: <code>^[^\x00-\x08\x0a-\x1f\x7f]*$</code><br></p>                                   |
| `secretKeyRef` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#secretkeyselector-v1-core" target="_blank">_SecretKeySelector_</a> | SecretKeyRef selects a required key in the EgressPolicy’s namespace.                                                                                                                                 |         |                                                                                                                   |
| `actorJwt` [_ActorJWT_](api-reference.md#actorjwt)                                                                                                              | ActorJWT authenticates as the executing Actor. The gateway mints and injects the token.                                                                                                              |         |                                                                                                                   |
| `credentialProvider` [_EgressCredentialProvider_](api-reference.md#egresscredentialprovider)                                                                    | <p>CredentialProvider selects a credential served by an external credential<br>provider registered with the egress gateway. Kagent does not check that the<br>provider or the credential exists.</p> |         |                                                                                                                   |

#### FoundryAPIFormat

_Underlying type:_ _string_

FoundryAPIFormat selects the Foundry API format for a Foundry ModelConfig.

_Appears in:_

* [FoundryConfig](api-reference.md#foundryconfig)

| Field       | Description |
| ----------- | ----------- |
| `OpenAI`    |             |
| `Anthropic` |             |

#### FoundryConfig

FoundryConfig contains Azure AI Foundry-specific configuration options.

Authentication is implicit and mirrors the other cloud providers: if spec.apiKeySecret is set the API key is used; if it is absent, the Foundry runtime falls back to DefaultAzureCredential (which resolves to Azure Workload Identity in-cluster, or the az CLI in local development). There is no auth-type selector.

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                                                                                                                                                                 | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Default    | Validation                           |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------------------------------ |
| `endpoint` _string_                                                                                                                                                   | <p>Endpoint is the Foundry or Azure AI Services account endpoint<br>(e.g., <a href="https://my-account.cognitiveservices.azure.com/)" target="_blank">https://my-account.cognitiveservices.azure.com/)</a>.<br>Mutually exclusive with EndpointFrom.</p>                                                                                                                                                                                                               |            |                                      |
| `endpointFrom` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#configmapkeyselector-v1-core" target="_blank">_ConfigMapKeySelector_</a> | <p>EndpointFrom resolves the Foundry endpoint from a ConfigMap key, such as<br>one written by Azure Service Operator. Mutually exclusive with Endpoint.<br>The selector’s optional flag only controls how a missing key is handled: when<br>set to true, the missing key is ignored while reading the ConfigMap, but a<br>Foundry endpoint must always be supplied, so an unresolved endpointFrom still<br>leaves the model unusable and the agent fails to start.</p> |            |                                      |
| `deployment` _string_                                                                                                                                                 | Deployment is the Foundry model deployment name.                                                                                                                                                                                                                                                                                                                                                                                                                       |            | <p><strong>Required</strong><br></p> |
| `apiVersion` _string_                                                                                                                                                 | <p>APIVersion is the Foundry OpenAI-compatible data-plane API version.<br>Ignored when APIFormat is Anthropic (the Messages surface is versioned via<br>the anthropic-version header instead).</p>                                                                                                                                                                                                                                                                     | 2024-10-21 |                                      |
| `apiFormat` [_FoundryAPIFormat_](api-reference.md#foundryapiformat)                                                                                                   | <p>APIFormat selects the Foundry API format: “OpenAI” (default, chat<br>completions) or “Anthropic” (Claude models served over the Anthropic<br>Messages API).</p>                                                                                                                                                                                                                                                                                                     | OpenAI     | <p>Enum: [OpenAI Anthropic]<br></p>  |

#### FromNamespaces

_Underlying type:_ _string_

FromNamespaces specifies namespace from which references to this resource are allowed. This follows the same pattern as Gateway API’s cross-namespace route attachment. See: <a href="https://gateway-api.sigs.k8s.io/guides/multiple-ns/#cross-namespace-route-attachment" target="_blank">https://gateway-api.sigs.k8s.io/guides/multiple-ns/#cross-namespace-route-attachment</a>

_Validation:_

* Enum: \[All Same Selector]

_Appears in:_

* [AllowedNamespaces](api-reference.md#allowednamespaces)

| Field      | Description                                                                                                    |
| ---------- | -------------------------------------------------------------------------------------------------------------- |
| `All`      | <p>NamespacesFromAll allows references from all namespaces.<br></p>                                            |
| `Same`     | <p>NamespacesFromSame only allows references from the same namespace as the target resource (default).<br></p> |
| `Selector` | <p>NamespacesFromSelector allows references from namespaces matching the selector.<br></p>                     |

#### GeminiConfig

GeminiConfig contains Gemini (AI Studio, API-key) specific configuration options

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                       | Description                                                                                                                                                                                                                                                                                                                                                                                                | Default | Validation                                                                       |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | -------------------------------------------------------------------------------- |
| `baseUrl` _string_          | <p>BaseURL is the complete API prefix for a custom Gemini endpoint, including<br>any required version (for example, <a href="https://gateway.example.com/team/v1)" target="_blank">https://gateway.example.com/team/v1)</a>.<br>The client appends /models/{model}:generateContent or its streaming equivalent.<br>Authentication for custom endpoints uses apiKeySecret or actorJwt, when configured.</p> |         | <p>MinLength: 1<br>Pattern: <code>^https?://[^/?#@ ]+(/[^?# ]*)?$</code><br></p> |
| `maxOutputTokens` _integer_ | Maximum output tokens to generate for a single response                                                                                                                                                                                                                                                                                                                                                    |         | <p>Minimum: 1<br></p>                                                            |

#### GeminiVertexAIConfig

GeminiVertexAIConfig contains Gemini Vertex AI-specific configuration options

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                          | Description              | Default | Validation                           |
| ------------------------------ | ------------------------ | ------- | ------------------------------------ |
| `projectID` _string_           | The project ID           |         | <p><strong>Required</strong><br></p> |
| `location` _string_            | The project location     |         | <p><strong>Required</strong><br></p> |
| `temperature` _string_         | Temperature              |         |                                      |
| `topP` _string_                | Top-p sampling parameter |         |                                      |
| `topK` _string_                | Top-k sampling parameter |         |                                      |
| `stopSequences` _string array_ | Stop sequences           |         |                                      |
| `maxOutputTokens` _integer_    | Maximum output tokens    |         | <p>Minimum: 1<br></p>                |
| `candidateCount` _integer_     | Candidate count          |         |                                      |
| `responseMimeType` _string_    | Response mime type       |         |                                      |

#### GitArtifact

GitArtifact identifies immutable content at a full Git commit ID.

_Appears in:_

* [ArtifactSource](api-reference.md#artifactsource)

| Field             | Description | Default | Validation                                                                                             |
| ----------------- | ----------- | ------- | ------------------------------------------------------------------------------------------------------ |
| `url` _string_    |             |         | <p>MinLength: 1<br>Pattern: <code>^https?://[^[:space:]]+$</code><br><strong>Required</strong><br></p> |
| `commit` _string_ |             |         | <p>Pattern: <code>^([0-9a-fA-F]\{40\}|[0-9a-fA-F]\{64\})$</code><br><strong>Required</strong><br></p>  |

#### GitWorkspaceSource

GitWorkspaceSource prepares one repository. New instances reuse the prepared commit; resumes and forks preserve their saved files without fetching again.

_Validation:_

* AtMostOneOf: \[credentialRef credentialProvider]

_Appears in:_

* [WorkspaceSpec](api-reference.md#workspacespec)

| Field                                                                                                                                                            | Description                                                                                                                                                                                                                                            | Default | Validation                                                                                                                    |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `url` _string_                                                                                                                                                   | URL is an HTTPS repository URL without embedded credentials or a query.                                                                                                                                                                                |         | <p>MaxLength: 2048<br>Pattern: <code>^https://[^[:space:]@?#]+$</code><br><strong>Required</strong><br></p>                   |
| `ref` _string_                                                                                                                                                   | <p>Ref selects a full commit SHA (recommended), branch, or tag.<br>Branches and tags are resolved during preparation; moving them does not<br>update the prepared workspace automatically. Use a SHA for reproducibility.</p>                          |         | <p>MaxLength: 256<br>MinLength: 1<br>Pattern: <code>^[A-Za-z0-9][A-Za-z0-9._/-]*$</code><br><strong>Required</strong><br></p> |
| `credentialRef` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#secretkeyselector-v1-core" target="_blank">_SecretKeySelector_</a> | <p>CredentialRef selects a same-namespace Secret key containing the complete<br>Git HTTPS Authorization value. Only golden preparation receives this grant.</p>                                                                                        |         |                                                                                                                               |
| `credentialProvider` [_EgressCredentialProvider_](api-reference.md#egresscredentialprovider)                                                                     | <p>CredentialProvider selects a credential of an external credential provider<br>that returns the complete Git HTTPS Authorization value. The provider<br>must be registered with the egress gateway. Only golden preparation receives this grant.</p> |         |                                                                                                                               |

#### Harness

Harness defines a reusable agent runtime and infrastructure policy.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                                                                      |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------- |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                                                                 |
| `kind` _string_                                                                                                                               | `Harness`                                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                                                                 |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                                                                 |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                                                                 |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                                                 |
| `spec` [_HarnessSpec_](api-reference.md#harnessspec)                                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p>ExactlyOneOf: [kagent codex claude byo]<br><strong>Required</strong><br></p> |

#### HarnessCapabilities

HarnessCapabilities adds and drops Linux capabilities, with the fields of a Kubernetes container’s securityContext.capabilities. The lists are our own so that they can carry the limits Substrate enforces.

_Appears in:_

* [HarnessSecurityContext](api-reference.md#harnesssecuritycontext)

| Field                                                                                                                                             | Description                                                                                                                             | Default | Validation                                                                                                                                           |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `add` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#capability-v1-core" target="_blank">_Capability_</a> _array_  | <p>Add lists capabilities granted on top of the actor’s default set. Only<br>the names Substrate lets a container add are accepted.</p> |         | <p>MaxItems: 64<br>items:Enum: [AUDIT_WRITE CHOWN DAC_OVERRIDE FOWNER FSETID KILL NET_BIND_SERVICE SETFCAP SETGID SETPCAP SETUID SYS_CHROOT]<br></p> |
| `drop` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#capability-v1-core" target="_blank">_Capability_</a> _array_ | <p>Drop lists capabilities removed from the actor’s default set, named<br>without the CAP_ prefix. ALL removes the whole set.</p>       |         | <p>MaxItems: 64<br></p>                                                                                                                              |

#### HarnessResources

HarnessResources sets the compute limits of each runtime started from a Harness. Substrate requires both limits; an omitted limit uses the controller’s runtimeDefaults value.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

| Field                                                                                                                                        | Description                                                                              | Default | Validation |
| -------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------- | ---------- |
| `cpu` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#quantity-resource-api" target="_blank">_Quantity_</a>    | CPU limits the CPU of each runtime. Omitted uses runtimeDefaults.cpu.                    |         |            |
| `memory` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#quantity-resource-api" target="_blank">_Quantity_</a> | <p>Memory limits the memory of each runtime. Omitted uses<br>runtimeDefaults.memory.</p> |         |            |

#### HarnessSecurityContext

HarnessSecurityContext sets the security options of each actor that runs an agent on a Harness.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

| Field                                                                        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Default | Validation |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `capabilities` [_HarnessCapabilities_](api-reference.md#harnesscapabilities) | <p>Capabilities adds and drops Linux capabilities relative to the actor’s<br>default set. Drop applies first, so dropping ALL and adding names gives<br>exactly those names.<br>What the runtime’s process holds depends on the user its image runs as.<br>A process that runs as root, as a BYO image or a workload image<br>override may, holds the resulting capabilities itself. The built-in<br>runtimes do not run as root, so their process holds none of them: the<br>capabilities bound what a setuid-root program it starts can gain, such<br>as newuidmap for a rootless container engine. The non-root behaviour was<br>verified on the gVisor sandbox class only.</p> |         |            |

#### HarnessSpec

HarnessSpec defines a reusable runtime and its infrastructure policy.

Workload fields that only some adapters support are enforced here, one rule per adapter constraint, each written as “if adapter, then workload constraint”.

The adapter is immutable. Each adapter keeps a conversation in its own format, so a Session written under one cannot continue under another.

_Validation:_

* ExactlyOneOf: \[kagent codex claude byo]

_Appears in:_

* [Harness](api-reference.md#harness)

| Field                                                                                 | Description                                                                                                                  | Default | Validation                           |
| ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `kagent` [_KagentHarness_](api-reference.md#kagentharness)                            |                                                                                                                              |         |                                      |
| `codex` [_CodexHarness_](api-reference.md#codexharness)                               |                                                                                                                              |         |                                      |
| `claude` [_ClaudeHarness_](api-reference.md#claudeharness)                            |                                                                                                                              |         |                                      |
| `byo` [_BYOHarness_](api-reference.md#byoharness)                                     |                                                                                                                              |         |                                      |
| `workload` [_HarnessWorkload_](api-reference.md#harnessworkload)                      | Workload overrides the built-in runtime image and its command. BYO requires it.                                              |         |                                      |
| `env` [_RuntimeEnvVar_](api-reference.md#runtimeenvvar) _array_                       |                                                                                                                              |         | <p>MaxItems: 100<br></p>             |
| `securityContext` [_HarnessSecurityContext_](api-reference.md#harnesssecuritycontext) | SecurityContext sets the security options of actors started from this Harness.                                               |         |                                      |
| `resources` [_HarnessResources_](api-reference.md#harnessresources)                   | <p>Resources overrides the controller’s runtimeDefaults CPU and memory limits<br>for runtimes started from this Harness.</p> |         |                                      |
| `substrate` [_RuntimeSubstratePolicy_](api-reference.md#runtimesubstratepolicy)       |                                                                                                                              |         | <p><strong>Required</strong><br></p> |

#### HarnessWorkload

HarnessWorkload identifies the immutable runtime image used by a Harness.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

| Field                    | Description                                                                                                                                                                   | Default | Validation                                                              |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------- |
| `image` _string_         | <p>Image overrides the release’s built-in runtime image. Supported by all<br>harnesses and required by byo. It must be an OCI image reference pinned<br>by sha256 digest.</p> |         | <p>Pattern: <code>^[^[:space:]@]+@sha256:[a-f0-9]\{64\}$</code><br></p> |
| `command` _string array_ | <p>Command overrides the image entrypoint. Supported by kagent and byo<br>harnesses and required by byo; claude and codex harnesses reject it.</p>                            |         | <p>MaxItems: 32<br>MinItems: 1<br></p>                                  |
| `args` _string array_    | <p>Args overrides the image command arguments. Supported by kagent and byo<br>harnesses; claude and codex harnesses reject it.</p>                                            |         | <p>MaxItems: 64<br>MinItems: 1<br></p>                                  |

#### KagentHarness

KagentHarness configures the kagent runtime adapter.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)

| Field                                                                              | Description                                                                                                                                     | Default | Validation                                                   |
| ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------ |
| `memory` [_KagentHarnessMemory_](api-reference.md#kagentharnessmemory)             | Memory enables long-term memory for agents using this Harness.                                                                                  |         |                                                              |
| `compaction` [_KagentHarnessCompaction_](api-reference.md#kagentharnesscompaction) | <p>Compaction summarizes older session events so the prompt stays small as<br>a conversation grows. Omitted leaves the history uncompacted.</p> |         | <p>AtLeastOneOf: [compactionInterval tokenThreshold]<br></p> |

#### KagentHarnessCompaction

KagentHarnessCompaction selects the compaction strategies and the model that writes the summaries. The sliding window (compactionInterval, overlapSize) summarizes each group of completed invocations; tail retention (tokenThreshold, eventRetentionSize) bounds the prompt by summarizing everything but the most recent events once the prompt grows past a token count. At least one strategy must be configured.

_Validation:_

* AtLeastOneOf: \[compactionInterval tokenThreshold]

_Appears in:_

* [KagentHarness](api-reference.md#kagentharness)

| Field                                                                              | Description                                                                                                                                                                             | Default | Validation            |
| ---------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------------------- |
| `compactionInterval` _integer_                                                     | <p>CompactionInterval is the number of new user-initiated invocations that,<br>once fully represented in the session, triggers a sliding-window<br>compaction of those invocations.</p> |         | <p>Minimum: 1<br></p> |
| `overlapSize` _integer_                                                            | <p>OverlapSize is the number of already-compacted invocations pulled back<br>into the next sliding window so consecutive summaries overlap.</p>                                         |         | <p>Minimum: 0<br></p> |
| `tokenThreshold` _integer_                                                         | <p>TokenThreshold is the prompt token count at which tail-retention<br>compaction summarizes the history before the next model call.</p>                                                |         | <p>Minimum: 1<br></p> |
| `eventRetentionSize` _integer_                                                     | <p>EventRetentionSize is the number of most recent events that tail<br>retention keeps uncompacted.</p>                                                                                 |         | <p>Minimum: 1<br></p> |
| `summarizer` [_KagentHarnessSummarizer_](api-reference.md#kagentharnesssummarizer) | <p>Summarizer selects the model and prompt that write the summaries.<br>Omitted summarizes with the agent’s own model and the runtime’s default<br>prompt.</p>                          |         |                       |

#### KagentHarnessMemory

KagentHarnessMemory configures kagent’s long-term memory service.

_Appears in:_

* [KagentHarness](api-reference.md#kagentharness)

| Field                                                                            | Description                                                                                | Default | Validation                           |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ------- | ------------------------------------ |
| `modelConfigRef` [_ModelConfigReference_](api-reference.md#modelconfigreference) | ModelConfigRef references the embedding ModelConfig (defaulting to the Harness namespace). |         | <p><strong>Required</strong><br></p> |
| `ttlDays` _integer_                                                              | TTLDays controls how many days a stored memory entry remains valid.                        |         | <p>Minimum: 1<br></p>                |

#### KagentHarnessSummarizer

KagentHarnessSummarizer configures the model that summarizes compacted events.

_Appears in:_

* [KagentHarnessCompaction](api-reference.md#kagentharnesscompaction)

| Field                                                                            | Description                                                                                                                                                                   | Default | Validation              |
| -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ----------------------- |
| `modelConfigRef` [_ModelConfigReference_](api-reference.md#modelconfigreference) | <p>ModelConfigRef references the ModelConfig (defaulting to the Harness namespace) that<br>writes the summaries. Omitted uses the agent’s own model.</p>                      |         |                         |
| `promptTemplate` _string_                                                        | <p>PromptTemplate replaces the runtime’s default summarization prompt. It<br>must contain {conversation_history}, which the runtime replaces with the<br>rendered events.</p> |         | <p>MinLength: 1<br></p> |

#### MCPServerReference

MCPServerReference identifies an MCP server.

_Appears in:_

* [MCPToolBinding](api-reference.md#mcptoolbinding)

| Field                | Description                                                                        | Default         | Validation                                                                                                           |
| -------------------- | ---------------------------------------------------------------------------------- | --------------- | -------------------------------------------------------------------------------------------------------------------- |
| `apiGroup` _string_  | <p>APIGroup is not supported.<br>Deprecated: use Group.</p>                        |                 |                                                                                                                      |
| `group` _string_     | Group is the referenced API group. It defaults to api.kagent.dev.                  |                 | <p>MaxLength: 253<br>Pattern: <code>^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$</code><br></p> |
| `kind` _string_      | Kind is the referenced kind. It defaults to RemoteMCPServer.                       | RemoteMCPServer | <p>MaxLength: 63<br>MinLength: 1<br>Pattern: <code>^[a-zA-Z]([-a-zA-Z0-9]*[a-zA-Z0-9])?$</code><br></p>              |
| `name` _string_      | Name is the referenced server’s name.                                              |                 | <p>MaxLength: 253<br>MinLength: 1<br><strong>Required</strong><br></p>                                               |
| `namespace` _string_ | Namespace is the referenced server’s namespace. Empty means the owner’s namespace. |                 | <p>MaxLength: 63<br></p>                                                                                             |

#### MCPTool

_Appears in:_

* [RemoteMCPServerStatus](api-reference.md#remotemcpserverstatus)

| Field                  | Description | Default | Validation                           |
| ---------------------- | ----------- | ------- | ------------------------------------ |
| `name` _string_        |             |         | <p><strong>Required</strong><br></p> |
| `description` _string_ |             |         | <p><strong>Required</strong><br></p> |

#### MCPToolBinding

MCPToolBinding binds tools from an authorized MCP server.

_Appears in:_

* [ToolBinding](api-reference.md#toolbinding)

| Field                                                                | Description                                                                                                                                                                                                           | Default | Validation                                    |
| -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------------------------------------------- |
| `server` [_MCPServerReference_](api-reference.md#mcpserverreference) | Server is the MCP server that provides the tools.                                                                                                                                                                     |         | <p><strong>Required</strong><br></p>          |
| `tools` _string array_                                               | <p>Tools optionally limits which server tools are exposed. An omitted or empty<br>list exposes every tool. Harnesses that cannot enforce a partial selection<br>may expose the whole server and report a warning.</p> |         | <p>MaxItems: 50<br>items:MinLength: 1<br></p> |
| `requireApproval` _boolean_                                          | <p>RequireApproval pauses before each invocation of a tool exposed by this<br>binding. It applies to the selected tools, or to every server tool when<br>Tools is omitted or empty.</p>                               |         |                                               |

#### MistralConfig

MistralConfig contains Mistral-specific configuration options. Mistral exposes an OpenAI-compatible wire protocol; the runtime posts to {baseURL}/chat/completions with a Bearer token from MISTRAL\_API\_KEY.

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                  | Description                                                                                                                        | Default | Validation            |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ------- | --------------------- |
| `baseUrl` _string_     | Base URL for the Mistral API (overrides default <a href="https://api.mistral.ai/v1" target="_blank">https://api.mistral.ai/v1</a>) |         |                       |
| `temperature` _string_ | Temperature for sampling                                                                                                           |         |                       |
| `topP` _string_        | Top-p sampling parameter                                                                                                           |         |                       |
| `maxTokens` _integer_  | Maximum tokens to generate                                                                                                         |         | <p>Minimum: 1<br></p> |
| `timeout` _integer_    | Timeout in seconds for the underlying HTTP client                                                                                  |         | <p>Minimum: 1<br></p> |

#### ModelConfig

ModelConfig is the Schema for the modelconfigs API.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                                                       |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------------------------------------------------------------- |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                                                  |
| `kind` _string_                                                                                                                               | `ModelConfig`                                                                                                                                                                                                                                                                                                                                                                                                                                       |         |                                                                  |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                                                  |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                                                  |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                                  |
| `spec` [_ModelConfigSpec_](api-reference.md#modelconfigspec)                                                                                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p>AtMostOneOf: [actorJwt apiKeySecret tokenPassthrough]<br></p> |
| `status` [_ModelConfigStatus_](api-reference.md#modelconfigstatus)                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                                  |

#### ModelConfigReference

ModelConfigReference identifies a model.

_Appears in:_

* [AgentTemplateSpec](api-reference.md#agenttemplatespec)
* [KagentHarnessMemory](api-reference.md#kagentharnessmemory)
* [KagentHarnessSummarizer](api-reference.md#kagentharnesssummarizer)

| Field                | Description                                                                       | Default | Validation                                                                                                                                                        |
| -------------------- | --------------------------------------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `group` _string_     | Group is the referenced API group. It defaults to api.kagent.dev.                 |         | <p>MaxLength: 253<br>Pattern: <code>^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$</code><br></p>                                              |
| `kind` _string_      | Kind is the referenced kind. It defaults to ModelConfig.                          |         | <p>MaxLength: 63<br>MinLength: 1<br>Pattern: <code>^[a-zA-Z]([-a-zA-Z0-9]*[a-zA-Z0-9])?$</code><br></p>                                                           |
| `name` _string_      | Name is the referenced model’s name.                                              |         | <p>MaxLength: 253<br>MinLength: 1<br>Pattern: <code>^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$</code><br><strong>Required</strong><br></p> |
| `namespace` _string_ | Namespace is the referenced model’s namespace. Empty means the owner’s namespace. |         | <p>MaxLength: 63<br>Pattern: <code>^$|^[a-z0-9]([-a-z0-9]*[a-z0-9])?$</code><br></p>                                                                              |

#### ModelConfigSpec

ModelConfigSpec defines the desired state of ModelConfig.

_Validation:_

* AtMostOneOf: \[actorJwt apiKeySecret tokenPassthrough]

_Appears in:_

* [ModelConfig](api-reference.md#modelconfig)

| Field                                                                                     | Description                                                                                                                                                                                                                                                                                                                                                          | Default | Validation                                                                                                                       |
| ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `actorJwt` [_ActorJWT_](api-reference.md#actorjwt)                                        | <p>ActorJWT authenticates as the executing Actor through the provider’s credential header.<br>Substrate mints and injects the token at the egress gateway.</p>                                                                                                                                                                                                       |         |                                                                                                                                  |
| `model` _string_                                                                          |                                                                                                                                                                                                                                                                                                                                                                      |         | <p><strong>Required</strong><br></p>                                                                                             |
| `allowedNamespaces` [_AllowedNamespaces_](api-reference.md#allowednamespaces)             | <p>AllowedNamespaces controls which namespaces may use this model and its credentials.<br>Omitted policy permits only references from the same namespace.</p>                                                                                                                                                                                                        |         |                                                                                                                                  |
| `stream` _boolean_                                                                        | <p>Stream controls LLM response streaming for the kagent harness. Set to false<br>for model endpoints that do not support streaming. Defaults to true.</p>                                                                                                                                                                                                           | true    |                                                                                                                                  |
| `apiKeySecret` _string_                                                                   | <p>The name of the secret that contains the API key. Must be a reference to the name of a secret in the same namespace as the referencing ModelConfig.<br>For the SAPAICore provider, the secret must contain two keys: “client_id” and “client_secret”<br>(the OAuth2 client credentials for SAP AI Core). The apiKeySecretKey field is not used for SAPAICore.</p> |         |                                                                                                                                  |
| `apiKeySecretKey` _string_                                                                | <p>The key in the secret that contains the API key.<br>Not used for the SAPAICore provider (which always reads “client_id” and “client_secret” from the secret).</p>                                                                                                                                                                                                 |         |                                                                                                                                  |
| `tokenPassthrough` _boolean_                                                              | <p>TokenPassthrough enables forwarding the bearer token from incoming A2A requests<br>directly to the LLM provider as the API key. This is useful for organizations<br>with federated identity that want to avoid separate secret management.<br>Mutually exclusive with apiKeySecret.</p>                                                                           |         |                                                                                                                                  |
| `defaultHeaders` _object (keys:string, values:string)_                                    |                                                                                                                                                                                                                                                                                                                                                                      |         |                                                                                                                                  |
| `provider` [_ModelProvider_](api-reference.md#modelprovider)                              | The provider of the model                                                                                                                                                                                                                                                                                                                                            | OpenAI  | <p>Enum: [Anthropic OpenAI AzureOpenAI Ollama Gemini GeminiVertexAI AnthropicVertexAI Bedrock SAPAICore Foundry Mistral]<br></p> |
| `openAI` [_OpenAIConfig_](api-reference.md#openaiconfig)                                  | OpenAI-specific configuration                                                                                                                                                                                                                                                                                                                                        |         | <p>AtMostOneOf: [maxTokens maxCompletionTokens]<br></p>                                                                          |
| `anthropic` [_AnthropicConfig_](api-reference.md#anthropicconfig)                         | Anthropic-specific configuration                                                                                                                                                                                                                                                                                                                                     |         |                                                                                                                                  |
| `azureOpenAI` [_AzureOpenAIConfig_](api-reference.md#azureopenaiconfig)                   | Azure OpenAI-specific configuration                                                                                                                                                                                                                                                                                                                                  |         |                                                                                                                                  |
| `ollama` [_OllamaConfig_](api-reference.md#ollamaconfig)                                  | Ollama-specific configuration                                                                                                                                                                                                                                                                                                                                        |         |                                                                                                                                  |
| `gemini` [_GeminiConfig_](api-reference.md#geminiconfig)                                  | Gemini-specific configuration                                                                                                                                                                                                                                                                                                                                        |         |                                                                                                                                  |
| `geminiVertexAI` [_GeminiVertexAIConfig_](api-reference.md#geminivertexaiconfig)          | Gemini Vertex AI-specific configuration                                                                                                                                                                                                                                                                                                                              |         |                                                                                                                                  |
| `anthropicVertexAI` [_AnthropicVertexAIConfig_](api-reference.md#anthropicvertexaiconfig) | Anthropic-specific configuration                                                                                                                                                                                                                                                                                                                                     |         |                                                                                                                                  |
| `bedrock` [_BedrockConfig_](api-reference.md#bedrockconfig)                               | AWS Bedrock-specific configuration                                                                                                                                                                                                                                                                                                                                   |         |                                                                                                                                  |
| `sapAICore` [_SAPAICoreConfig_](api-reference.md#sapaicoreconfig)                         | SAP AI Core-specific configuration                                                                                                                                                                                                                                                                                                                                   |         |                                                                                                                                  |
| `foundry` [_FoundryConfig_](api-reference.md#foundryconfig)                               | Azure AI Foundry-specific configuration                                                                                                                                                                                                                                                                                                                              |         |                                                                                                                                  |
| `mistral` [_MistralConfig_](api-reference.md#mistralconfig)                               | Mistral-specific configuration                                                                                                                                                                                                                                                                                                                                       |         |                                                                                                                                  |
| `tls` [_TLSConfig_](api-reference.md#tlsconfig)                                           | <p>TLS configuration for provider connections.<br>Enables agents to connect to internal LiteLLM gateways or other providers<br>that use self-signed certificates or custom certificate authorities.</p>                                                                                                                                                              |         |                                                                                                                                  |

#### ModelConfigStatus

ModelConfigStatus defines the observed state of ModelConfig.

_Appears in:_

* [ModelConfig](api-reference.md#modelconfig)

| Field                                                                                                                                                 | Description                                                                                                                                                                                                 | Default | Validation |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `conditions` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#condition-v1-meta" target="_blank">_Condition_</a> _array_ |                                                                                                                                                                                                             |         |            |
| `observedGeneration` _integer_                                                                                                                        |                                                                                                                                                                                                             |         |            |
| `secretHash` _string_                                                                                                                                 | The secret hash stores a hash of any secrets required by the model config (i.e. api key, tls cert) to ensure agents referencing this model config detect changes to these secrets and restart if necessary. |         |            |

#### ModelDiscoveryAuth

ModelDiscoveryAuth supplies a Bearer token for discovery requests.

_Appears in:_

* [ModelProviderConfigSpec](api-reference.md#modelproviderconfigspec)

| Field                                                                                                                                                        | Description                                                                                                                                       | Default | Validation                           |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `secretRef` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#secretkeyselector-v1-core" target="_blank">_SecretKeySelector_</a> | <p>SecretRef selects the discovery Bearer token from a Secret in the<br>ModelProviderConfig’s namespace. The selected value must be nonempty.</p> |         | <p><strong>Required</strong><br></p> |

#### ModelInvocationAuth

ModelInvocationAuth selects invocation credentials using ModelConfig auth semantics. Secret references resolve in the ModelProviderConfig and generated ModelConfig namespace.

_Validation:_

* AtMostOneOf: \[actorJwt secretRef tokenPassthrough]

_Appears in:_

* [DiscoveredModelConfigTemplate](api-reference.md#discoveredmodelconfigtemplate)

| Field                                                                                                                                                        | Description                                                                                                                      | Default | Validation |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `actorJwt` [_ActorJWT_](api-reference.md#actorjwt)                                                                                                           | ActorJWT authenticates as the executing Actor. Substrate mints and injects the token.                                            |         |            |
| `secretRef` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#secretkeyselector-v1-core" target="_blank">_SecretKeySelector_</a> | <p>SecretRef selects the invocation API key from a Secret in the<br>ModelProviderConfig and generated ModelConfig namespace.</p> |         |            |
| `tokenPassthrough` _boolean_                                                                                                                                 | TokenPassthrough forwards the incoming A2A bearer token to the model provider.                                                   |         |            |

#### ModelProvider

_Underlying type:_ _string_

ModelProvider represents the model provider type

_Validation:_

* Enum: \[Anthropic OpenAI AzureOpenAI Ollama Gemini GeminiVertexAI AnthropicVertexAI Bedrock SAPAICore Foundry Mistral]

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)
* [ModelProviderConfigSpec](api-reference.md#modelproviderconfigspec)

| Field               | Description |
| ------------------- | ----------- |
| `Anthropic`         |             |
| `AzureOpenAI`       |             |
| `OpenAI`            |             |
| `Ollama`            |             |
| `Gemini`            |             |
| `GeminiVertexAI`    |             |
| `AnthropicVertexAI` |             |
| `Bedrock`           |             |
| `SAPAICore`         |             |
| `Foundry`           |             |
| `Mistral`           |             |

#### ModelProviderConfig

ModelProviderConfig is the Schema for the modelproviderconfigs API. It represents a model provider configuration with automatic model discovery.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |            |
| `kind` _string_                                                                                                                               | `ModelProviderConfig`                                                                                                                                                                                                                                                                                                                                                                                                                               |         |            |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |            |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |            |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |            |
| `spec` [_ModelProviderConfigSpec_](api-reference.md#modelproviderconfigspec)                                                                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |            |
| `status` [_ModelProviderConfigStatus_](api-reference.md#modelproviderconfigstatus)                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |            |

#### ModelProviderConfigSpec

ModelProviderConfigSpec defines the desired state of ModelProviderConfig.

_Appears in:_

* [ModelProviderConfig](api-reference.md#modelproviderconfig)

| Field                                                                                                   | Description                                                                                                                                                      | Default | Validation                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type` [_ModelProvider_](api-reference.md#modelprovider)                                                | Type is the discovery protocol. OpenAI-compatible endpoints are supported.                                                                                       |         | <p>Enum: [Anthropic OpenAI AzureOpenAI Ollama Gemini GeminiVertexAI AnthropicVertexAI Bedrock SAPAICore Foundry Mistral]<br><strong>Required</strong><br></p> |
| `endpoint` _string_                                                                                     | <p>Endpoint is the API endpoint URL for the provider.<br>If not specified, the default endpoint for the provider type will be used.</p>                          |         | <p>Pattern: <code>^https?://[^/?#@]+(/[^?#]*)?$</code><br></p>                                                                                                |
| `discoveryAuth` [_ModelDiscoveryAuth_](api-reference.md#modeldiscoveryauth)                             | <p>DiscoveryAuth authenticates requests to list models. Omit for unauthenticated discovery.<br>These credentials are never used to invoke discovered models.</p> |         |                                                                                                                                                               |
| `modelConfigTemplate` [_DiscoveredModelConfigTemplate_](api-reference.md#discoveredmodelconfigtemplate) | <p>ModelConfigTemplate configures the ModelConfigs created for discovered models<br>in this ModelProviderConfig’s namespace.</p>                                 |         |                                                                                                                                                               |

#### ModelProviderConfigStatus

ModelProviderConfigStatus defines the observed state of ModelProviderConfig.

_Appears in:_

* [ModelProviderConfig](api-reference.md#modelproviderconfig)

| Field                                                                                                                                                 | Description                                                                                       | Default | Validation |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `observedGeneration` _integer_                                                                                                                        | ObservedGeneration reflects the generation of the most recently observed ModelProviderConfig spec |         |            |
| `conditions` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#condition-v1-meta" target="_blank">_Condition_</a> _array_ | Conditions represent the latest available observations of the ModelProviderConfig’s state         |         |            |
| `modelCount` _integer_                                                                                                                                | ModelCount is the number of discovered models (for kubectl display)                               |         |            |

#### OllamaConfig

OllamaConfig contains Ollama-specific configuration options

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                                           | Description                | Default | Validation |
| ----------------------------------------------- | -------------------------- | ------- | ---------- |
| `host` _string_                                 | Host for the Ollama API    |         |            |
| `options` _object (keys:string, values:string)_ | Options for the Ollama API |         |            |

#### OpenAIAPIFormat

_Underlying type:_ _string_

OpenAIAPIFormat selects the OpenAI HTTP API shape used by the ADK runtime.

_Validation:_

* Enum: \[chatCompletions responses]

_Appears in:_

* [AzureOpenAIConfig](api-reference.md#azureopenaiconfig)
* [OpenAIConfig](api-reference.md#openaiconfig)

| Field             | Description |
| ----------------- | ----------- |
| `chatCompletions` |             |
| `responses`       |             |

#### OpenAIConfig

OpenAIConfig contains OpenAI-specific configuration options

_Validation:_

* AtMostOneOf: \[maxTokens maxCompletionTokens]

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                                                                               | Description                                                                                                                                                                                                                                                                                                                            | Default         | Validation                                            |
| ----------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------- |
| `baseUrl` _string_                                                                  | Base URL for the OpenAI API (overrides default)                                                                                                                                                                                                                                                                                        |                 |                                                       |
| `organization` _string_                                                             | Organization ID for the OpenAI API                                                                                                                                                                                                                                                                                                     |                 |                                                       |
| `temperature` _string_                                                              | Temperature for sampling                                                                                                                                                                                                                                                                                                               |                 |                                                       |
| `maxTokens` _integer_                                                               | <p>Maximum tokens to generate. Sent as the OpenAI <code>max_tokens</code> request<br>parameter, which is deprecated and rejected by reasoning models<br>(GPT-5 / o-series). For those models set maxCompletionTokens instead.<br>Mutually exclusive with maxCompletionTokens.</p>                                                      |                 | <p>Minimum: 1<br></p>                                 |
| `maxCompletionTokens` _integer_                                                     | <p>Maximum completion tokens to generate. Sent as the OpenAI<br><code>max_completion_tokens</code> request parameter (an upper bound on visible<br>output plus reasoning tokens). This is the parameter reasoning models<br>(GPT-5 / o-series) require in place of the deprecated maxTokens.<br>Mutually exclusive with maxTokens.</p> |                 | <p>Minimum: 1<br></p>                                 |
| `topP` _string_                                                                     | Top-p sampling parameter                                                                                                                                                                                                                                                                                                               |                 |                                                       |
| `frequencyPenalty` _string_                                                         | Frequency penalty                                                                                                                                                                                                                                                                                                                      |                 |                                                       |
| `presencePenalty` _string_                                                          | Presence penalty                                                                                                                                                                                                                                                                                                                       |                 |                                                       |
| `seed` _integer_                                                                    | Seed value                                                                                                                                                                                                                                                                                                                             |                 |                                                       |
| `n` _integer_                                                                       | N value                                                                                                                                                                                                                                                                                                                                |                 | <p>Minimum: 1<br></p>                                 |
| `timeout` _integer_                                                                 | Timeout                                                                                                                                                                                                                                                                                                                                |                 | <p>Maximum: 9.223372036e+09<br>Minimum: 1<br></p>     |
| `reasoningEffort` [_OpenAIReasoningEffort_](api-reference.md#openaireasoningeffort) | Reasoning effort                                                                                                                                                                                                                                                                                                                       |                 | <p>Enum: [none minimal low medium high xhigh]<br></p> |
| `apiFormat` [_OpenAIAPIFormat_](api-reference.md#openaiapiformat)                   | <p>APIFormat selects which OpenAI HTTP API the runtime uses for this model.<br>chatCompletions (default) posts to /v1/chat/completions.<br>responses posts to /v1/responses. Use responses for OpenAI-compatible<br>gateways or models that require the Responses API.</p>                                                             | chatCompletions | <p>Enum: [chatCompletions responses]<br></p>          |

#### OpenAIReasoningEffort

_Underlying type:_ _string_

OpenAIReasoningEffort represents how many reasoning tokens the model generates before producing a response. Supported values vary by model. Set to “none” to disable reasoning; some models (e.g. gpt-5.6-terra) require this to use function tools via the Chat Completions API.

_Validation:_

* Enum: \[none minimal low medium high xhigh]

_Appears in:_

* [OpenAIConfig](api-reference.md#openaiconfig)

#### PluginBundle

PluginBundle selects Agent Skills from one immutable Agent Plugins package.

_Appears in:_

* [AgentTemplateSpec](api-reference.md#agenttemplatespec)

| Field                                                        | Description                         | Default | Validation                                                             |
| ------------------------------------------------------------ | ----------------------------------- | ------- | ---------------------------------------------------------------------- |
| `source` [_ArtifactSource_](api-reference.md#artifactsource) |                                     |         | <p>ExactlyOneOf: [oci git bucket]<br><strong>Required</strong><br></p> |
| `skills` _string array_                                      | An empty selection enables nothing. |         | <p>MaxItems: 50<br>items:MinLength: 1<br></p>                          |

#### RemoteMCPServer

RemoteMCPServer is the Schema for the RemoteMCPServers API.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                                          |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --------------------------------------------------- |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                                     |
| `kind` _string_                                                                                                                               | `RemoteMCPServer`                                                                                                                                                                                                                                                                                                                                                                                                                                   |         |                                                     |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                                     |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                                     |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                     |
| `spec` [_RemoteMCPServerSpec_](api-reference.md#remotemcpserverspec)                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p>AtMostOneOf: [actorJwt tokenPassthrough]<br></p> |
| `status` [_RemoteMCPServerStatus_](api-reference.md#remotemcpserverstatus)                                                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |                                                     |

#### RemoteMCPServerProtocol

_Underlying type:_ _string_

_Validation:_

* Enum: \[SSE STREAMABLE\_HTTP]

_Appears in:_

* [RemoteMCPServerSpec](api-reference.md#remotemcpserverspec)

| Field             | Description |
| ----------------- | ----------- |
| `SSE`             |             |
| `STREAMABLE_HTTP` |             |

#### RemoteMCPServerSpec

RemoteMCPServerSpec defines the desired state of RemoteMCPServer.

_Validation:_

* AtMostOneOf: \[actorJwt tokenPassthrough]

_Appears in:_

* [RemoteMCPServer](api-reference.md#remotemcpserver)

| Field                                                                                                                                           | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Default          | Validation                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `actorJwt` [_ActorJWT_](api-reference.md#actorjwt)                                                                                              | <p>ActorJWT authenticates as the executing Actor with Authorization: Bearer.<br>Substrate injects the token; tool discovery runs inside the Actor.</p>                                                                                                                                                                                                                                                                                                                                     |                  |                                                                                                                                                                                                                                                                                                                                                                                                          |
| `description` _string_                                                                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  | <p><strong>Required</strong><br></p>                                                                                                                                                                                                                                                                                                                                                                     |
| `protocol` [_RemoteMCPServerProtocol_](api-reference.md#remotemcpserverprotocol)                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | STREAMABLE\_HTTP | <p>Enum: [SSE STREAMABLE_HTTP]<br></p>                                                                                                                                                                                                                                                                                                                                                                   |
| `url` _string_                                                                                                                                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  | <p>MinLength: 1<br><strong>Required</strong><br></p>                                                                                                                                                                                                                                                                                                                                                     |
| `headersFrom` [_ValueRef_](api-reference.md#valueref) _array_                                                                                   | <p>HeadersFrom supplies request headers. Secret-backed headers are injected by<br>the egress gateway and cannot use routing, framing, hop-by-hop,<br>proxy-authentication, or Cookie headers. At most 64 headers may be supplied.</p>                                                                                                                                                                                                                                                      |                  | <p>ExactlyOneOf: [value valueFrom]<br>MaxItems: 64<br>items:XValidation: {!has(self.valueFrom) || self.valueFrom.type != ‘Secret’ || !(self.name.lowerAscii() in [‘host’, ‘connection’, ‘content-length’, ’transfer-encoding’, ’te’, ’trailer’, ‘upgrade’, ‘keep-alive’, ‘proxy-authorization’, ‘proxy-authenticate’, ‘cookie’]) this header cannot carry an egress credential .name &#x3C;nil>}<br></p> |
| `tokenPassthrough` _boolean_                                                                                                                    | <p>TokenPassthrough forwards the bearer token from the incoming A2A request<br>to this server as its Authorization header. Requests without a caller<br>token fail. Controller tool discovery has no caller token, so servers that<br>require one should disable discovery with the kagent.dev/discovery label.</p>                                                                                                                                                                        |                  |                                                                                                                                                                                                                                                                                                                                                                                                          |
| `timeout` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#duration-v1-meta" target="_blank">_Duration_</a>        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 30s              |                                                                                                                                                                                                                                                                                                                                                                                                          |
| `sseReadTimeout` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#duration-v1-meta" target="_blank">_Duration_</a> |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |                                                                                                                                                                                                                                                                                                                                                                                                          |
| `terminateOnClose` _boolean_                                                                                                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | true             |                                                                                                                                                                                                                                                                                                                                                                                                          |
| `allowedNamespaces` [_AllowedNamespaces_](api-reference.md#allowednamespaces)                                                                   | <p>AllowedNamespaces defines which namespaces are allowed to reference this RemoteMCPServer.<br>This follows the Gateway API pattern for cross-namespace route attachments.<br>If not specified, only Agents in the same namespace can reference this RemoteMCPServer.<br>See: <a href="https://gateway-api.sigs.k8s.io/guides/multiple-ns/#cross-namespace-route-attachment" target="_blank">https://gateway-api.sigs.k8s.io/guides/multiple-ns/#cross-namespace-route-attachment</a></p> |                  |                                                                                                                                                                                                                                                                                                                                                                                                          |
| `tls` [_TLSConfig_](api-reference.md#tlsconfig)                                                                                                 | <p>TLS configuration for the upstream MCP server connection.<br>DisableVerify turns off certificate validation for development or testing.<br>Custom CA bundles are not supported. TLS must be unset for HTTP URLs.</p>                                                                                                                                                                                                                                                                    |                  |                                                                                                                                                                                                                                                                                                                                                                                                          |

#### RemoteMCPServerStatus

RemoteMCPServerStatus defines the observed state of RemoteMCPServer.

_Appears in:_

* [RemoteMCPServer](api-reference.md#remotemcpserver)

| Field                                                                                                                                                 | Description                                                                                                                                    | Default | Validation |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `observedGeneration` _integer_                                                                                                                        | <p>INSERT ADDITIONAL STATUS FIELD - define observed state of cluster<br>Important: Run “make” to regenerate code after modifying this file</p> |         |            |
| `conditions` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#condition-v1-meta" target="_blank">_Condition_</a> _array_ |                                                                                                                                                |         |            |
| `discoveredTools` [_MCPTool_](api-reference.md#mcptool) _array_                                                                                       |                                                                                                                                                |         |            |

#### RuntimeEnvVar

RuntimeEnvVar configures one literal runtime environment variable.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)
* [SandboxTemplateSpec](api-reference.md#sandboxtemplatespec)

| Field            | Description                                          | Default | Validation                                           |
| ---------------- | ---------------------------------------------------- | ------- | ---------------------------------------------------- |
| `name` _string_  |                                                      |         | <p>MinLength: 1<br><strong>Required</strong><br></p> |
| `value` _string_ | Value is a literal value, including an empty string. |         | <p><strong>Required</strong><br></p>                 |

#### RuntimeSnapshotPolicy

RuntimeSnapshotPolicy configures storage for Substrate snapshots.

_Appears in:_

* [RuntimeSubstratePolicy](api-reference.md#runtimesubstratepolicy)

| Field               | Description                                                  | Default | Validation                                                                    |
| ------------------- | ------------------------------------------------------------ | ------- | ----------------------------------------------------------------------------- |
| `location` _string_ | Location is the snapshot storage location used by Substrate. |         | <p>Pattern: <code>^[^[:space:]]+$</code><br><strong>Required</strong><br></p> |

#### RuntimeSubstratePolicy

RuntimeSubstratePolicy contains the Substrate policy shared by all runtime variants.

_Appears in:_

* [HarnessSpec](api-reference.md#harnessspec)
* [SandboxTemplateSpec](api-reference.md#sandboxtemplatespec)

| Field                                                                              | Description                                                                                           | Default | Validation                           |
| ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `workerPoolRef` [_WorkerPoolReference_](api-reference.md#workerpoolreference)      | <p>WorkerPoolRef references a WorkerPool. An omitted namespace means the<br>resource’s namespace.</p> |         | <p><strong>Required</strong><br></p> |
| `snapshotPolicy` [_RuntimeSnapshotPolicy_](api-reference.md#runtimesnapshotpolicy) | SnapshotPolicy configures runtime snapshot storage.                                                   |         | <p><strong>Required</strong><br></p> |

#### S3Object

_Underlying type:_ _struct{Endpoint string “json:"endpoint"”; Bucket string “json:"bucket"”; Key string “json:"key"”; VersionID string “json:"versionId"”; Region string “json:"region,omitempty"”}_

S3Object identifies one immutable S3 object version.

_Appears in:_

* [BucketArtifact](api-reference.md#bucketartifact)

#### SAPAICoreConfig

SAPAICoreConfig contains SAP AI Core-specific configuration options.

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)

| Field                    | Description                                                                                                                                                                                 | Default | Validation                           |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `baseUrl` _string_       | Base URL for the SAP AI Core API (e.g., <a href="https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com/" target="_blank">https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com</a>) |         | <p><strong>Required</strong><br></p> |
| `resourceGroup` _string_ | Resource group in SAP AI Core                                                                                                                                                               | default |                                      |
| `authUrl` _string_       | OAuth2 token endpoint URL (e.g., <a href="https://tenant.authentication.eu10.hana.ondemand.com/" target="_blank">https://tenant.authentication.eu10.hana.ondemand.com</a>)                  |         |                                      |

#### SandboxTemplate

SandboxTemplate defines standalone sandbox configuration. Creating one does not allocate a user sandbox. The controller prepares its reusable runtime.

| Field                                                                                                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                         | Default | Validation                           |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `apiVersion` _string_                                                                                                                         | `api.kagent.dev/v1alpha3`                                                                                                                                                                                                                                                                                                                                                                                                                           |         |                                      |
| `kind` _string_                                                                                                                               | `SandboxTemplate`                                                                                                                                                                                                                                                                                                                                                                                                                                   |         |                                      |
| `kind` _string_                                                                                                                               | <p>Kind is a string value representing the REST resource this object represents.<br>Servers may infer this from the endpoint the client submits requests to.<br>Cannot be updated.<br>In CamelCase.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds</a></p> |         |                                      |
| `apiVersion` _string_                                                                                                                         | <p>APIVersion defines the versioned schema of this representation of an object.<br>Servers should convert recognized schemas to the latest internal value, and<br>may reject unrecognized values.<br>More info: <a href="https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources" target="_blank">https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources</a></p>       |         |                                      |
| `metadata` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#objectmeta-v1-meta" target="_blank">_ObjectMeta_</a> | Refer to Kubernetes API documentation for fields of `metadata`.                                                                                                                                                                                                                                                                                                                                                                                     |         |                                      |
| `spec` [_SandboxTemplateSpec_](api-reference.md#sandboxtemplatespec)                                                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         | <p><strong>Required</strong><br></p> |
| `status` [_SandboxTemplateStatus_](api-reference.md#sandboxtemplatestatus)                                                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                     |         |                                      |

#### SandboxTemplateSpec

SandboxTemplateSpec defines standalone sandbox environment configuration.

_Appears in:_

* [SandboxTemplate](api-reference.md#sandboxtemplate)

| Field                                                                                        | Description                                                                                                                                                                                  | Default | Validation                           |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------ |
| `workspace` [_WorkspaceSpec_](api-reference.md#workspacespec)                                | <p>Workspace selects the repository captured during preparation. The<br>workload image must include Git when a Git source is configured.</p>                                                 |         |                                      |
| `workload` [_SandboxTemplateWorkload_](api-reference.md#sandboxtemplateworkload)             | Workload selects the immutable runtime image.                                                                                                                                                |         | <p><strong>Required</strong><br></p> |
| `env` [_RuntimeEnvVar_](api-reference.md#runtimeenvvar) _array_                              | <p>Env supplies runtime environment defaults.<br>Credential references do not grant permission to read the referenced Secret.</p>                                                            |         | <p>MaxItems: 100<br></p>             |
| `substrate` [_RuntimeSubstratePolicy_](api-reference.md#runtimesubstratepolicy)              | <p>Substrate configures compute placement and snapshot storage. References are<br>resolved in this template’s namespace.</p>                                                                 |         | <p><strong>Required</strong><br></p> |
| `egressPolicyRefs` [_EgressPolicyReference_](api-reference.md#egresspolicyreference) _array_ | <p>EgressPolicyRefs grants additional access in this template’s namespace.<br>Changes update the access of existing sandboxes without restarting them.<br>Names are unique across kinds.</p> |         | <p>MaxItems: 16<br></p>              |

#### SandboxTemplateStatus

SandboxTemplateStatus reports preparation of the current template inputs.

_Appears in:_

* [SandboxTemplate](api-reference.md#sandboxtemplate)

| Field                                                                                                                                                 | Description                                                                                                                                                                                                                                                                             | Default | Validation |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `observedGeneration` _integer_                                                                                                                        | ObservedGeneration is the generation considered by preparation.                                                                                                                                                                                                                         |         |            |
| `conditions` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#condition-v1-meta" target="_blank">_Condition_</a> _array_ | <p>Conditions report runtime readiness and independent egress grant admission.<br>EgressPoliciesApplied is False for EgressPolicyNotFound, InvalidEgressPolicy,<br>InvalidKind, or EgressGrantConflict; Applied means all grants are admitted.<br>Grant issues do not affect Ready.</p> |         |            |

#### SandboxTemplateWorkload

SandboxTemplateWorkload identifies available software without selecting an agent or guest entrypoint. The consumer owns startup.

_Appears in:_

* [SandboxTemplateSpec](api-reference.md#sandboxtemplatespec)

| Field            | Description                                              | Default | Validation                                                                                           |
| ---------------- | -------------------------------------------------------- | ------- | ---------------------------------------------------------------------------------------------------- |
| `image` _string_ | Image is an OCI image reference pinned by sha256 digest. |         | <p>Pattern: <code>^[^[:space:]@]+@sha256:[a-f0-9]\{64\}$</code><br><strong>Required</strong><br></p> |

#### SubAgentMode

_Underlying type:_ _string_

SubAgentMode selects how the parent invokes the subagent.

_Validation:_

* Enum: \[Handoff AsTool]

_Appears in:_

* [SubAgentToolBinding](api-reference.md#subagenttoolbinding)

| Field     | Description                                                                                                                                                                                                                                                                                                                                                                               |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Handoff` | <p>SubAgentModeHandoff hands the conversation to the subagent in the<br>parent’s Session. The parent transfers control and the subagent answers in<br>the same history. It is the default.<br></p>                                                                                                                                                                                        |
| `AsTool`  | <p>SubAgentModeAsTool calls the subagent as a tool in an ADK session of its<br>own, seeded with a copy of the parent’s state. The subagent never sees the<br>parent’s history, parallel calls cannot interfere, its state writes are not<br>copied back, and it cannot pause for human input, so its MCP tools cannot<br>require approval. An MCP URL elicitation fails the call.<br></p> |

#### SubAgentToolBinding

SubAgentToolBinding exposes a same-namespace AgentTemplate as a logical tool.

_Appears in:_

* [ToolBinding](api-reference.md#toolbinding)

| Field                                                                                                                                                                | Description                                                                                                                                                                                                                                                                                                                                | Default | Validation                                           |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------- | ---------------------------------------------------- |
| `name` _string_                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                                            |         | <p>MinLength: 1<br><strong>Required</strong><br></p> |
| `description` _string_                                                                                                                                               | Description tells the parent when to route work to this binding.                                                                                                                                                                                                                                                                           |         | <p>MinLength: 1<br><strong>Required</strong><br></p> |
| `templateRef` <a href="https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.37/#localobjectreference-v1-core" target="_blank">_LocalObjectReference_</a> | TemplateRef selects a Shared subagent compiled into the parent’s runtime using its Harness.                                                                                                                                                                                                                                                |         | <p><strong>Required</strong><br></p>                 |
| `mode` [_SubAgentMode_](api-reference.md#subagentmode)                                                                                                               | <p>Mode selects how the parent runs the subagent. Omitting it selects Handoff.<br>AsTool returns each call’s result to the parent from a fresh in-memory ADK<br>session in the same Actor. An MCP request for URL elicitation fails the<br>call. The Go ADK implements this mode. BYO images<br>must implement the binding themselves.</p> |         | <p>Enum: [Handoff AsTool]<br></p>                    |

#### TLSConfig

TLSConfig contains TLS/SSL configuration options for outbound HTTPS connections from the agent (model provider, RemoteMCPServer).

_Appears in:_

* [ModelConfigSpec](api-reference.md#modelconfigspec)
* [RemoteMCPServerSpec](api-reference.md#remotemcpserverspec)

| Field                     | Description                                                                                                                                                                                                                                                                                                            | Default | Validation |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- |
| `disableVerify` _boolean_ | <p>DisableVerify disables SSL certificate verification entirely.<br>When false (default), SSL certificates are verified.<br>When true, SSL certificate verification is disabled.<br>WARNING: This should ONLY be used in development/testing environments.<br>Production deployments MUST use proper certificates.</p> | false   |            |

#### ToolBinding

ToolBinding selects exactly one MCP or subagent tool source.

_Validation:_

* ExactlyOneOf: \[mcp subAgent]

_Appears in:_

* [AgentTemplateSpec](api-reference.md#agenttemplatespec)

| Field                                                                    | Description | Default | Validation |
| ------------------------------------------------------------------------ | ----------- | ------- | ---------- |
| `mcp` [_MCPToolBinding_](api-reference.md#mcptoolbinding)                |             |         |            |
| `subAgent` [_SubAgentToolBinding_](api-reference.md#subagenttoolbinding) |             |         |            |

#### ValueRef

ValueRef represents a configuration value

_Validation:_

* ExactlyOneOf: \[value valueFrom]

_Appears in:_

* [RemoteMCPServerSpec](api-reference.md#remotemcpserverspec)

| Field                                                     | Description | Default | Validation                                             |
| --------------------------------------------------------- | ----------- | ------- | ------------------------------------------------------ |
| `name` _string_                                           |             |         | <p>MaxLength: 256<br><strong>Required</strong><br></p> |
| `value` _string_                                          |             |         |                                                        |
| `valueFrom` [_ValueSource_](api-reference.md#valuesource) |             |         |                                                        |

#### ValueSource

ValueSource defines a source for configuration values from a Secret or ConfigMap

_Appears in:_

* [ValueRef](api-reference.md#valueref)

| Field                                                        | Description                          | Default | Validation                                                       |
| ------------------------------------------------------------ | ------------------------------------ | ------- | ---------------------------------------------------------------- |
| `type` [_ValueSourceType_](api-reference.md#valuesourcetype) |                                      |         | <p>Enum: [ConfigMap Secret]<br><strong>Required</strong><br></p> |
| `name` _string_                                              | The name of the ConfigMap or Secret. |         | <p>MaxLength: 253<br><strong>Required</strong><br></p>           |
| `key` _string_                                               | The key of the ConfigMap or Secret.  |         | <p>MaxLength: 253<br><strong>Required</strong><br></p>           |

#### ValueSourceType

_Underlying type:_ _string_

_Appears in:_

* [ValueSource](api-reference.md#valuesource)

| Field       | Description |
| ----------- | ----------- |
| `ConfigMap` |             |
| `Secret`    |             |

#### WorkerPoolReference

WorkerPoolReference identifies a Substrate WorkerPool; an omitted namespace means the owner’s namespace.

_Appears in:_

* [RuntimeSubstratePolicy](api-reference.md#runtimesubstratepolicy)

| Field                | Description | Default | Validation                                                                                                                                                        |
| -------------------- | ----------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name` _string_      |             |         | <p>MaxLength: 253<br>MinLength: 1<br>Pattern: <code>^[a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*$</code><br><strong>Required</strong><br></p> |
| `namespace` _string_ |             |         | <p>MaxLength: 63<br>Pattern: <code>^$|^[a-z0-9]([-a-z0-9]*[a-z0-9])?$</code><br></p>                                                                              |

#### WorkspaceSpec

WorkspaceSpec selects the initial files captured in the prepared runtime. An empty object selects an empty workspace.

_Appears in:_

* [AgentSpec](api-reference.md#agentspec)
* [SandboxTemplateSpec](api-reference.md#sandboxtemplatespec)

| Field                                                                              | Description                                                                                                                                                                                                                        | Default | Validation                                                                |
| ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------- |
| `repositories` [_GitWorkspaceSource_](api-reference.md#gitworkspacesource) _array_ | <p>Repositories selects the Git repositories to check out during preparation.<br>Currently, at most one repository is supported. It is checked out directly<br>into /data/workspace. An empty list leaves the workspace empty.</p> |         | <p>AtMostOneOf: [credentialRef credentialProvider]<br>MaxItems: 1<br></p> |

[A2A metadata and extension reference](a2a-metadata-and-extension-reference.md)
