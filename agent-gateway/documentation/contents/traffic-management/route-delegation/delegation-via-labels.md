# Delegation via labels

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Use labels to delegate traffic to child HTTPRoutes with the `<key>=<value>` syntax.

Use labels to delegate traffic to child HTTPRoutes. The parent HTTPRoute selects children by a label key and value, instead of by name.

## About label-based selection

In agentgateway, the parent HTTPRoute encodes a label selector in the `backendRefs.name` field by using the `<key>=<value>` syntax. Agentgateway selects any child HTTPRoute in the target namespace whose `metadata.labels[<key>]` equals `<value>`.

Use the label-selector pattern when you want to add new child HTTPRoutes to the delegation chain without updating the parent’s `backendRefs` each time. New children only need the agreed-upon label.

The following image illustrates the route delegation hierarchy:

<figure><img src="../../../.gitbook/assets/route delegation labels.svg" alt=""><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/route delegation labels dark.svg" alt=""><figcaption></figcaption></figure>

**`parent` HTTPRoute**:

* Delegates traffic as follows:
  * `/anything/team1` is delegated to HTTPRoutes in the `team1` namespace that are labeled `team: team1`.
  * `/anything/team2` is delegated to HTTPRoutes in the `team2` namespace that are labeled `team: team2`.

**`child-team1` HTTPRoute**:

* Carries the `team: team1` label and matches incoming traffic for the `/anything/team1/foo` prefix path. Routes traffic to the httpbin app in the `team1` namespace.

**`child-team2` HTTPRoute**:

* Carries the `team: team2` label and matches incoming traffic for the `/anything/team2/bar` exact path. Routes traffic to the httpbin app in the `team2` namespace.

{% hint style="info" %}
The label key and value are arbitrary. Pick a convention that makes sense for your environment, such as `team`, `app`, or `tier`. The parent and the children must agree on both the key and the value.
{% endhint %}

## Before you begin

1. Follow the [Get started guide](../../get-started/) to install agentgateway.
2. Follow the [Sample app guide](../../install/sample-app.md) to create the `agentgateway-proxy` Gateway with an HTTP listener.
3. Get the external address of the agentgateway proxy and save it in an environment variable.
4.  Create the namespaces for `team1` and `team2`.

    ```sh
    kubectl create namespace team1
    kubectl create namespace team2
    ```
5.  Allow the parent HTTPRoute to delegate to child HTTPRoutes in the `team1` and `team2` namespaces. A child HTTPRoute that omits the `parentRefs` field requires a ReferenceGrant in its own namespace when the parent is in a different namespace. Without the grant, the child is never attached to the parent, and requests along the delegated path return a 404 response. A child that names the parent in `parentRefs` does not need a grant.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1beta1
    kind: ReferenceGrant
    metadata:
      name: allow-delegation
      namespace: team1
    spec:
      from:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        namespace: agentgateway-system
      to:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
    ---
    apiVersion: gateway.networking.k8s.io/v1beta1
    kind: ReferenceGrant
    metadata:
      name: allow-delegation
      namespace: team2
    spec:
      from:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
        namespace: agentgateway-system
      to:
      - group: gateway.networking.k8s.io
        kind: HTTPRoute
    EOF
    ```
6.  Deploy the httpbin app into both namespaces. The httpbin app exposes endpoints such as `/anything/...`, `/headers`, and `/delay/N` that are useful for verifying routing and policy behavior.

    ```sh
    curl -sL https://raw.githubusercontent.com/kgateway-dev/kgateway/main/examples/httpbin.yaml \
      | awk 'BEGIN{skip=0} /^kind: Namespace$/{skip=1} skip==0{print} /^---$/{skip=0}' \
      | sed 's/namespace: httpbin/namespace: team1/g' \
      | kubectl apply -f -

    curl -sL https://raw.githubusercontent.com/kgateway-dev/kgateway/main/examples/httpbin.yaml \
      | awk 'BEGIN{skip=0} /^kind: Namespace$/{skip=1} skip==0{print} /^---$/{skip=0}' \
      | sed 's/namespace: httpbin/namespace: team2/g' \
      | kubectl apply -f -
    ```
7.  Verify that the httpbin apps are up and running.

    ```sh
    kubectl get pods -n team1
    kubectl get pods -n team2
    ```

    Example output:

    ```
    NAME                       READY   STATUS    RESTARTS   AGE
    httpbin-6bc5b79755-xlvjf   3/3     Running   0          7s
    NAME                       READY   STATUS    RESTARTS   AGE
    httpbin-6bc5b79755-twxq9   3/3     Running   0          6s
    ```

## Setup

1.  Create the parent HTTPRoute that matches incoming traffic on the `delegation.example` domain. The HTTPRoute specifies two routes:

    * `/anything/team1` delegates to HTTPRoutes in the `team1` namespace that have the `team: team1` label, by encoding `team=team1` in the `backendRefs.name` field.
    * `/anything/team2` delegates to HTTPRoutes in the `team2` namespace that have the `team: team2` label.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: parent
      namespace: agentgateway-system
    spec:
      parentRefs:
      - name: agentgateway-proxy
      hostnames:
      - delegation.example
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /anything/team1
        backendRefs:
        - group: gateway.networking.k8s.io
          kind: HTTPRoute
          name: team=team1
          namespace: team1
      - matches:
        - path:
            type: PathPrefix
            value: /anything/team2
        backendRefs:
        - group: gateway.networking.k8s.io
          kind: HTTPRoute
          name: team=team2
          namespace: team2
    EOF
    ```
2.  Create the `child-team1` HTTPRoute in the `team1` namespace. The HTTPRoute carries the `team: team1` label and matches traffic on the `/anything/team1/foo` path prefix. Without that label, the parent does not select this child as a delegation target.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: child-team1
      namespace: team1
      labels:
        team: team1
    spec:
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /anything/team1/foo
        backendRefs:
        - name: httpbin
          port: 8000
    EOF
    ```
3.  Create the `child-team2` HTTPRoute in the `team2` namespace with the `team: team2` label.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: child-team2
      namespace: team2
      labels:
        team: team2
    spec:
      rules:
      - matches:
        - path:
            type: Exact
            value: /anything/team2/bar
        backendRefs:
        - name: httpbin
          port: 8000
    EOF
    ```
4.  Send a request to the `delegation.example` domain along the `/anything/team1/foo` path. Verify that you get a 200 HTTP response.

    Example output:

    ```
    HTTP/1.1 200 OK
    access-control-allow-credentials: true
    access-control-allow-origin: *
    content-type: application/json; encoding=utf-8
    server: agentgateway
    ```
5.  Send a request along the `/anything/team2/bar` path. Verify that you get a 200 HTTP response.

    Example output:

    ```
    HTTP/1.1 200 OK
    access-control-allow-credentials: true
    access-control-allow-origin: *
    content-type: application/json; encoding=utf-8
    server: agentgateway
    ```
6.  Optionally, verify that an unlabeled HTTPRoute in `team1` does not receive traffic from the parent.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: child-team1-unlabeled
      namespace: team1
    spec:
      rules:
      - matches:
        - path:
            type: PathPrefix
            value: /anything/team1/baz
        backendRefs:
        - name: httpbin
          port: 8000
    EOF
    ```

    Send a request to `/anything/team1/baz` and verify that you get a 404 HTTP response, because the route is missing the `team: team1` label.

    Example output:

    ```
    HTTP/1.1 404 Not Found
    content-type: text/plain
    server: agentgateway
    ```

    Clean up the unlabeled route.

    ```sh
    kubectl delete httproute child-team1-unlabeled -n team1
    ```

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete httproute parent -n agentgateway-system
kubectl delete httproute child-team1 -n team1
kubectl delete httproute child-team2 -n team2
kubectl delete namespaces team1 team2
```

[Basic example](basic-example.md)[Multi-level delegation](multi-level-delegation.md)
