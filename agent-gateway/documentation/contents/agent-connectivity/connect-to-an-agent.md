# Connect to an agent

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Route to A2A servers and securely expose their skills through agentgateway.

With agentgateway, you can route to agent-to-agent (A2A) servers and expose their tools securely.

## Before you begin

[Install and set up an agentgateway proxy](../get-started/install-agentgateway.md).

## Step 1: Set up routing to an A2A server

Deploy an A2A server, then create the resources that route traffic to it. You can route through an `AgentgatewayBackend` resource, or directly to the Service that exposes the server.

For most cases, use the `AgentgatewayBackend` approach. The `a2a` backend type represents the A2A server as a dedicated backend that you can further configure, such as by attaching policies, and it can select A2A servers that run outside your cluster. The Service-based approach requires an update to your app (the `appProtocol` setting) and is the legacy way from an earlier version of agentgateway.

{% tabs %}
{% tab title="AgentgatewayBackend" %}
Because the backend’s `a2a` type signals the A2A protocol, the Service does not need the `appProtocol` setting.

1.  Deploy the A2A server with a Deployment and a Service.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: a2a-agent
      labels:
        app: a2a-agent
    spec:
      selector:
        matchLabels:
          app: a2a-agent
      template:
        metadata:
          labels:
            app: a2a-agent
        spec:
          containers:
            - name: a2a-agent
              image: gcr.io/solo-public/docs/test-a2a-agent:latest
              ports:
                - containerPort: 9090
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: a2a-agent
    spec:
      selector:
        app: a2a-agent
      type: ClusterIP
      ports:
        - protocol: TCP
          port: 9090
          targetPort: 9090
    EOF
    ```
2.  Create an `AgentgatewayBackend` resource that defines the A2A server as a backend. The `a2a` type configures agentgateway to use the A2A protocol when it connects to the `host` and `port` that you specify.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: a2a-backend
    spec:
      a2a:
        host: a2a-agent.default.svc.cluster.local
        port: 9090
    EOF
    ```
3.  Create an HTTPRoute that routes traffic along the `/myagent` prefix path to the `AgentgatewayBackend`. The prefix path exposes the A2A server under a unique address on the gateway. However, because the A2A server requires traffic to be sent along the root path (`/`), you add a `URLRewrite` filter to the HTTPRoute that rewrites the `/myagent` prefix to `/`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: a2a
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /myagent
        filters:
        - type: URLRewrite
          urlRewrite:
            path:
              type: ReplacePrefixMatch
              replacePrefixMatch: /
        backendRefs:
          - name: a2a-backend
            group: agentgateway.dev
            kind: AgentgatewayBackend
    EOF
    ```
{% endtab %}

{% tab title="Service" %}
1.  Deploy the A2A server with a Deployment and a Service. Notice that the Service uses the `appProtocol: kgateway.dev/a2a` setting.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: a2a-agent
      labels:
        app: a2a-agent
    spec:
      selector:
        matchLabels:
          app: a2a-agent
      template:
        metadata:
          labels:
            app: a2a-agent
        spec:
          containers:
            - name: a2a-agent
              image: gcr.io/solo-public/docs/test-a2a-agent:latest
              ports:
                - containerPort: 9090
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: a2a-agent
    spec:
      selector:
        app: a2a-agent
      type: ClusterIP
      ports:
        - protocol: TCP
          port: 9090
          targetPort: 9090
          appProtocol: kgateway.dev/a2a
    EOF
    ```
2.  Create an HTTPRoute that routes traffic along the `/myagent` prefix path directly to the Service that exposes your agent. Note that this configuration requires the `appProtocol: kgateway.dev/a2a` setting on the Service, which configures agentgateway to use the A2A protocol when connecting to the Service. The `/myagent` prefix path exposes the A2A server under a unique address on the gateway. However, because the A2A server requires traffic to be sent along the root path (`/`), you add a `URLRewrite` filter to the HTTPRoute that rewrites the `/myagent` prefix to `/`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: a2a
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /myagent
        filters:
        - type: URLRewrite
          urlRewrite:
            path:
              type: ReplacePrefixMatch
              replacePrefixMatch: /
        backendRefs:
          - name: a2a-agent
            port: 9090
    EOF
    ```
{% endtab %}
{% endtabs %}

## Step 2: Verify the connection

1. Get the agentgateway address.
2.  Get the agent card through agentgateway. Agentgateway rewrites the `url` field in the card so that clients send requests to the gateway instead of the agent.

    Example output: The `url` field points to the `/myagent` path on the gateway, not to the agent’s own address. The host in `url` matches the address that you sent the request to, such as the load balancer address. Agentgateway also rewrites the agent card that the agent serves at `/.well-known/agent-card.json`, if your agent uses A2A v0.3.0 or later.

    ```json
    {
      "name": "Echo Agent",
      "description": "This agent echos the input given",
      "url": "http://localhost:8080/myagent",
      "version": "0.1.0",
      "capabilities": {
        "streaming": true,
        "pushNotifications": false,
        "stateTransitionHistory": false
      },
      "defaultInputModes": [
        "text"
      ],
      "defaultOutputModes": [
        "text"
      ],
      "skills": [
        {
          "id": "my-project-echo-skill",
          "name": "Echo Tool",
          "description": "Echos the input given",
          "tags": [
            "echo",
            "repeater"
          ],
          "examples": [
            "I will see this echoed back to me"
          ],
          "inputModes": [
            "text"
          ],
          "outputModes": [
            "text"
          ]
        }
      ]
    }
    ```
3.  As a user, send a request to the A2A server. As an assistant, the agent echoes back the message that you sent.

    Example output:

    ```json
    {
      "jsonrpc": "2.0",
      "id": "1",
      "result": {
        "id": "1",
        "message": {
          "role": "assistant",
          "parts": [
            {
              "type": "text",
              "text": "hello gateway!"
            }
          ]
        }
      }
    }
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete Deployment a2a-agent --ignore-not-found
kubectl delete Service a2a-agent --ignore-not-found
kubectl delete HTTPRoute a2a --ignore-not-found
kubectl delete AgentgatewayBackend a2a-backend --ignore-not-found
```

[About](about.md)[Connect to AWS Bedrock AgentCore](connect-to-aws-bedrock-agentcore.md)
