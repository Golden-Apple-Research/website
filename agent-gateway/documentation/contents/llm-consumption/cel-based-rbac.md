# CEL-based RBAC

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Use CEL expressions to enforce role-based access control on AI resource requests.

Use Common Expression Language (CEL) expressions to secure access to AI resources.

## About CEL-based RBAC

Agentgateway proxies use CEL expressions to match requests or responses on specific parameters, such as a request header or source address. If the request matches the condition, it is allowed. Requests that do not match any of the conditions are denied.

The policy matches on request attributes rather than on the destination, so the same pattern works for any backend. The following section shows it for an LLM provider. For an example that applies the same pattern to regular HTTP traffic, see [Authorization](/broken/pages/6ace62767ffe536e8dc64289140a3d895398b2e4).

For an overview of supported CEL expressions, see the [CEL reference](/broken/pages/607d78eec0391f399314a9e5d169ad960809cde0).

## Before you begin

1. Follow the [Get started guide](../get-started/install-agentgateway.md) to install agentgateway.
2. Follow the [Sample app guide](../install/sample-app.md) to create a gateway proxy with an HTTP listener and deploy the httpbin sample app.
3. Get the external address of the gateway and save it in an environment variable.

## Set up access to Gemini

Configure access to an LLM provider such as Gemini. You can use any other LLM provider, an MCP server, or an agent to try out CEL-based RBAC.

1.  Save your Gemini API key as an environment variable. To retrieve your API key, <a href="https://aistudio.google.com/app/apikey" target="_blank">log in to the Google AI Studio and select **API Keys**</a>.

    ```bash
    export GOOGLE_KEY=<your-api-key>
    ```
2.  Create a secret to authenticate to Google.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: v1
    kind: Secret
    metadata:
      name: google-secret
      namespace: agentgateway-system
    type: Opaque
    stringData:
      Authorization: $GOOGLE_KEY
    EOF
    ```
3.  Create an AgentgatewayBackend resource to configure an LLM provider that references the AI API key secret.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: google
      namespace: agentgateway-system
    spec:
      ai:
        provider:
          gemini:
            model: gemini-2.5-flash-lite
      policies:
        auth:
          secretRef:
            name: google-secret
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API reference](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#aibackend).

    | Setting              | Description                                                                                                                                                                                                        |
    | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | `ai.provider.gemini` | Define the Gemini provider.                                                                                                                                                                                        |
    | `gemini.model`       | The model to use to generate responses. In this example, you use the `gemini-2.5-flash-lite` model. For more models, see the <a href="https://aistudio.google.com/docs/models" target="_blank">Google AI docs</a>. |
    | `policies.auth`      | The authentication token to use to authenticate to the LLM provider. The example refers to the secret that you created in the previous step.                                                                       |
4. Create an HTTPRoute resource that routes incoming traffic to the AgentgatewayBackend. The following example sets up a route. Note that agentgateway automatically rewrites the endpoint to the appropriate chat completion endpoint of the LLM provider for you, based on the LLM provider that you set up in the AgentgatewayBackend resource.
5.  Send a request to the LLM provider API along the route that you previously created. Verify that the request succeeds and that you get back a response from the API.

    Example output:

    ```json
    {"id":"aGLEaMjbLp6p_uMPopeAoAc",
    "choices":
      [{"index":0,"message":{
          "content":"Imagine teaching a dog a trick.  You show it what to do, reward it when it's right, and correct it when it's wrong.  Eventually, the dog learns.\n\nAI is similar.  We \"teach\" computers by showing them lots of examples.  For example, to recognize cats in pictures, we show it thousands of pictures of cats, labeling each one \"cat.\"  The AI learns patterns in these pictures – things like pointy ears, whiskers, and furry bodies – and eventually, it can identify a cat in a new picture it's never seen before.\n\nThis learning process uses math and algorithms (like a secret code of instructions) to find patterns and make predictions.  Some AI is more like a dog learning tricks (learning from examples), and some is more like following a very detailed recipe (following pre-programmed rules).\n\nSo, in short: AI is about teaching computers to learn from data and make decisions or predictions, just like we teach dogs tricks.\n",
          "role":"assistant"
          },
       "finish_reason":"stop"
       }],
     "created":1757700714,
     "model":"gemini-1.5-flash-latest",
     "object":"chat.completion",
     "usage":{
         "prompt_tokens":8,
         "completion_tokens":205,
         "total_tokens":213
         }
    }
    ```

## Set up RBAC permissions for an LLM route

1.  Create an AgentgatewayPolicy with your CEL rules. The following example allows requests with the `x-llm: gemini` header.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: rbac-policy
      namespace: agentgateway-system
    spec:
      targetRefs:
        - group: gateway.networking.k8s.io
          kind: HTTPRoute
          name: google
      traffic:
        authorization:
          action: Allow
          policy:
            matchExpressions:
              - "request.headers['x-llm'] == 'gemini'"
    EOF
    ```
2.  Send a request to the LLM provider API without the `x-llm` header. Verify that the request is denied with a 403 HTTP response code.

    Example output:

    ```console
    * upload completely sent off: 109 bytes
    < HTTP/1.1 403 Forbidden
    < content-type: text/plain
    < content-length: 20

    authorization failed
    ```
3. Send another request to the LLM provider. This time, you include the `x-llm` header. Verify that the request succeeds with a 200 HTTP response code.

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete AgentgatewayPolicy rbac-policy -n agentgateway-system
kubectl delete httproute google -n agentgateway-system
kubectl delete AgentgatewayBackend google -n agentgateway-system
kubectl delete secret google-secret -n agentgateway-system
```

[Rate limiting for LLMs](rate-limiting-for-llms.md)[Metrics and logs](metrics-and-logs.md)
