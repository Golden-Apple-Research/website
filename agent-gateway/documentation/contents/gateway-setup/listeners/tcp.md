# TCP

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Create a TCP listener on your gateway proxy to route TCP traffic.

The following guide deploys a sample TCP echo app, sets up a TCP listener on the gateway, and creates a <a href="https://gateway-api.sigs.k8s.io/guides/user-guides/tcp/" target="_blank">TCPRoute</a> to the sample app.

{% hint style="info" %}
TCPRoute is generally available as `gateway.networking.k8s.io/v1` in the standard channel of the Kubernetes Gateway API since Gateway API 1.6. On Gateway API 1.3–1.5, use `v1alpha2` and the experimental channel.
{% endhint %}

## Before you begin

1. Install the Gateway API CRDs by following the [Get started guide](../../get-started/install-agentgateway.md). The standard channel is sufficient for TCPRoute on Gateway API 1.6 or later. If you use Gateway API 1.3–1.5, select the experimental channel instead.
2.  Deploy the sample TCP echo app.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: Pod
    metadata:
      labels:
        app: tcp-echo
      name: tcp-echo
      namespace: default
    spec:
      containers:
      - image: soloio/tcp-echo:latest
        imagePullPolicy: IfNotPresent
        name: tcp-echo
      restartPolicy: Always
    ---
    apiVersion: v1
    kind: Service
    metadata:
      labels:
        app: tcp-echo
      name: tcp-echo
      namespace: default
    spec:
      ports:
      - name: http
        port: 1025
        protocol: TCP
        targetPort: 1025
      selector:
        app: tcp-echo
    EOF
    ```

## Set up the Gateway for TCP routes

Create a TCP listener so that the Gateway can serve TCP traffic. In the following example, all TCP streams on port 8000 of the gateway are forwarded to port 1025 of the example TCP echo service.

1. Create a Gateway with a TCP listener.
2.  Check the status of the Gateway to make sure that your configuration is accepted. Note that in the output, a `NoConflicts` status of `False` indicates that the Gateway is accepted and does not conflict with other Gateway configuration.

    ```sh
    kubectl get gateway tcp-gateway -n agentgateway-system -o yaml
    ```

    Example output:

    ```console
    status:
      addresses:
      - type: IPAddress
        value: ${INGRESS_GW_ADDRESS}
      conditions:
      - lastTransitionTime: "2026-02-20T16:01:25Z"
        message: ""
        observedGeneration: 2
        reason: Accepted
        status: "True"
        type: Accepted
      - lastTransitionTime: "2026-02-20T16:01:25Z"
        message: ""
        observedGeneration: 2
        reason: Programmed
        status: "True"
        type: Programmed
    ```
3.  Create a ReferenceGrant to allow TCPRoutes to reference the tcp-echo service.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1beta1
    kind: ReferenceGrant
    metadata:
      name: allow-tcp-route-to-echo
      namespace: default
    spec:
      from:
        - group: gateway.networking.k8s.io
          kind: TCPRoute
          namespace: agentgateway-system
      to:
        - group: ""
          kind: Service
    EOF
    ```

## Create a TCPRoute

1. Create the TCPRoute resource.
2.  Verify that the TCPRoute is applied successfully.

    ```sh
    kubectl get tcproute/tcp-route-echo -n agentgateway-system -o yaml
    ```

    Example output:

    ```console
    status:
      parents:
      - conditions:
        - lastTransitionTime: "2024-11-21T16:22:52Z"
          message: ""
          observedGeneration: 1
          reason: Accepted
          status: "True"
          type: Accepted
        - lastTransitionTime: "2024-11-21T16:22:52Z"
          message: ""
          observedGeneration: 1
          reason: ResolvedRefs
          status: "True"
          type: ResolvedRefs
        controllerName: kgateway.dev/kgateway
        parentRef:
          group: gateway.networking.k8s.io
          kind: Gateway
          name: tcp-gateway
          namespace: agentgateway-system
          sectionName: tcp
    ```

## Verify the TCP route

Verify that the TCP route to the TCP echo app is working.

1. Get the external address of the gateway and save it in an environment variable.
2.  Send a TCP request to the external address of the TCP gateway on port 8000. You might use a tool such as telnet or netcat as in the following example.

    The output is an open session for you to send more requests.
3.  Enter any string to verify that the TCP echo service “echoes,” returning the same string back.

    ```console
    hello
    ```

    Example output:

    ```console
    hello
    hello
    ```

## Cleanup

You can remove the resources that you created in this guide.

```shell
kubectl delete -A gateways,tcproutes,pod,svc -l app=tcp-echo
```

[mTLS (FrontendTLS)](mtls-frontendtls.md)[Additional TLS settings](additional-tls-settings.md)
