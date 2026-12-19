# Google Vertex AI

Understand why Vertex AI models do not run on kagent 1.0, and which providers serve the same models instead.

Neither Vertex AI provider runs on kagent 1.0. `AnthropicVertexAI` and `GeminiVertexAI` both authenticate with a Google service account key, and such a key is signed locally to obtain an access token. An agent reaches its model provider through the Agent Substrate**Agent Substrate**The runtime that kagent runs agents on. It multiplexes many sandboxed Actors onto a smaller pool of pre-started Workers, suspending idle ones to snapshots.[Learn more](../../overview/agent-substrate-architecture.md) egress gateway, which injects a static credential into an HTTP header and does not sign the request, so kagent rejects a Vertex AI ModelConfig**ModelConfig**A Kubernetes custom resource naming one model at one provider, along with the credentials to reach it. An AgentTemplate references one by name, and every agent compiled from that template calls the model that it names.[Learn more](about-model-providers.md#how-a-modelconfig-reaches-an-agent) rather than passing the key to the runtime.

kagent rejects the ModelConfig. The Agent reports the `Compatible` condition as `False` with the reason `UnsupportedConfiguration`, and does not become ready. On a `claude` Harness**Harness**A Kubernetes custom resource defining how an agent is allowed to run: which harness executes the agent, its workload image, and its WorkerPool and snapshot storage. An Agent pairs it with the AgentTemplate that it runs.[Learn more](../../overview/core-concepts.md#harness) the message names the credential.

```
environment credential "KAGENT_CLAUDE_GOOGLE_CREDENTIALS_JSON" cannot use gateway header injection; local signing and arbitrary secret environment variables are unsupported
```

On the `kagent` and `byo` runtimes the same ModelConfig fails for a second reason as well, because those runtimes mount the key as a file: `ModelConfig requires volume mounts unsupported by Substrate ActorTemplate`.

A `claude` Harness checks the key’s shape before it checks the credential, so a Secret that does not hold a service account key reports a different message first: `Claude Vertex credentials must be a service_account key in the first release`. Correcting the key does not make the ModelConfig usable. The check only moves on to the rejection that this page describes.

## Reach the same models another way

Vertex AI serves two model families, and a provider that authenticates with an API key is available for each.

| To run        | Use                                                                     | Guide                                                          |
| ------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------- |
| Claude models | `Anthropic`, or `Bedrock` on a `claude` Harness                         | [Anthropic](anthropic.md), [Amazon Bedrock](amazon-bedrock.md) |
| Gemini models | `Gemini`, which serves the same family through the Google AI Studio API | [Gemini](gemini.md)                                            |

For every credential that the gateway cannot inject, and the alternative for each, see [About model providers](about-model-providers.md#credentials-that-kagent-rejects).

## Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Gemini</strong></td><td>Reach Gemini models with an API key instead.</td><td><a href="gemini.md">gemini.md</a></td></tr><tr><td><strong>Anthropic</strong></td><td>Reach Claude models with an Anthropic API key.</td><td><a href="anthropic.md">anthropic.md</a></td></tr><tr><td><strong>About model providers</strong></td><td>Understand which credentials a Harness can run.</td><td><a href="about-model-providers.md">about-model-providers.md</a></td></tr></tbody></table>

[Gemini](gemini.md)[Mistral](mistral.md)
