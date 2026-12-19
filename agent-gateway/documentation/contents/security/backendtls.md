# BackendTLS

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Originate one-way TLS connections from the Gateway to backend services.

Originate a one-way TLS connection from the Gateway to a backend.

{% hint style="info" %}
BackendTLSPolicy is generally available in the standard channel of the Kubernetes Gateway API since version 1.4.0. You do not need the experimental CRDs to use it. For details, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-types/policy/backendtlspolicy/" target="_blank">upstream BackendTLSPolicy documentation</a>.
{% endhint %}

## About one-way TLS

When you configure a TLS listener on your Gateway, the Gateway typically terminates incoming TLS traffic and forwards the unencrypted traffic to the backend service. However, you might have a service that only accepts TLS connections, or you want to forward traffic to a secured backend service that is external to the cluster.

You can use the <a href="https://gateway-api.sigs.k8s.io/reference/api-types/policy/backendtlspolicy/" target="_blank">Kubernetes Gateway API BackendTLSPolicy</a> to configure TLS origination from the Gateway to a service in the cluster. This policy supports simple, one-way TLS use cases.

### CA certificate sources

In a BackendTLSPolicy, the CA certificate that verifies the backend comes from a Kubernetes ConfigMap, or from a ClusterTrustBundle if your cluster serves the ClusterTrustBundle API. ClusterTrustBundle support is experimental. The gateway rejects a `validation.caCertificateRefs` entry that refers to any other kind of resource.

A ClusterTrustBundle is a cluster-scoped resource in the `certificates.k8s.io` API group that holds one or more PEM-encoded CA certificates in its `spec.trustBundle` field. To use one, set the `group` and `kind` fields of the reference, as in the following example. For the full steps, see [CA certificate in a ClusterTrustBundle](backendtls.md#clustertrustbundle-ca).

```yaml
validation:
  hostname: "example.com"
  caCertificateRefs:
  - group: certificates.k8s.io
    kind: ClusterTrustBundle
    name: example-ca
```

If you keep your CA certificates in Kubernetes Secrets, such as when a Secret is issued by cert-manager or synced from an external secret store, use the AgentgatewayPolicy resource instead. The `tls.caCertificateRefs` field in this resource takes an optional `kind` setting that you can set to `ConfigMap` (the default) or `Secret`. Either source provides the certificate in a `ca.crt` key by default. To read the certificate from another key, set the optional `key` setting to that key name. This setting helps when a trust-manager bundle or an external secret store writes the certificate under a descriptive name, or when one object holds several bundles. For an example, see [CA certificate in a Secret](backendtls.md#secret-ca).

{% hint style="info" %}
The `key` setting applies only to the `caCertificateRefs` field in the AgentgatewayPolicy and AgentgatewayBackend resources. A BackendTLSPolicy and a Gateway listener’s `frontendValidation` field use the Kubernetes Gateway API reference type, which has no key setting. A ConfigMap or Secret that those references name must hold the certificate in the `ca.crt` key.
{% endhint %}

The `tls.caCertificateRefs` field is available in each place that the AgentgatewayPolicy and AgentgatewayBackend resources configure backend TLS, such as `spec.backend.tls` in a policy, `spec.policies.tls` in a backend, and the per-target `policies.tls` settings of an MCP or LLM backend.

## About this guide

In this guide, you learn how to originate one-way TLS connections for the following services:

* [**In-cluster service**](backendtls.md#in-cluster-service): An NGINX server that is configured with a self-signed TLS certificate and deployed to the same cluster as the Gateway. You use a BackendTLSPolicy to originate TLS connections to NGINX.
* [**External service**](backendtls.md#external-service): The `httpbin.org` hostname, which represents an external service that you want to originate a TLS connection to. You use a BackendTLSPolicy resource to originate TLS connections to that hostname.
* [**CA certificate in a ClusterTrustBundle**](backendtls.md#clustertrustbundle-ca): The same NGINX server, but with the CA certificate stored in a ClusterTrustBundle instead of a ConfigMap. You use a BackendTLSPolicy to originate TLS connections to NGINX.
* [**CA certificate in a Secret**](backendtls.md#secret-ca): The same NGINX server, but with the CA certificate stored in a Kubernetes Secret instead of a ConfigMap. You use an AgentgatewayPolicy to originate TLS connections to NGINX.
* [**Client certificate from files**](backendtls.md#client-cert-files): A second NGINX server that requires a client certificate. You mount the client certificate and key into the gateway proxy pod, and use an AgentgatewayPolicy to originate mutual TLS connections to NGINX with files that rotate without a restart.

## Before you begin

1. Follow the [Get started guide](../get-started/install-agentgateway.md) to install agentgateway.
2. Follow the [Sample app guide](../install/sample-app.md) to create a gateway proxy with an HTTP listener and deploy the httpbin sample app.
3. Get the external address of the gateway and save it in an environment variable.

## In-cluster service

Deploy an NGINX server in your cluster that is configured for TLS traffic. Then, instruct the gateway proxy to terminate TLS traffic at the gateway and originate a new TLS connection from the gateway proxy to the NGINX server.

### Create sample certificates

Create a CA and a server certificate for the `example.com` hostname. If you already have your own certificates such as from a CA provider, update the steps accordingly.

{% hint style="warning" %}
Self-signed certificates are used for demonstration purposes. Do not use self-signed certificates in production environments. Instead, use certificates that are issued from a trusted Certificate Authority.
{% endhint %}

1.  Create the `example_certs` directory and navigate to this directory.

    ```sh
    mkdir -p example_certs && cd example_certs
    ```
2.  Create self-signed certificates for the Certificate Authority (CA) that you later use to sign the server certificate.

    ```sh
    # Create CA private key
    openssl genrsa -out ca-key.pem 2048

    # Create CA certificate (valid for 1 year)
    openssl req -new -x509 -days 365 -key ca-key.pem -out ca-cert.pem \
      -subj "/CN=Test CA/O=Test Org"
    ```
3.  Create a server certificate for the `example.com` hostname that is signed by the CA that you created in the previous step.

    ```sh
    # Create server private key
    openssl genrsa -out server-key.pem 2048

    # Create server certificate signing request
    openssl req -new -key server-key.pem -out server.csr \
      -subj "/CN=example.com/O=Test Org"

    # Create server certificate signed by CA (valid for 1 year)
    openssl x509 -req -days 365 -in server.csr -CA ca-cert.pem -CAkey ca-key.pem \
      -CAcreateserial -out server-cert.pem \
      -extensions v3_req -extfile <(echo "[v3_req]"; \
        echo "basicConstraints=CA:FALSE"; \
        echo "keyUsage=digitalSignature,keyEncipherment"; \
        echo "extendedKeyUsage=serverAuth"; \
        echo "subjectAltName=DNS:example.com,DNS:*.example.com")
    ```

### Deploy the sample app

Deploy an NGINX server that serves HTTPS traffic. The NGINX server presents the server certificate, and the gateway proxy later uses the CA certificate to verify it.

1.  Store the server certificate and key in a Kubernetes secret that the NGINX server mounts.

    ```sh
    kubectl create secret tls nginx-server-cert \
      --cert=server-cert.pem \
      --key=server-key.pem \
      -n agentgateway-system
    ```
2.  Deploy the NGINX server and a Service that exposes it on HTTPS port 8443.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: nginx-conf
      namespace: agentgateway-system
      labels:
        app: nginx
    data:
      nginx.conf: |
        events {}
        http {
          server {
              listen              443 ssl;
              server_name         example.com;
              ssl_certificate     /etc/nginx/certs/tls.crt;
              ssl_certificate_key /etc/nginx/certs/tls.key;
              location / {
                return 200 "hello from nginx\n";
              }
          }
        }
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: nginx
      namespace: agentgateway-system
      labels:
        app: nginx
    spec:
      replicas: 1
      selector:
        matchLabels:
          app.kubernetes.io/name: nginx
      template:
        metadata:
          labels:
            app.kubernetes.io/name: nginx
        spec:
          containers:
          - name: nginx
            image: nginx:stable
            ports:
            - containerPort: 443
              name: https-web-svc
            volumeMounts:
            - name: nginx-conf
              mountPath: /etc/nginx/nginx.conf
              subPath: nginx.conf
            - name: server-cert
              mountPath: /etc/nginx/certs
              readOnly: true
          volumes:
          - name: nginx-conf
            configMap:
              name: nginx-conf
          - name: server-cert
            secret:
              secretName: nginx-server-cert
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: nginx
      namespace: agentgateway-system
      labels:
        app: nginx
    spec:
      selector:
        app.kubernetes.io/name: nginx
      ports:
      - protocol: TCP
        port: 8443
        targetPort: https-web-svc
        name: https
    EOF
    ```
3.  Verify that the NGINX server is running.

    ```shell
    kubectl get pods -l app.kubernetes.io/name=nginx -n agentgateway-system
    ```

    Example output:

    ```
    NAME                     READY   STATUS    RESTARTS   AGE
    nginx-7c8f9d5b4c-x2vlq   1/1     Running   0          9s
    ```

### Originate TLS connections

Create a BackendTLSPolicy for the NGINX workload.

1.  Create a Kubernetes ConfigMap that has the CA certificate the Gateway uses to verify the NGINX server. The CA certificate must be in the `ca.crt` key.

    ```sh
    kubectl create configmap ca \
      --from-file=ca.crt=ca-cert.pem \
      -n agentgateway-system
    ```
2.  Create the TLS policy. The `v1` BackendTLSPolicy requires Kubernetes Gateway API version 1.4 or later. The standard channel is sufficient.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: BackendTLSPolicy
    metadata:
      name: tls-policy
      namespace: agentgateway-system
      labels:
        app: nginx
    spec:
      targetRefs:
      - group: ""
        kind: Service
        name: nginx
      validation:
        hostname: "example.com"
        caCertificateRefs:
        - group: ""
          kind: ConfigMap
          name: ca
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-types/policy/backendtlspolicy/" target="_blank">Kubernetes Gateway API docs</a>.

    | Setting                        | Description                                                                                                                                                                                                                                                                                                                                       |
    | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `targetRefs`                   | <p>The service that you want the Gateway to originate a TLS connection to, such as the NGINX server.<br><br><strong>Agentgateway proxies</strong>: Even if you use a Backend for selector-based destinations, you still need to target the backing Service and the <code>sectionName</code> of the port that you want the policy to apply to.</p> |
    | `validation.hostname`          | The hostname that matches the NGINX server certificate. The gateway verifies this hostname against the Subject Alternative Names (SANs) or Common Name (CN) in the server certificate.                                                                                                                                                            |
    | `validation.caCertificateRefs` | The ConfigMap that has the CA certificate used to verify the backend, in a `ca.crt` key. For the NGINX deployment in this guide, use the CA that signed the NGINX server certificate.                                                                                                                                                             |
3.  Create an HTTPRoute that routes traffic to the NGINX server on the `example.com` hostname and HTTPS port 8443. Note that the parent Gateway is the sample `http` Gateway resource that you created [before you began](backendtls.md#before-you-begin).

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: nginx-route
      namespace: agentgateway-system
      labels:
       app: nginx
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
      - "example.com"
      rules:
      - backendRefs:
        - name: nginx
          port: 8443
    EOF
    ```
4.  Send a request to the NGINX server and verify that you get back a 200 HTTP response code.

    Example output:

    ```
    * Host localhost:8080 was resolved.
    * IPv6: ::1
    * IPv4: 127.0.0.1
    *   Trying [::1]:8080...
    * Connected to localhost (::1) port 8080
    > GET / HTTP/1.1
    > Host: example.com:8080
    > User-Agent: curl/8.7.1
    > Accept: */*
    > 
    * Request completely sent off
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ```

    The HTTPRoute forwards the request to the NGINX server on port 8443, and the NGINX server accepts only TLS on that port. A 200 response means that the gateway proxy originated a TLS connection to the backend successfully. If the BackendTLSPolicy names a CA that did not sign the server certificate, or a hostname that the server certificate does not include, the gateway proxy rejects the server certificate and requests fail with a 503 HTTP response code. The proxy logs record the reason in the `error` field of the request. For a CA that did not sign the certificate, the error is `invalid peer certificate: UnknownIssuer`. For a hostname that the certificate does not include, the error starts with `invalid peer certificate: certificate not valid for name`.

    For other errors that invalid TLS settings cause, see [Invalid backend TLS settings](backendtls.md#invalid-tls-settings).

## External service

Set up an AgentgatewayBackend resource that represents your external service. Then, use a BackendTLSPolicy to instruct the gateway proxy to originate a TLS connection from the gateway proxy to the external service.

1.  Create an AgentgatewayBackend resource that represents your external service. In this example, you use a static backend that routes traffic to the `httpbin.org` site. Make sure to include the HTTPS port 443 so that traffic is routed to this port.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayBackend
    metadata:
      name: httpbin-org
      namespace: agentgateway-system
    spec:
      static:
        host: httpbin.org
        port: 443
    EOF
    ```
2.  Create a TLS policy that originates a TLS connection to the AgentgatewayBackend that you created in the previous step. To originate the TLS connection, you use known trusted CA certificates.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: BackendTLSPolicy
    metadata:
      name: httpbin-org
      namespace: agentgateway-system
    spec:
      targetRefs:
        - name: httpbin-org
          kind: AgentgatewayBackend
          group: agentgateway.dev
      validation:
        hostname: httpbin.org
        wellKnownCACertificates: System
    EOF
    ```
3.  Create an HTTPRoute that rewrites traffic on the `httpbin-external.example` domain to the `httpbin.org` hostname and routes traffic to your Backend.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-org
      namespace: agentgateway-system
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
      - "httpbin-external.example"
      rules:
        - matches:
          - path:
              type: PathPrefix
              value: /anything
          backendRefs:
          - name: httpbin-org
            kind: AgentgatewayBackend
            group: agentgateway.dev
          filters:
          - type: URLRewrite
            urlRewrite:
              hostname: httpbin.org
    EOF
    ```
4.  Send a request to the `httpbin-external.example` domain. Verify that the host is rewritten to `https://httpbin.org/anything` and that you get back a 200 HTTP response code.

    Example output:

    ```console
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    {
      "args": {}, 
      "data": "", 
      "files": {}, 
      "form": {}, 
      "headers": {
        "Accept": "*/*", 
        "Host": "httpbin.org", 
        "User-Agent": "curl/8.7.1", 
        "X-Amzn-Trace-Id": "Root=1-6881126a-03bfc90450805b9703e66e78", 
        "X-Envoy-Expected-Rq-Timeout-Ms": "15000", 
        "X-Envoy-External-Address": "10.0.X.XXX"
      }, 
      "json": null, 
      "method": "GET", 
      "origin": "10.0.X.XXX, 3.XXX.XXX.XXX", 
      "url": "https://httpbin.org/anything"
    }
    ```

## CA certificate in a ClusterTrustBundle

{% hint style="warning" %}
This feature is experimental. Try it out, see how it helps, and provide us feedback in GitHub or Discord. But keep in mind that it is subject to change and not supported for production.
{% endhint %}

A BackendTLSPolicy can read the CA certificate from a ClusterTrustBundle instead of a ConfigMap. A ClusterTrustBundle is cluster-scoped, so you can keep one set of CA certificates for BackendTLSPolicies in every namespace.

Agentgateway uses the `certificates.k8s.io/v1` version of the ClusterTrustBundle API, which Kubernetes serves by default in version 1.37 and later. The `v1beta1` version that earlier Kubernetes versions can serve is not supported. The controller checks for the API when it starts. If your cluster starts to serve the API after you install agentgateway, restart the controller.

This section reuses the NGINX server, the `tls-policy` BackendTLSPolicy, and the `nginx-route` HTTPRoute that you created in the [In-cluster service](backendtls.md#in-cluster-service) section.

1.  Verify that the controller found the ClusterTrustBundle API. The GatewayClass lists the `ClusterTrustBundle` feature only if the cluster serves the API.

    ```sh
    kubectl get gatewayclass agentgateway \
      -o jsonpath='{.status.supportedFeatures[*].name}' | tr ' ' '\n' | grep ClusterTrustBundle
    ```

    Example output:

    ```
    ClusterTrustBundle
    ```

    If the command returns no output, use a ConfigMap as the CA source instead.
2.  Create a ClusterTrustBundle that has the CA certificate that signed the NGINX server certificate. Run the command from the directory that has the `ca-cert.pem` file.

    ```sh
    kubectl apply -f- <<EOF
    apiVersion: certificates.k8s.io/v1
    kind: ClusterTrustBundle
    metadata:
      name: example-ca
    spec:
      trustBundle: |
    $(sed 's/^/    /' ca-cert.pem)
    EOF
    ```

    Example output:

    ```
    clustertrustbundle.certificates.k8s.io/example-ca created
    ```
3.  Update the BackendTLSPolicy to read the CA certificate from the ClusterTrustBundle.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: BackendTLSPolicy
    metadata:
      name: tls-policy
      namespace: agentgateway-system
      labels:
        app: nginx
    spec:
      targetRefs:
      - group: ""
        kind: Service
        name: nginx
      validation:
        hostname: "example.com"
        caCertificateRefs:
        - group: certificates.k8s.io
          kind: ClusterTrustBundle
          name: example-ca
    EOF
    ```

    Example output:

    ```
    backendtlspolicy.gateway.networking.k8s.io/tls-policy configured
    ```
4.  Check the conditions of the BackendTLSPolicy.

    ```sh
    kubectl get backendtlspolicy tls-policy -n agentgateway-system \
      -o jsonpath='{range .status.ancestors[0].conditions[*]}{.type}={.status} {.reason}{"\n"}{end}'
    ```

    Example output:

    ```
    Accepted=True Accepted
    ResolvedRefs=True ResolvedRefs
    ```

    If the cluster does not serve the ClusterTrustBundle API, the `ResolvedRefs` condition is `False` with the `InvalidKind` reason and the message `the cluster does not serve the ClusterTrustBundle API`.
5.  Send a request to the NGINX server and verify that you get back a 200 HTTP response code.

    *   **Cloud Provider LoadBalancer**

        ```sh
        curl -vi http://$INGRESS_GW_ADDRESS:80/ -H "host: example.com:80"
        ```
    *   **Port-forward for local testing**

        ```sh
        curl -vi http://localhost:8080/ -H "host: example.com:8080"
        ```

    Example output:

    ```
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ```

    When you update the certificates in the ClusterTrustBundle, the gateway uses the new certificates without a restart.

You can also use a ClusterTrustBundle to validate client certificates on a Gateway listener. For more information, see [Mutual TLS listeners](../gateway-setup/listeners/mtls-frontendtls.md#ca-sources).

## CA certificate in a Secret

A BackendTLSPolicy cannot read the CA certificate from a Secret. To verify a backend by using a CA certificate that is stored in a Kubernetes Secret, use the AgentgatewayPolicy resource instead, and set `kind: Secret` in the `caCertificateRefs` field.

This section reuses the NGINX server and the `nginx-route` HTTPRoute that you created in the [In-cluster service](backendtls.md#in-cluster-service) section.

1.  Delete the BackendTLSPolicy that you created earlier so that the AgentgatewayPolicy is the only source of backend TLS settings for the NGINX server.

    ```sh
    kubectl delete backendtlspolicy tls-policy -n agentgateway-system --ignore-not-found
    ```
2.  Create a Kubernetes Secret that has the same CA certificate that you stored in the ConfigMap earlier. This example uses the `ca.crt` key, which is the default key for a Secret and a ConfigMap alike. To store the certificate under another key, such as `corporate-roots.pem`, name that key in the policy in the next step.

    ```sh
    kubectl create secret generic nginx-ca \
      --from-file=ca.crt=ca-cert.pem \
      -n agentgateway-system
    ```
3.  Create an AgentgatewayPolicy that originates TLS to the NGINX server and verifies the server certificate by using the Secret.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: nginx-backend-tls
      namespace: agentgateway-system
      labels:
        app: nginx
    spec:
      targetRefs:
      - group: ""
        kind: Service
        name: nginx
        sectionName: "8443"
      backend:
        tls:
          caCertificateRefs:
          - name: nginx-ca
            kind: Secret
          sni: example.com
          verifySubjectAltNames:
          - example.com
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#backendtls).

    | Setting                             | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
    | ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `targetRefs`                        | The Service that you want the Gateway to originate a TLS connection to. Use `sectionName` to select the port that the policy applies to. For a Service, `sectionName` must be the numeric port, such as `"8443"`, and not the name of the port.                                                                                                                                                                                                               |
    | `backend.tls.caCertificateRefs`     | The CA certificate source that has the certificate used to verify the backend. Set `kind` to `Secret` to read the certificate from a Kubernetes Secret, or omit `kind` to read it from a ConfigMap. The gateway does not fall back between sources, so if a Secret and a ConfigMap have the same name, only the source that the `kind` field selects is used. The certificate is read from the `ca.crt` key unless you set `key` to another key name.         |
    | `backend.tls.sni`                   | The Server Name Indication (SNI) value to send in the TLS handshake. If you do not set `verifySubjectAltNames`, the gateway proxy also checks the server certificate against this value. If you do not set `sni`, the gateway proxy uses the destination instead. For a Kubernetes Service, the destination is the IP address of the Service endpoint and not the DNS name of the Service, so it does not match the NGINX server certificate in this example. |
    | `backend.tls.verifySubjectAltNames` | The Subject Alternative Names (SANs) that the server certificate must contain. When set, the gateway proxy verifies these names instead of the SNI value or the destination. If unset, the gateway proxy verifies the `sni` value, or the destination if `sni` is also unset.                                                                                                                                                                                 |
4.  Send a request to the NGINX server and verify that you get back a 200 HTTP response code.

    *   **Cloud Provider LoadBalancer**

        ```sh
        curl -vi http://$INGRESS_GW_ADDRESS:80/ -H "host: example.com:80"
        ```
    *   **Port-forward for local testing**

        ```sh
        curl -vi http://localhost:8080/ -H "host: example.com:8080"
        ```

    Example output:

    ```
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ```

### Read the certificate from another key

A CA source does not have to store the certificate in the `ca.crt` key. Set the `key` field to read the bundle from another key in the same Secret or ConfigMap. This setting helps when a trust-manager bundle or an external secret store writes the certificate under a descriptive name, or when one object holds several bundles.

1.  Store the same CA certificate in a Secret under a different key.

    ```sh
    kubectl create secret generic nginx-ca-custom-key \
      --from-file=corporate-roots.pem=ca-cert.pem \
      -n agentgateway-system
    ```
2.  Update the AgentgatewayPolicy to name that key.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: nginx-backend-tls
      namespace: agentgateway-system
      labels:
        app: nginx
    spec:
      targetRefs:
      - group: ""
        kind: Service
        name: nginx
        sectionName: "8443"
      backend:
        tls:
          caCertificateRefs:
          - name: nginx-ca-custom-key
            kind: Secret
            key: corporate-roots.pem
          sni: example.com
          verifySubjectAltNames:
          - example.com
    EOF
    ```
3.  Send another request to the NGINX server. You still get back a 200 HTTP response code, because the gateway now reads the CA certificate from the `corporate-roots.pem` key.

    *   **Cloud Provider LoadBalancer**

        ```sh
        curl -vi http://$INGRESS_GW_ADDRESS:80/ -H "host: example.com:80"
        ```
    *   **Port-forward for local testing**

        ```sh
        curl -vi http://localhost:8080/ -H "host: example.com:8080"
        ```

    If the key does not exist in the source, the request fails with a 503 HTTP response code, and the policy reports the missing key in its status.

    ```sh
    kubectl get AgentgatewayPolicy nginx-backend-tls -n agentgateway-system \
      -o jsonpath='{.status.ancestors[0].conditions}' | jq .
    ```

    Example output:

    ```
    "message": "error extracting CA cert from Secret agentgateway-system/nginx-ca-custom-key: missing key \"corporate-roots.pem\"",
    "reason": "PartiallyValid",
    ```

## Client certificate from files

To originate mutual TLS (mTLS) to a backend, the gateway proxy needs a client certificate. Usually, you store the certificate in a Kubernetes Secret and reference it in the `mtlsCertificateRef` field of an AgentgatewayPolicy. Instead, you can point `mtlsCertificateRef` at files in the proxy pod. Use files when another component delivers and renews the certificate on disk, such as in the following cases.

* A Container Storage Interface (CSI) driver mounts short-lived certificates into the pod.
* A sidecar or helper, such as one that fetches SPIFFE identities, writes the certificate and key to a shared volume.

The controller does not read the files. The controller passes the paths to the proxy, and the proxy reads the files and watches them. When a file changes, the proxy reloads the client certificate without a policy update and without a restart.

To use files, you mount the files into the proxy pod with an overlay in an AgentgatewayParameters resource, and then set `kind: File` in the `mtlsCertificateRef` field.

This section reuses the `example_certs` directory, the `nginx-server-cert` Secret, and the `agentgateway-proxy` Gateway from the [In-cluster service](backendtls.md#in-cluster-service) section. The section deploys a second NGINX server that rejects connections without a valid client certificate.

1.  From the `example_certs` directory, create a client certificate that the CA signs.

    ```sh
    # Create client private key
    openssl genrsa -out client-key.pem 2048

    # Create client certificate signing request
    openssl req -new -key client-key.pem -out client.csr \
      -subj "/CN=agentgateway-client/O=Test Org"

    # Create client certificate signed by CA (valid for 1 year)
    openssl x509 -req -days 365 -in client.csr -CA ca-cert.pem -CAkey ca-key.pem \
      -CAcreateserial -out client-cert.pem \
      -extensions v3_req -extfile <(echo "[v3_req]"; \
        echo "basicConstraints=CA:FALSE"; \
        echo "keyUsage=digitalSignature,keyEncipherment"; \
        echo "extendedKeyUsage=clientAuth")
    ```
2.  Store the CA certificate in a Secret. NGINX uses the CA certificate to verify client certificates, and the gateway proxy uses it to verify the server certificate.

    ```sh
    kubectl create secret generic nginx-mtls-ca \
      --from-file=ca.crt=ca-cert.pem \
      -n agentgateway-system
    ```
3.  Deploy an NGINX server that requires a client certificate. The server presents the same server certificate as before. In its response, the server echoes the subject of the client certificate so that you can see which certificate the gateway proxy presented.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: nginx-mtls-conf
      namespace: agentgateway-system
      labels:
        app: nginx-mtls
    data:
      nginx.conf: |
        events {}
        http {
          server {
              listen                 443 ssl;
              server_name            example.com;
              ssl_certificate        /etc/nginx/certs/tls.crt;
              ssl_certificate_key    /etc/nginx/certs/tls.key;
              ssl_client_certificate /etc/nginx/client-ca/ca.crt;
              ssl_verify_client      on;
              location / {
                return 200 "hello from nginx, client certificate: \$ssl_client_s_dn\n";
              }
          }
        }
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: nginx-mtls
      namespace: agentgateway-system
      labels:
        app: nginx-mtls
    spec:
      replicas: 1
      selector:
        matchLabels:
          app.kubernetes.io/name: nginx-mtls
      template:
        metadata:
          labels:
            app.kubernetes.io/name: nginx-mtls
        spec:
          containers:
          - name: nginx
            image: nginx:stable
            ports:
            - containerPort: 443
              name: https-web-svc
            volumeMounts:
            - name: nginx-conf
              mountPath: /etc/nginx/nginx.conf
              subPath: nginx.conf
            - name: server-cert
              mountPath: /etc/nginx/certs
              readOnly: true
            - name: client-ca
              mountPath: /etc/nginx/client-ca
              readOnly: true
          volumes:
          - name: nginx-conf
            configMap:
              name: nginx-mtls-conf
          - name: server-cert
            secret:
              secretName: nginx-server-cert
          - name: client-ca
            secret:
              secretName: nginx-mtls-ca
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: nginx-mtls
      namespace: agentgateway-system
      labels:
        app: nginx-mtls
    spec:
      selector:
        app.kubernetes.io/name: nginx-mtls
      ports:
      - protocol: TCP
        port: 8443
        targetPort: https-web-svc
        name: https
    ---
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: nginx-mtls-route
      namespace: agentgateway-system
      labels:
        app: nginx-mtls
    spec:
      parentRefs:
      - name: agentgateway-proxy
        namespace: agentgateway-system
      hostnames:
      - "mtls.example.com"
      rules:
      - backendRefs:
        - name: nginx-mtls
          port: 8443
    EOF
    ```
4.  Wait for the NGINX server to start.

    ```sh
    kubectl rollout status deployment/nginx-mtls -n agentgateway-system
    ```

    Example output:

    ```
    deployment "nginx-mtls" successfully rolled out
    ```
5.  Create an AgentgatewayPolicy that originates TLS to the NGINX server and verifies the server certificate, but does not send a client certificate yet.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: nginx-mtls-tls
      namespace: agentgateway-system
      labels:
        app: nginx-mtls
    spec:
      targetRefs:
      - group: ""
        kind: Service
        name: nginx-mtls
        sectionName: "8443"
      backend:
        tls:
          caCertificateRefs:
          - name: nginx-mtls-ca
            kind: Secret
          sni: example.com
          verifySubjectAltNames:
          - example.com
    EOF
    ```
6.  Send a request to the NGINX server. The request fails because the gateway proxy does not present a client certificate.

    *   **Cloud Provider LoadBalancer**

        ```sh
        curl -i http://$INGRESS_GW_ADDRESS:80/ -H "host: mtls.example.com:80"
        ```
    *   **Port-forward for local testing**

        ```sh
        curl -i http://localhost:8080/ -H "host: mtls.example.com:8080"
        ```

    Example output:

    ```
    HTTP/1.1 400 Bad Request
    Server: nginx/1.30.8
    Content-Type: text/html
    ...
    <html>
    <head><title>400 No required SSL certificate was sent</title></head>
    ```
7.  Store the client certificate, the client key, and the CA certificate in a Secret. The next step mounts this Secret into the proxy pod. The Secret is a stand-in for the volume that your CSI driver or helper provides. The proxy sees only the files, so the source of the volume does not matter.

    ```sh
    kubectl create secret generic backend-client-cert \
      --from-file=tls.crt=client-cert.pem \
      --from-file=tls.key=client-key.pem \
      --from-file=ca.crt=ca-cert.pem \
      -n agentgateway-system
    ```
8.  Create an AgentgatewayParameters resource that mounts the files into the `agentgateway` container of the proxy pod. For more information about overlays, see [Overlays](../gateway-setup/customize-the-gateway/example-configs.md#overlays).

    ```yaml
    kubectl apply --server-side -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayParameters
    metadata:
      name: backend-mtls-files
      namespace: agentgateway-system
    spec:
      deployment:
        spec:
          template:
            spec:
              volumes:
              - name: backend-mtls
                secret:
                  secretName: backend-client-cert
              containers:
              - name: agentgateway
                volumeMounts:
                - name: backend-mtls
                  mountPath: /etc/backend-mtls
                  readOnly: true
    EOF
    ```
9.  Attach the AgentgatewayParameters resource to the Gateway. This command replaces any `parametersRef` that the Gateway already has, so merge the settings into one resource if you use one already. The proxy pod restarts to pick up the mount.

    ```sh
    kubectl patch gateway agentgateway-proxy \
      -n agentgateway-system \
      --type merge \
      -p '{"spec":{"infrastructure":{"parametersRef":{"group":"agentgateway.dev","kind":"AgentgatewayParameters","name":"backend-mtls-files"}}}}'
    kubectl rollout status deployment/agentgateway-proxy -n agentgateway-system
    ```

    Example output:

    ```
    gateway.gateway.networking.k8s.io/agentgateway-proxy patched
    deployment "agentgateway-proxy" successfully rolled out
    ```

    If you use a port-forward, stop it and start it again, because it is bound to the pod that restarted.
10. Verify that the proxy container mounts the files. The proxy image has no shell, so you cannot list the files with `kubectl exec`.

    ```sh
    kubectl get deployment agentgateway-proxy -n agentgateway-system \
      -o jsonpath='{.spec.template.spec.containers[0].volumeMounts[?(@.name=="backend-mtls")]}'
    ```

    Example output:

    ```
    {"mountPath":"/etc/backend-mtls","name":"backend-mtls","readOnly":true}
    ```
11. Update the AgentgatewayPolicy to read the client certificate from the mounted files. With `kind: File`, set the `root` file in place of the `caCertificateRefs` field.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: agentgateway.dev/v1alpha1
    kind: AgentgatewayPolicy
    metadata:
      name: nginx-mtls-tls
      namespace: agentgateway-system
      labels:
        app: nginx-mtls
    spec:
      targetRefs:
      - group: ""
        kind: Service
        name: nginx-mtls
        sectionName: "8443"
      backend:
        tls:
          sni: example.com
          verifySubjectAltNames:
          - example.com
          mtlsCertificateRef:
          - kind: File
            file:
              cert: /etc/backend-mtls/tls.crt
              key: /etc/backend-mtls/tls.key
              root: /etc/backend-mtls/ca.crt
    EOF
    ```

    Review the following table to understand this configuration. For more information, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#backendtls).

    | Setting                                       | Description                                                                                                                                                                                                                                             |
    | --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `backend.tls.mtlsCertificateRef[0].kind`      | Set to `File` to read the client certificate from files on the proxy pod. For any other kind, set `name` and omit `file`.                                                                                                                               |
    | `backend.tls.mtlsCertificateRef[0].file.cert` | The path to the client certificate file in the proxy container. Required.                                                                                                                                                                               |
    | `backend.tls.mtlsCertificateRef[0].file.key`  | The path to the private key file of the client certificate. Required.                                                                                                                                                                                   |
    | `backend.tls.mtlsCertificateRef[0].file.root` | The path to the CA bundle that verifies the backend server certificate. Optional. If unset, the proxy uses the system CA certificates. Do not set `caCertificateRefs` together with a `File` reference, because the API server rejects the combination. |
12. Send another request to the NGINX server. This time, the request succeeds, and the response shows the subject of the client certificate that the gateway proxy presented.

    *   **Cloud Provider LoadBalancer**

        ```sh
        curl -i http://$INGRESS_GW_ADDRESS:80/ -H "host: mtls.example.com:80"
        ```
    *   **Port-forward for local testing**

        ```sh
        curl -i http://localhost:8080/ -H "host: mtls.example.com:8080"
        ```

    Example output:

    ```
    HTTP/1.1 200 OK
    Server: nginx/1.30.8
    Content-Type: text/plain
    ...
    hello from nginx, client certificate: O=Test Org,CN=agentgateway-client
    ```

### Rotate the client certificate

Replace the files to rotate the certificate. You do not need to update the policy or restart the proxy.

1.  Create a new client certificate with a different subject.

    ```sh
    openssl genrsa -out client2-key.pem 2048
    openssl req -new -key client2-key.pem -out client2.csr \
      -subj "/CN=agentgateway-client-rotated/O=Test Org"
    openssl x509 -req -days 365 -in client2.csr -CA ca-cert.pem -CAkey ca-key.pem \
      -CAcreateserial -out client2-cert.pem \
      -extensions v3_req -extfile <(echo "[v3_req]"; \
        echo "basicConstraints=CA:FALSE"; \
        echo "keyUsage=digitalSignature,keyEncipherment"; \
        echo "extendedKeyUsage=clientAuth")
    ```
2.  Update the Secret that backs the mounted files.

    ```sh
    kubectl create secret generic backend-client-cert \
      --from-file=tls.crt=client2-cert.pem \
      --from-file=tls.key=client2-key.pem \
      --from-file=ca.crt=ca-cert.pem \
      -n agentgateway-system \
      --dry-run=client -o yaml | kubectl replace -f -
    ```
3.  Check the proxy logs for the reload message. The kubelet refreshes the files in a mounted Secret on its own schedule, so the message can take a minute or more to appear. The proxy reloads the certificate as soon as the files change.

    ```sh
    kubectl logs deployment/agentgateway-proxy -n agentgateway-system | grep "backend TLS"
    ```

    Example output:

    ```
    ... info http::backendtls reloaded backend TLS config after cert/key/root file change
    ```
4.  Send another request. The response now shows the subject of the rotated certificate.

    *   **Cloud Provider LoadBalancer**

        ```sh
        curl -i http://$INGRESS_GW_ADDRESS:80/ -H "host: mtls.example.com:80"
        ```
    *   **Port-forward for local testing**

        ```sh
        curl -i http://localhost:8080/ -H "host: mtls.example.com:8080"
        ```

    Example output:

    ```
    hello from nginx, client certificate: O=Test Org,CN=agentgateway-client-rotated
    ```

If the new files are not valid, such as when the certificate is not PEM or does not match the key, the proxy logs a warning and keeps using the previous certificate. Requests continue to succeed until you fix the files.

```
... warn http::backendtls failed to reload backend TLS cert/key/root files, keeping previous config: no certificate
```

### Restrict the files that the proxy can read

By default, the proxy can read any regular file for a `File` reference, except files under `/dev`, `/proc`, and `/sys`. You do not need to change this setting to use `kind: File`. To limit the files further, set `config.fileAccess` in the `rawConfig` field of the AgentgatewayParameters resource. The proxy restarts to pick up the setting.

```sh
kubectl patch AgentgatewayParameters backend-mtls-files \
  -n agentgateway-system \
  --type merge \
  -p '{"spec":{"rawConfig":{"config":{"fileAccess":{"allow":["/etc/backend-mtls"]}}}}}'
```

| Setting                   | Description                                                                                                                         |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `config.fileAccess.allow` | Absolute path prefixes that the proxy can read. If the list is empty, the proxy can read any path that the deny rules do not block. |
| `config.fileAccess.deny`  | Absolute path prefixes that the proxy cannot read, in addition to `/dev`, `/proc`, and `/sys`.                                      |

The longest matching prefix wins, and if two prefixes are the same length, `deny` wins. The proxy checks both the path in the policy and the file that the path resolves to, so a symbolic link cannot bypass the rules. If a `File` reference points outside the allowed paths, requests to the backend fail with a 503 HTTP response code. For more information, see [Invalid backend TLS settings](backendtls.md#invalid-tls-settings).

## Post-quantum key exchange

Agentgateway supports post-quantum key exchange with the hybrid `X25519MLKEM768` group, which combines the classical X25519 key exchange with ML-KEM-768 (FIPS 203). `X25519MLKEM768` is the TLS group name that clients such as OpenSSL use. In the `keyExchangeGroups` field, set the group as `X25519_MLKEM768`. When the gateway proxy connects to a backend, the proxy is the TLS client. The backend picks the group, but the proxy decides which key shares to send first.

By default, the proxy sends an X25519 key share first. A backend that follows the client’s order settles on X25519, and a backend that prefers the hybrid needs an extra round trip to ask for it. To lead with the hybrid, list `X25519_MLKEM768` first in the `keyExchangeGroups` field of an AgentgatewayPolicy. Keep `X25519` in the list so that backends without ML-KEM still connect in the same handshake.

```yaml
spec:
  backend:
    tls:
      keyExchangeGroups: ["X25519_MLKEM768", "X25519"]
```

The hybrid requires the `aws-lc-rs` crypto provider that the official agentgateway builds use. For a step-by-step walkthrough, including how to verify the negotiated group, see the <a href="https://agentgateway.dev/blog/2026-12-03-post-quantum-tls-agentgateway/" target="_blank">Post-quantum TLS on agentgateway</a> blog post.

Builds that use the SymCrypt crypto provider do not support ML-KEM. In these builds, the proxy silently replaces `X25519_MLKEM768` with X25519 and does not report an error, so `keyExchangeGroups` cannot enforce post-quantum key exchange.

You cannot combine `keyExchangeGroups` with `certificateSource: SPIFFE` in the same policy.

## Invalid backend TLS settings

When backend TLS settings are invalid, the gateway proxy does not fall back to sending plaintext traffic to the backend. Instead, requests to the backend fail with a 503 HTTP response code. The errors that you see depend on whether the controller or the gateway proxy finds the invalid setting.

### Settings that the proxy marks as invalid

The controller passes some backend TLS settings to the gateway proxy without fully checking them. If the proxy cannot build a TLS configuration from these settings, it marks the entire backend TLS policy as invalid and fails every request to that backend. This rule applies to the `spec.backend.tls` section of an AgentgatewayPolicy and to the `spec.policies.tls` section of an AgentgatewayBackend. The proxy marks the policy as invalid in the following cases:

* The Secret that the `mtlsCertificateRef` setting refers to has a `tls.crt`, `tls.key`, or `ca.crt` value that is not valid PEM. If a `ca.crt` PEM block decodes but does not hold a valid certificate, the proxy skips that certificate instead of marking the policy as invalid.
* An `mtlsCertificateRef` entry of kind `File` points to a file that does not exist, cannot be read, is not a regular file, does not contain valid PEM, or is blocked by `config.fileAccess`. The controller does not read the files, so the policy status still reports `Accepted`. Check the proxy logs for the cause.
* The `certificateSource` setting is `SPIFFE` and the `keyExchangeGroups` setting is also set. A SPIFFE certificate source gets the client identity and trust roots from the SPIFFE Workload API and does not support custom key exchange groups.
* An entry in the `verifySubjectAltNames` setting is not a valid DNS name, IP address, or URI.
* The `insecureSkipVerify` setting is `Hostname`, but no CA certificate can be loaded, such as when every `caCertificateRefs` entry is invalid.
* The TLS crypto provider of the proxy does not support an entry in the `keyExchangeGroups` setting.

Every request to the backend fails until you fix the setting. This rule also applies when you update a working policy with an invalid setting, because the proxy does not keep the previous TLS settings for that backend.

To find the error, check the proxy logs. The proxy logs a warning when it receives the invalid settings from the controller, and an error for each failed request. The log line for the warning shows `type=Nack`, but the proxy still applies the update, so requests to the backend fail.

```sh
kubectl logs -n agentgateway-system deploy/agentgateway-proxy | grep -i "backend TLS policy"
```

Example output for an AgentgatewayPolicy named `nginx-backend-tls` whose `mtlsCertificateRef` Secret has an invalid `ca.crt` value:

```
... type=Nack error="[{\"key\":\"policy/agentgateway-system/nginx-backend-tls:tls:agentgateway-system/nginx.agentgateway-system.svc.cluster.local/8443\",\"warn\":\"invalid backend TLS policy, requests to the backend will fail: base64 decode error: InvalidCharacter(33)\"}]"
... http.status=503 protocol=http error="processing failed: backend TLS policy is invalid: base64 decode error: InvalidCharacter(33)" reason=Internal duration=0ms
```

The response body that the client receives is `internal error`.

### Invalid CA certificate references

The controller checks the CA certificates that a `caCertificateRefs` entry refers to. This check applies to a BackendTLSPolicy, an AgentgatewayPolicy, and an AgentgatewayBackend. If the ConfigMap or Secret does not hold a valid CA certificate, the controller reports the error in the resource status:

* A BackendTLSPolicy reports an `Accepted` condition of `False`, with the `NoValidCACertificate` reason.
* An AgentgatewayPolicy or an AgentgatewayBackend reports the `PartiallyValid` reason.

The gateway proxy then trusts no CA certificate for that backend. It does not use the system CA certificates instead. The TLS handshake fails, and requests return a 503 HTTP response code with the `upstream connection failed` response body. The proxy logs record `invalid peer certificate: UnknownIssuer`.

For more information about the backend TLS settings, see the [API docs](/broken/pages/249588e571b51290b0740b46b8325fc98b6e2d80#backendtls).

## Cleanup

You can remove the resources that you created in this guide.

### In-cluster service

```sh
kubectl delete deployment,service,backendtlspolicy,configmap,httproute -A -l app=nginx
kubectl delete secret nginx-server-cert -n agentgateway-system --ignore-not-found
kubectl delete configmap ca -n agentgateway-system --ignore-not-found
```

Remove the certificates that you created.

```sh
cd .. && rm -rf example_certs
```

### External service

Delete the resources that you created.

```sh
kubectl delete httproute httpbin-org -n agentgateway-system
kubectl delete backendtlspolicy httpbin-org -n agentgateway-system
kubectl delete AgentgatewayBackend httpbin-org -n agentgateway-system
```

### CA certificate in a ClusterTrustBundle

```sh
kubectl delete clustertrustbundle example-ca --ignore-not-found
```

### CA certificate in a Secret

```sh
kubectl delete AgentgatewayPolicy nginx-backend-tls -n agentgateway-system --ignore-not-found
kubectl delete secret nginx-ca nginx-ca-custom-key -n agentgateway-system --ignore-not-found
```

### Client certificate from files

```sh
kubectl delete deployment,service,configmap,httproute -n agentgateway-system -l app=nginx-mtls
kubectl delete AgentgatewayPolicy nginx-mtls-tls -n agentgateway-system --ignore-not-found
kubectl delete secret nginx-mtls-ca backend-client-cert -n agentgateway-system --ignore-not-found
```

Detach the AgentgatewayParameters resource from the Gateway, and then delete it. The proxy pod restarts. If the Gateway referenced a parameters resource before you started this section, restore that reference instead.

```sh
kubectl patch gateway agentgateway-proxy -n agentgateway-system \
  --type json -p '[{"op":"remove","path":"/spec/infrastructure/parametersRef"}]'
kubectl delete AgentgatewayParameters backend-mtls-files -n agentgateway-system --ignore-not-found
```

[Access logging](access-logging.md)[Backend authentication](backend-authentication/)
