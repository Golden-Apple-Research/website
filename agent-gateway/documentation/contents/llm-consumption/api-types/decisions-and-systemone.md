# Decisions and SystemOne

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Route OpenAI Decisions and TypeSafe SystemOne requests through agentgateway and track token usage.

## About

The <a href="https://developers.openai.com/api/reference/resources/decisions" target="_blank">OpenAI Decisions API</a> (`/v1/decisions`) asks a model to answer a list of questions about an input. Each question has one of three types.

* A predicate returns the probability that a statement is true.
* A choice picks one option from a list that you define, and returns the probability of each option.
* A score rates the input on a scale of levels that you define, and returns the probability of each level.

Some providers use a different API for the same kind of request. The <a href="https://docs.typesafe.ai/api/system-one" target="_blank">TypeSafe SystemOne API</a> (`/v1/systemone`) covers the same three question types, but it names and arranges the request and the reply differently. For example, SystemOne sends the input as `state` and keys the questions by name, where the OpenAI Decisions API uses `input` and a list of questions. TypeSafe accepts only requests in SystemOne API format, so a client that sends requests in OpenAI Decisions API format could not call it without a translation.

Gemini has a third API, the Gemini Decisions API (`/v1beta/decisions`), which is different from the OpenAI Decisions API. The Gemini provider accepts requests in Gemini Decisions API format only, so it rejects requests in OpenAI Decisions API or SystemOne API format.

Agentgateway translates requests and replies for all three APIs. Clients can send requests in Decisions or SystemOne API format. Agentgateway converts each request to the API that the LLM provider expects, and converts the reply back into the format that the client expects.

### Supported providers

The following providers accept Decisions and SystemOne API requests. Other providers, such as Anthropic, Bedrock, and Vertex AI, reject requests in these formats with a `400` error.

In the table, “Sent natively” means that the provider accepts the format, so agentgateway forwards the request unchanged. “Translated” means that agentgateway converts the request to the format that the provider accepts.

| Provider                                                                                                                                             | Decisions requests (`/v1/decisions`)                          | SystemOne requests (`/v1/systemone`)                          |
| ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| [OpenAI](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c)                                                                                     | Sent natively.                                                | Translated to the OpenAI Decisions API format.                |
| [TypeSafe](/broken/pages/a24181f56a1145af5ebcbb6437e5107e0187fa0e)                                                                                   | Translated to the SystemOne API format.                       | Sent natively.                                                |
| [Azure](/broken/pages/8785d3227d013adaf403de96db1f85528a2d7c95) with the `OpenAI` resource type                                                      | Sent natively.                                                | Translated to the OpenAI Decisions API format.                |
| [Azure](/broken/pages/8785d3227d013adaf403de96db1f85528a2d7c95) with the `Foundry` resource type                                                     | Translated to the SystemOne API format.                       | Sent natively.                                                |
| [Copilot](/broken/pages/842def3e1f73ee3cdc4b5a926c027ae5df675dd1) with a non-Anthropic model that supports SystemOne, such as `microsoft-decision-1` | Translated to the SystemOne API format.                       | Sent natively.                                                |
| [Gemini](/broken/pages/e891f3d2846fd681a512ea8925d61fe9864f1666#decisions)                                                                           | Translated to the Gemini Decisions API (`/v1beta/decisions`). | Translated to the Gemini Decisions API (`/v1beta/decisions`). |
| [Custom](/broken/pages/b44e2f083582b622b47a8f6a3f4a581ef2a8e84d) with `Decisions`, without `SystemOne`                                               | Sent natively.                                                | Translated to the OpenAI Decisions API format.                |
| [Custom](/broken/pages/b44e2f083582b622b47a8f6a3f4a581ef2a8e84d) with `SystemOne`, without `Decisions`                                               | Translated to the SystemOne API format.                       | Sent natively.                                                |
| [Custom](/broken/pages/b44e2f083582b622b47a8f6a3f4a581ef2a8e84d) with `Decisions` and `SystemOne`                                                    | Sent natively.                                                | Sent natively.                                                |

A custom provider must declare at least one of `Decisions` and `SystemOne`. Otherwise, it rejects both request formats with a `400` error. The error names the request format and provider:

```console
failed to process LLM request: unsupported conversion: from Decisions to provider custom
```

### How translation works

Agentgateway translates a request only when the request format differs from the format that the provider accepts. The request is converted before it reaches the provider, and the reply is converted back to the format of the client.

Some fields in one API format have no match in the other format. Review the following tables to see how each field is translated.

#### OpenAI Decisions API requests to SystemOne API

Review how agentgateway translates the fields of an OpenAI Decisions API request to a SystemOne API request.

| OpenAI Decisions API request field        | Translated SystemOne API field                                                                                                                                                                                                                                                                                                                |
| ----------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `input` as a string                       | Sent as `state`, unchanged.                                                                                                                                                                                                                                                                                                                   |
| `input` as a list of messages             | Sent as `state`, as a list of objects with the `role` and `content` of each message. If a message has a list of text parts, the parts are joined with newlines.                                                                                                                                                                               |
| An image in `input`                       | Not supported. The request is rejected with a `400` error that contains `unsupported content`.                                                                                                                                                                                                                                                |
| `questions`                               | Sent as an object keyed by question `name`. A question without a `name` is keyed by its position in the list, starting at `0`. If another question already uses that position number as its `name`, underscores are appended to the key until it is unique, such as `1_`. Two questions with the same `name` are rejected with a `400` error. |
| `type` of a question                      | `predicate` is sent as `noul`. `choice` and `score` keep their names.                                                                                                                                                                                                                                                                         |
| `choices` in a `choice` question          | Each choice value becomes a key in the `criteria` object of the SystemOne question. The value of that key is the choice `description`, or `null` if the choice has no description. Two choices with the same value are rejected with a `400` error.                                                                                           |
| `levels` in a `score` question            | Each level becomes an entry in the `criteria` list of the SystemOne question, either the level label alone or an object with the level label and description. The `probabilities` in the answer include the labels from the request.                                                                                                          |
| Other fields, such as `safety_identifier` | Dropped.                                                                                                                                                                                                                                                                                                                                      |

The reply lists the answers in the order that the provider returns them, which might differ from the order of `questions`. The `usage` field reports the input and output tokens from the provider. The `total_tokens` field is the sum of the input and output tokens.

A boolean choice value is sent as the string `true` or `false` and comes back as a boolean. A string value of `true` comes back as a string. A boolean and a string with the same text count as duplicate choice values.

The answer to a question without a `name` also has no `name`. To match answers to questions, give every question a `name`.

For example, the following Decisions request has two questions without a `name`.

```json
{
  "model": "<decisions-model>",
  "input": "I want my money back. This is the second time my order arrived broken.",
  "questions": [
    {"type": "predicate", "instructions": "Is the customer asking for a refund?"},
    {"type": "predicate", "instructions": "Is the customer angry?"}
  ]
}
```

The SystemOne provider receives the questions keyed by position, `0` and `1`.

```json
{
  "model": "<decisions-model>",
  "state": "I want my money back. This is the second time my order arrived broken.",
  "questions": {
    "0": {"type": "noul", "instructions": "Is the customer asking for a refund?"},
    "1": {"type": "noul", "instructions": "Is the customer angry?"}
  }
}
```

The following reply shows only the `answers` field. Neither answer has a `name`. If the provider returns the answers in a different order than the questions, the reply does not show which answer belongs to which question.

```json
{
  "answers": [
    {"type": "predicate", "probability": 0.81},
    {"type": "predicate", "probability": 0.93}
  ]
}
```

#### SystemOne API requests to OpenAI Decisions API

Review how agentgateway translates the fields of a SystemOne API request to an OpenAI Decisions API request.

| SystemOne API request field                          | Translated OpenAI Decisions API field                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `state` as a string                                  | Sent as `input`, unchanged.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `state` as another value, such as a list of messages | Sent as `input` text that contains the `state` value as JSON.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `questions`                                          | Sent as a list. Each question key becomes the question `name`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `type` of a question                                 | `noul` is sent as `predicate`. `choice` and `score` keep their names.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `criteria` in a `noul` question                      | The `true` and `false` descriptions are appended to the `instructions` of the `predicate` question.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `criteria` in a `choice` question                    | Each key becomes a choice `value` in `choices`. The value of that key becomes the choice `description`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `criteria` in a `score` question                     | <p>Each entry becomes a level in <code>levels</code>, as follows.</p><ul><li>A string becomes the level label.</li><li>An object with a string <code>label</code> uses that value as the level label. If <code>label</code> is the only field, the level has no description. If <code>description</code> is the only other field, its value becomes the level description. If the object has any other field, all fields except <code>label</code> are sent as a JSON description.</li><li>Any other entry, such as a number or an object without a string <code>label</code>, becomes the level label, written as JSON.</li></ul> |

The reply keys each answer by question name. Score answers include a `legend` that is built from the `criteria` in the request. The `usage` field reports the input and output tokens from the provider. SystemOne has no refusal answer. If the provider refuses to answer a question, the request fails with a `502` error.

#### Requests to a Gemini provider

Agentgateway translates both Decisions and SystemOne requests to the Gemini Decisions API (`/v1beta/decisions`), and translates the answers back to the format of the client. The translation is best effort, with the following limits:

* Decisions input can contain only `user` messages. Requests with assistant or tool messages return a `400` error. Text, image, and `input_json` content are supported. The `input_json` content is sent to Gemini as text.
* An image in Decisions input must be an `http` or `https` URL or a base64 data URL. Any other image value returns a `400` error.
* The Decisions `safety_identifier` field is dropped, because Gemini has no equivalent.
* SystemOne requests with image `assets` return a `400` error. The SystemOne `state` is sent to Gemini as one text input.
* Choice questions need at least two choices, and score questions need at least two levels. Otherwise, the request returns a `400` error.
* The response leaves out any question that Gemini does not answer or answers with a different question type. The request does not fail, so the response can have fewer answers than the request has questions.

## Before you begin

1. [Install and set up an agentgateway proxy](../../get-started/install-agentgateway.md).
2. Set up access to the [OpenAI](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c) LLM provider.

## Map the Decisions route type

Requests default to the `Completions` route type. On your OpenAI AgentgatewayBackend, map these paths:

* `/v1/decisions` to `Decisions`.
* `/v1/systemone` to `SystemOne`.

If you already set up [multiple endpoints](/broken/pages/777da9a1070186c9655b5132bb93955b152aee08), add both paths to your existing AgentgatewayBackend.

This guide uses OpenAI. For another provider in the [supported providers](decisions-and-systemone.md#supported-providers) table, add the same two `routes` entries to that provider’s AgentgatewayBackend. For example setups, see [Azure](/broken/pages/8785d3227d013adaf403de96db1f85528a2d7c95#use-decisions-on-azure) and [Gemini](/broken/pages/e891f3d2846fd681a512ea8925d61fe9864f1666#decisions).

1.  Update the `openai` AgentgatewayBackend from the OpenAI setup guide. This command replaces that AgentgatewayBackend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: openai
      namespace: agentgateway-system
    spec:
      ai:
        provider:
          openai: {}
      policies:
        auth:
          secretRef:
            name: openai-secret
        ai:
          routes:
            "/v1/decisions": "Decisions"
            "/v1/systemone": "SystemOne"
            "/v1/chat/completions": "Completions"
            "*": "Passthrough"
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#agentgatewaybackend).

    | Setting                              | Description                                                                                                                                                                                                                                                             |
    | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `ai.provider.openai`                 | The OpenAI provider. The example sets no default `model`, so each request must name its model.                                                                                                                                                                          |
    | `policies.ai.routes."/v1/decisions"` | Processes requests on this path as Decisions requests. Without this entry, the `"*": "Passthrough"` route forwards Decisions requests without processing them. If you omit `routes`, agentgateway processes every request as a chat completion.                         |
    | `policies.ai.routes."/v1/systemone"` | Processes requests on this path as SystemOne requests. The OpenAI provider receives them translated to the Decisions format. For how each field is translated, see [SystemOne API requests to OpenAI Decisions API](decisions-and-systemone.md#systemone-to-decisions). |
    | `policies.ai.routes."*"`             | Passes requests on all other paths through unchanged.                                                                                                                                                                                                                   |

## Send a Decisions request

Send a request with an input and a list of questions to the `/v1/decisions` path.

1.  Send the request. Replace `<decisions-model>` with an OpenAI model that supports the Decisions API.

    Example output:

    ```json
    {
      "model": "<decisions-model>",
      "answers": [
        {"type": "predicate", "name": "visible_damage", "probability": 0.64}
      ],
      "usage": {"input_tokens": 156, "output_tokens": 0, "total_tokens": 156}
    }
    ```
2.  Optional: Send the same question in SystemOne. Use `state` for the input and a map keyed by name for the questions.

    The `noul` question type returns the probability that a statement is true. It corresponds to `predicate` in the OpenAI Decisions API.

    Example output:

    ```json
    {
      "model": "<decisions-model>",
      "answers": {"visible_damage": {"type": "noul", "noul": 0.64}},
      "usage": {"input_tokens": 156, "output_tokens": 0}
    }
    ```

## Verify token tracking

After the request completes, check that agentgateway recorded the token usage in its metrics.

1.  Port-forward the agentgateway proxy on port 15020.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15020 &
    ```
2. Open the agentgateway <a href="http://localhost:15020/metrics" target="_blank">metrics endpoint</a>.
3. Look for the `agentgateway_gen_ai_client_token_usage` metric. The metric includes labels for the token type (`input` or `output`) and the model.

For more information about LLM metrics, see [LLM cost tracking](../cost-controls/llm-cost-tracking.md).

## Cleanup

You can remove the resources that you created in this guide.

To restore the original AgentgatewayBackend, apply the `openai` AgentgatewayBackend from [OpenAI](/broken/pages/e0a802b012ac7ab23c9893082ce06c29643dd81c) again.

To keep the AgentgatewayBackend but stop processing Decisions and SystemOne requests, remove the `"/v1/decisions": "Decisions"` and `"/v1/systemone": "SystemOne"` entries from its `routes`.

[Gemini](gemini.md)
