# mTLS (FrontendTLS)

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Configure mutual TLS for secure client connections to your agentgateway proxy.

Add a <a href="https://gateway-api.sigs.k8s.io/reference/api-spec/main/spec/#frontendtlsconfig" target="_blank">FrontendTLSConfig</a> to a Gateway to create a mutual TLS (mTLS) listener.

## About FrontendTLS

When configuring an mTLS listener on a Gateway, the client application and the Gateway must exchange certificates to verify their identities before a connection can be established. After a TLS connection is established, the TLS connection is terminated at the Gateway and the unencrypted HTTP traffic is forwarded to the backend destination.

FrontendTLS supports the following configurations:

* **Default (required)**: Create the default client certificate validation configuration for all Gateway listeners that handle HTTPS traffic. For an example, see the [Default configuration for all listeners](mtls-frontendtls.md#default) guide.
* **perPort (optional)**: Override the default configuration with port-specific configuration. The configuration is applied only to matching ports that handle HTTPS traffic. For all other ports that handle HTTPS traffic, the default configuration continues to apply. For an example, see the [Per port configuration](mtls-frontendtls.md#perport) guide.

In addition, you can choose between the following validation modes. Note that you must install version 1.5 or later of the Kubernetes Gateway API to use these capabilities.

* **AllowValidOnly**: A connection between a client and the gateway proxy can only be established if the gateway can validate the client’s TLS certificate successfully. For an example, see the [Default configuration for all listeners](mtls-frontendtls.md#default) guide.
* **AllowInsecureFallback**: The gateway proxy asks the client for a certificate, but establishes the TLS connection even if the client sends no certificate or a certificate that fails validation. If the default or any `perPort` configuration uses this mode, the Gateway reports the `InsecureFrontendValidationMode` condition as `True`. For an example, see the [Per port configuration](mtls-frontendtls.md#perport) guide.

### CA certificate sources

{% hint style="warning" %}
This feature is experimental. Try it out, see how it helps, and provide us feedback in GitHub or Discord. But keep in mind that it is subject to change and not supported for production.
{% endhint %}

This guide stores the CA certificates that validate client certificates in a ConfigMap. Instead, you can keep them in a ClusterTrustBundle, a cluster-scoped resource in the `certificates.k8s.io` API group. Because a ClusterTrustBundle is cluster-scoped, the Gateway needs no ReferenceGrant to use it. In the `caCertificateRefs` field, set the `group` and `kind` fields of the reference, as in the following example.

```yaml
tls:
  frontend:
    default:
      validation:
        mode: AllowValidOnly
        caCertificateRefs:
          - name: example-ca
            kind: ClusterTrustBundle
            group: certificates.k8s.io
```

Agentgateway uses the `certificates.k8s.io/v1` version of the ClusterTrustBundle API, which Kubernetes serves by default in version 1.37 and later. If the cluster does not serve the API, the listener’s `ResolvedRefs` condition is `False` with the `InvalidCACertificateKind` reason. If every CA certificate reference is a ClusterTrustBundle, the listener is also not programmed. If other references resolve, the listener validates client certificates against only those CA certificates. For the steps to create a ClusterTrustBundle, see [CA certificate in a ClusterTrustBundle](../../security/backendtls.md#clustertrustbundle-ca).

### CA certificate in another namespace

This guide stores the CA certificates in a ConfigMap in the namespace of the Gateway. You can also store them in a ConfigMap in a different namespace. A ConfigMap in another namespace is a cross-namespace reference, so you must allow it with a ReferenceGrant. This feature is not experimental. After you create the CA certificate in [Create TLS certificates](mtls-frontendtls.md#create-tls-certificates), try the following steps.

1.  Create the namespace and store the CA certificate in a ConfigMap in that namespace.

    ```sh
    kubectl create namespace ca-certs
    kubectl create configmap ca-cert \
      --from-file=ca.crt=ca-cert.pem \
      -n ca-certs
    ```

    Example output:

    ```txt
    namespace/ca-certs created
    configmap/ca-cert created
    ```
2.  Create a ReferenceGrant in the namespace of the ConfigMap. The ReferenceGrant must allow the Gateway to reference the ConfigMap.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1beta1
    kind: ReferenceGrant
    metadata:
      name: allow-gateway-to-ca-cert
      namespace: ca-certs
    spec:
      from:
      - group: gateway.networking.k8s.io
        kind: Gateway
        namespace: agentgateway-system
      to:
      - group: ""
        kind: ConfigMap
        name: ca-cert
    EOF
    ```

    Example output:

    ```txt
    referencegrant.gateway.networking.k8s.io/allow-gateway-to-ca-cert created
    ```
3.  In the Gateway, set the `namespace` field in the `caCertificateRefs` entry.

    ```yaml
    tls:
      frontend:
        default:
          validation:
            mode: AllowValidOnly
            caCertificateRefs:
              - name: ca-cert
                namespace: ca-certs
                kind: ConfigMap
                group: ""
    ```

Without the ReferenceGrant, the `ResolvedRefs` condition of the listener is `False` with the `RefNotPermitted` reason, and the listener is not programmed.

### CA certificate references that do not resolve

A `caCertificateRefs` entry does not resolve when the CA resource does not exist, is malformed, or is in another namespace without a ReferenceGrant. The listeners that the validation configuration applies to then report the `ResolvedRefs` condition as `False`. The effect on traffic depends on whether any other reference resolves.

* **At least one other reference resolves**: The listeners stay programmed and validate client certificates against only the CA certificates that resolved.
* **No reference resolves**: The listeners are not accepted and not programmed. Every client connection fails, including connections from clients with a valid certificate. This is also true in `AllowInsecureFallback` mode.

A port with a `perPort` entry uses only the CA certificate references of that entry. If those references resolve, the listeners on that port keep serving traffic, even if the default references do not resolve.

To check the conditions of each listener, run the following command.

```sh
kubectl get gateway mtls -n agentgateway-system \
  -o jsonpath='{range .status.listeners[*]}{.name}: {range .conditions[*]}{.type}={.status} ({.reason}) {end}{"\n"}{end}'
```

Example output when one of two references names a missing ConfigMap:

```console
https-8443: Accepted=True (Accepted) Conflicted=False (NoConflicts) Programmed=True (Programmed) ResolvedRefs=False (InvalidCACertificateRef)
https-8444: Accepted=True (Accepted) Conflicted=False (NoConflicts) Programmed=True (Programmed) ResolvedRefs=False (InvalidCACertificateRef)
```

Example output when no reference resolves:

```console
https-8443: Accepted=False (NoValidCACertificate) Conflicted=False (NoConflicts) Programmed=False (Invalid) ResolvedRefs=False (InvalidCACertificateRef)
https-8444: Accepted=False (NoValidCACertificate) Conflicted=False (NoConflicts) Programmed=False (Invalid) ResolvedRefs=False (InvalidCACertificateRef)
```

The message of the `ResolvedRefs` condition names the reference that did not resolve.

## About this guide

In this guide, you learn how to apply default certificate validation configuration for all HTTPS listeners on a Gateway and how to override this configuration for a specific port. You further explore secure and insecure certificate validation modes, and use TLS annotations to limit connections to clients that present certificates with a specific Subject Alt Name and certificate hash.

Throughout this guide, you use self-signed TLS certificates for the Certificate Authority. These certificates are used to sign the TLS certificates for the gateway proxy (server) and httpbin client.

{% hint style="warning" %}
Self-signed certificates are used for demonstration purposes. Do not use self-signed certificates in production environments. Instead, use certificates that are issued from a trusted Certificate Authority.
{% endhint %}

## Before you begin

1. Deploy the [httpbin sample app](../../install/sample-app.md).
2. Make sure that you have the OpenSSL version of `openssl`, not LibreSSL. The `openssl` version must be at least 1.1.
   1.  Check the `openssl` version that is installed. If you see LibreSSL in the output, continue to the next step.

       ```sh
       openssl version
       ```
   2.  Install the OpenSSL version (not LibreSSL). For example, you might use Homebrew.

       ```sh
       brew install openssl
       ```
   3. Review the output of the OpenSSL installation for the path of the binary file. You can choose to export the binary to your path, or call the entire path whenever the following steps use an openssl command.
      * For example, openssl might be installed along the following path: `/usr/local/opt/openssl@3/bin/`
      * To run commands, you can append the path so that your terminal uses this installed version of OpenSSL, and not the default LibreSSL. `/usr/local/opt/openssl@3/bin/openssl req -new -newkey rsa:4096 -x509 -sha256 -days 3650...`
3.  Install the standard channel of the Kubernetes Gateway API version 1.5 or later. Frontend client-certificate validation is generally available in this channel.

    ```sh
    kubectl apply --server-side -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.7.0/standard-install.yaml
    ```

    If you use Gateway API 1.4, install the experimental channel instead. For installation steps, see the [Get started guide](../../get-started/install-agentgateway.md).

## Create TLS certificates

Create self-signed TLS certificates that you use for the mutual TLS connection between your client application (`curl`) and the gateway proxy. The Gateway uses the server certificate to terminate incoming TLS connections.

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
4.  Store the server certificate and key in a Kubernetes secret.

    ```yaml
    # Base64 encode server certificate and key
    SERVER_CERT=$(cat server-cert.pem | base64 -w 0)
    SERVER_KEY=$(cat server-key.pem | base64 -w 0)

    # Create the secret
    kubectl create secret tls https-cert \
      --cert=server-cert.pem \
      --key=server-key.pem \
      -n agentgateway-system
    ```
5.  Store the CA certificates in a configmap. The gateway proxy later uses these certificates to validate the client certificate that is presented during the TLS handshake.

    ```sh
    kubectl create configmap ca-cert \
      --from-file=ca.crt=ca-cert.pem \
      -n agentgateway-system
    ```
6.  Create a client certificate and private key. You use these credentials later when sending a request to the gateway proxy. The client certificate is signed by the same CA that you used for the gateway proxy.

    ```sh
    # Create client private key
    openssl genrsa -out client-key.pem 2048

    # Create client certificate signing request
    openssl req -new -key client-key.pem -out client.csr \
      -subj "/CN=client.example.com/O=Test Org"

    # Create client certificate signed by CA (valid for 1 year)
    openssl x509 -req -days 365 -in client.csr -CA ca-cert.pem -CAkey ca-key.pem \
      -CAcreateserial -out client-cert.pem \
      -extensions v3_req -extfile <(echo "[v3_req]"; echo "subjectAltName=DNS:example.com,DNS:*.example.com")
    ```
7. Continue with configuring a [Default configuration for all listeners](mtls-frontendtls.md#default). Alternatively, you can explore how to [override the default configuration for a specific port](mtls-frontendtls.md#perport).

## Default configuration for all listeners

Create the default client certificate validation configuration for all Gateway listeners that handle HTTPS traffic. In this example, the configuration is applied to two TLS ports, 8443 and 8444.

1.  Create a Gateway with a default frontend TLS configuration that applies to all listeners that handle HTTPS traffic. The following example configures two HTTPS listeners on the Gateway. Both listeners use the same server TLS credentials to terminate incoming HTTPS connections. The validation mode is set to `AllowValidOnly` to allow connection only if a valid certificate is presented during the TLS handshake.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: mtls
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      tls:
        frontend:
          default:
            validation:
              mode: AllowValidOnly
              caCertificateRefs:
                - name: ca-cert
                  kind: ConfigMap
                  group: ""
      listeners:
      - name: https-8443
        protocol: HTTPS
        port: 8443
        tls:
          mode: Terminate
          certificateRefs:
            - name: https-cert
              kind: Secret
        allowedRoutes:
          namespaces:
            from: All
      - name: https-8444
        protocol: HTTPS
        port: 8444
        tls:
          mode: Terminate
          certificateRefs:
            - name: https-cert
              kind: Secret
        allowedRoutes:
          namespaces:
            from: All
    EOF
    ```
2.  Create an HTTPRoute that routes incoming traffic on the `example.com` domain to the mTLS Gateway that you created.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-https
      namespace: httpbin
      labels:
        example: httpbin-route
    spec:
      hostnames:
      - "example.com"
      parentRefs:
        - name: mtls
          namespace: agentgateway-system
      rules:
        - backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```
3. Get the external address of the gateway and save it in an environment variable. The gateway address might take a few seconds to become available.
4.  Send a request to the httpbin app without a client certificate on both 8443 and 8444 ports. Verify that the TLS handshake fails, because a TLS certificate is required to establish the connection.

    Example output:

    ```
    * LibreSSL SSL_read: LibreSSL/3.3.6: error:1404C45C:SSL routines:ST_OK:reason(1116), errno 0
    * Failed receiving HTTP2 data: 56(Failure when receiving data from the peer)
    * Connection #0 to host localhost left intact
    curl: (56) LibreSSL SSL_read: LibreSSL/3.3.6: error:1404C45C:SSL routines:ST_OK:reason(1116), errno 0
    ```
5.  Repeat the request. This time, you include the client certificate that you created earlier.

    Example output for port 8444:

    ```
    * Connection #0 to host localhost left intact
    * Added example.com:8444:127.0.0.1 to DNS cache
    * Host localhost:8444 was resolved.
    * IPv6: ::1
    * IPv4: 127.0.0.1
    *   Trying [::1]:8444...
    * Connected to localhost (::1) port 8444
    * ALPN: curl offers h2,http/1.1
    * (304) (OUT), TLS handshake, Client hello (1):
    * (304) (IN), TLS handshake, Server hello (2):
    * (304) (IN), TLS handshake, Unknown (8):
    * (304) (IN), TLS handshake, Request CERT (13):
    * (304) (IN), TLS handshake, Certificate (11):
    * (304) (IN), TLS handshake, CERT verify (15):
    * (304) (IN), TLS handshake, Finished (20):
    * (304) (OUT), TLS handshake, Certificate (11):
    * (304) (OUT), TLS handshake, CERT verify (15):
    * (304) (OUT), TLS handshake, Finished (20):
    * SSL connection using TLSv1.3 / AEAD-CHACHA20-POLY1305-SHA256 / [blank] / UNDEF
    * ALPN: server accepted h2
    * Server certificate:
    *  subject: CN=example.com; O=Test Org
    *  start date: Jan 13 20:19:17 2026 GMT
    *  expire date: Jan 13 20:19:17 2027 GMT
    *  issuer: CN=Test CA; O=Test Org
    *  SSL certificate verify result: unable to get local issuer certificate (20), continuing anyway.
    * using HTTP/2
    * [HTTP/2] [1] OPENED stream for https://localhost:8444/get
    * [HTTP/2] [1] [:method: GET]
    * [HTTP/2] [1] [:scheme: https]
    * [HTTP/2] [1] [:authority: example.com]
    * [HTTP/2] [1] [:path: /get]
    * [HTTP/2] [1] [user-agent: curl/8.7.1]
    * [HTTP/2] [1] [accept: */*]
    > GET /get HTTP/2
    > Host: example.com
    > User-Agent: curl/8.7.1
    > Accept: */*

    * Request completely sent off
    < HTTP/2 200 
    < access-control-allow-credentials: true
    < access-control-allow-origin: *
    < content-type: application/json; encoding=utf-8
    < date: Tue, 13 Jan 2026 21:59:07 GMT
    < content-length: 515
    < x-envoy-upstream-service-time: 1
    < server: envoy
    ...
    ```

## Per port configuration

In this example, you override the default certificate validation configuration for port 8444.

1.  Update your Gateway to add in port-specific validation configuration for port 8444. In the following example, you override the default certificate validation for port 8444. This configuration allows requests, even if an invalid certificate was presented during the TLS handshake. Port 8443 continues to only allow connections if a valid certificate is presented.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: mtls
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      tls:
        frontend:
          default:
            validation:
              mode: AllowValidOnly
              caCertificateRefs:
                - name: ca-cert
                  kind: ConfigMap
                  group: ""
          perPort:
            - port: 8444
              tls:
                validation:
                  mode: AllowInsecureFallback
                  caCertificateRefs:
                    - name: ca-cert
                      kind: ConfigMap
                      group: ""
      listeners:
      - name: https-8443
        protocol: HTTPS
        port: 8443
        tls:
          mode: Terminate
          certificateRefs:
            - name: https-cert
              kind: Secret
        allowedRoutes:
          namespaces:
            from: All
      - name: https-8444
        protocol: HTTPS
        port: 8444
        tls:
          mode: Terminate
          certificateRefs:
            - name: https-cert
              kind: Secret
        allowedRoutes:
          namespaces:
            from: All
    EOF
    ```
2.  Check that the Gateway reports the `InsecureFrontendValidationMode` condition because port 8444 now uses the `AllowInsecureFallback` mode.

    ```sh
    kubectl get gateway mtls -n agentgateway-system \
      -o jsonpath='{.status.conditions[?(@.type=="InsecureFrontendValidationMode")]}{"\n"}'
    ```

    Example output:

    ```console
    {"lastTransitionTime":"2026-11-05T15:34:20Z","message":"Insecure fallback mode enabled","observedGeneration":2,"reason":"ConfigurationChanged","status":"True","type":"InsecureFrontendValidationMode"}
    ```
3. If you have not done so yet, get the external address of the gateway and save it in an environment variable. The gateway address might take a few seconds to become available.
4.  Send a request to the httpbin app on both ports without a valid certificate. Verify that the request on port 8443 fails because the default validation configuration does not allow you to establish a connection without a valid certificate. However, the connection on port 8444 is established, as the port-specific validation configuration mode is set to `AllowInsecureFallback`.

    Example output for port 8443:

    ```
    * LibreSSL SSL_read: LibreSSL/3.3.6: error:1404C45C:SSL routines:ST_OK:reason(1116), errno 0
    * Failed receiving HTTP2 data: 56(Failure when receiving data from the peer)
    * Connection #0 to host localhost left intact
    curl: (56) LibreSSL SSL_read: LibreSSL/3.3.6: error:1404C45C:SSL routines:ST_OK:reason(1116), errno 0
    ```

    Example output for port 8444:

    ```
    ...
    * Request completely sent off
    < HTTP/2 200 
    ...
    ```
5. Repeat the request with a valid certificate. Verify that both requests succeed.

## Additional TLS settings

You can configure your listeners to enforce other TLS settings, such as a minimum or maximum TLS version, or specific cipher suites. For more information, see [Additional TLS settings](additional-tls-settings.md).

## Cleanup

You can remove the resources that you created in this guide.

```sh
kubectl delete httproute httpbin-https -n httpbin
kubectl delete gateway mtls -n agentgateway-system
kubectl delete secret https-cert -n agentgateway-system
kubectl delete configmap ca-cert -n agentgateway-system
rm -rf ../example_certs
```

[HTTPS](https.md)[TCP](tcp.md)
