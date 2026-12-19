# HTTPS redirect

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Redirect HTTP traffic to HTTPS.

Redirect HTTP traffic to HTTPS.

For more information, see the <a href="https://gateway-api.sigs.k8s.io/reference/api-spec/main/spec/#httprequestredirectfilter" target="_blank">Kubernetes Gateway API documentation</a>.

## Before you begin

1. Set up an [agentgateway proxy](../../gateway-setup/set-up-an-agentgateway-proxy.md).
2. [Install the httpbin sample app](../../install/sample-app.md).

## Set up an HTTPS listener

1.  Create a directory to store your TLS credentials in.

    ```sh
    mkdir example_certs
    ```
2.  Create a self-signed root certificate. The following command creates a root certificate that is valid for a year and can serve any hostname. You use this certificate to sign the server certificate for the gateway later. For other command options, see the <a href="https://docs.openssl.org/master/man1/openssl-req/" target="_blank">OpenSSL docs</a>.

    ```sh
    # root cert
    openssl req -x509 -sha256 \
    -nodes -days 365 \
    -newkey rsa:2048 \
    -subj '/O=any domain/CN=*' \
    -keyout example_certs/root.key \
    -out example_certs/root.crt
    ```
3.  Create an OpenSSL configuration that matches the HTTPS hostname you plan to use. This example assumes that you want to use `example.com` as your domain. To use a different one, replace every `example.com` reference with the base domain that you want your listener to serve.

    ```sh
    cat <<'EOF' > example_certs/gateway.cnf
    [ req ]
    default_bits = 2048
    prompt = no
    default_md = sha256
    distinguished_name = dn
    req_extensions = req_ext
    [ dn ]
    CN = *.example.com
    O = any domain
    [ req_ext ]
    subjectAltName = @alt_names
    [ alt_names ]
    DNS.1 = *.example.com
    DNS.2 = example.com
    EOF
    ```
4.  Use the configuration and root certificate to create and sign the gateway certificate.

    ```sh
    openssl req -new -nodes -keyout example_certs/gateway.key -out example_certs/gateway.csr -config example_certs/gateway.cnf
    openssl x509 -req -sha256 -days 365 \
      -CA example_certs/root.crt -CAkey example_certs/root.key -set_serial 0 \
      -in example_certs/gateway.csr -out example_certs/gateway.crt \
      -extfile example_certs/gateway.cnf -extensions req_ext
    ```
5.  Create a Kubernetes secret to store your server TLS certificate. You create the secret in the same cluster and namespace that the gateway will be deployed to.

    ```sh
    kubectl create secret tls -n agentgateway-system https \
      --key example_certs/gateway.key \
      --cert example_certs/gateway.crt
    kubectl label secret https example=httpbin-https --namespace agentgateway-system
    ```
6.  Configure an HTTPS listener on the Gateway that you created earlier. Note that your Gateway now has two listeners, `http` and `https`. You reference these listeners later in this guide to configure the HTTP to HTTPS redirect.

    ```yaml
    kubectl apply -f- <<EOF
    kind: Gateway
    apiVersion: gateway.networking.k8s.io/v1
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      listeners:
      - protocol: HTTP
        port: 80
        name: http
        allowedRoutes:
          namespaces:
            from: All
      - name: https
        port: 443
        protocol: HTTPS
        tls:
          mode: Terminate
          certificateRefs:
            - name: https
              kind: Secret
        allowedRoutes:
          namespaces:
            from: All
    EOF
    ```

## Redirect HTTP traffic to HTTPS

1.  Create an HTTPRoute for the httpbin app that sets up a `RequestRedirect` filter. By using the `https` scheme, you instruct the Gateway to redirect HTTP traffic to HTTPS and send back a 301 HTTP response code to the client.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-https-redirect
      namespace: httpbin
      labels:
        gateway: https
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
          sectionName: http
      hostnames: 
        - redirect.example
      rules:
        - matches:
            - path:
                type: PathPrefix
                value: /
          filters:
            - type: RequestRedirect
              requestRedirect:
                scheme: https
                statusCode: 301
    EOF
    ```

    | Setting                                                                            | Description                                                                                                                                                        |
    | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
    | <p><code>spec.parentRefs.name</code><br><code>spec.parentRefs.namespace</code></p> | The name and namespace of the Gateway resource that serves the route. In this example, you use the Gateway that you set up earlier.                                |
    | `spec.parentRefs.sectionName`                                                      | The Gateway listener to bind this route to. In this example, you want to apply the HTTPS redirect to all traffic that is sent to the HTTP listener on the Gateway. |
    | `spec.hostnames`                                                                   | The hostname for which you want to apply the redirect.                                                                                                             |
    | `spec.rules.filters.type`                                                          | The type of filter that you want to apply to incoming requests. In this example, the `RequestRedirect` is used.                                                    |
    | `spec.rules.filters.requestRedirect.scheme`                                        | The type of redirect that you want to apply. The `https` scheme redirects all incoming HTTP traffic to HTTPS.                                                      |
    | `spec.rules.filters.requestRedirect.statusCode`                                    | The HTTP status code that you want to return to the client in case of a redirect. For a permanent redirect, use the 301 HTTP status code.                          |
2.  Create another HTTPRoute for the httpbin app that routes incoming HTTPS traffic to the httpbin app. Note that you bind this HTTPRoute to the HTTPS listener on your gateway by using `sectionName: https`.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-https
      namespace: httpbin
      labels:
        gateway: https
    spec:
      parentRefs:
        - name: agentgateway-proxy
          namespace: agentgateway-system
          sectionName: https
      hostnames: 
        - redirect.example
      rules:
        - backendRefs:
            - name: httpbin
              port: 8000
    EOF
    ```
3.  Send an HTTP request to the httpbin app on the `redirect.example` domain. Verify that you get back a 301 HTTP response code and that your redirect location shows `https://redirect.example:8080/status/200`.

    Example output:

    ```console
    * Request completely sent off
    < HTTP/1.1 301 Moved Permanently
    HTTP/1.1 301 Moved Permanently
    < location: https://redirect.example:8080/status/200
    location: https://redirect.example:8080/status/200
    < server: envoy
    server: envoy
    < content-length: 0
    content-length: 0
    ```
4.  Send an HTTPS request to the httpbin app on the `redirect.example` domain. Verify that you get back a 200 HTTP response code and that you can see a successful TLS handshake with the gateway.

    Example output:

    ```console
    * ALPN: curl offers h2,http/1.1
    * (304) (OUT), TLS handshake, Client hello (1):
    * (304) (IN), TLS handshake, Server hello (2):
    * (304) (IN), TLS handshake, Unknown (8):
    * (304) (IN), TLS handshake, Certificate (11):
    * (304) (IN), TLS handshake, CERT verify (15):
    * (304) (IN), TLS handshake, Finished (20):
    * (304) (OUT), TLS handshake, Finished (20):
    * SSL connection using TLSv1.3 / AEAD-CHACHA20-POLY1305-SHA256 / [blank] / UNDEF
    * ALPN: server did not agree on a protocol. Uses default.
    * Server certificate:
    *  subject: CN=*; O=any domain
    *  issuer: O=any domain; CN=*
    *  SSL certificate verify result: unable to get local issuer certificate (20), continuing anyway.
    * using HTTP/1.x
    > GET /status/200 HTTP/1.1
    > Host: redirect.example
    > User-Agent: curl/8.7.1
    > Accept: */*
    > 
    * Request completely sent off
    < HTTP/1.1 200 OK
    HTTP/1.1 200 OK
    ...
    ```

## Cleanup

You can remove the resources that you created in this guide.

1.  Remove the HTTPRoutes for the httpbin app and the Kubernetes secret that holds the TLS certificate and key.

    ```sh
    kubectl delete httproute,secret -A -l gateway=https --ignore-not-found
    ```
2.  Remove the `example_certs` directory that stores your TLS credentials.

    ```sh
    rm -rf example_certs
    ```
3.  Remove the HTTPS listener from your Gateway.

    ```yaml
    kubectl apply -f- <<EOF
    kind: Gateway
    apiVersion: gateway.networking.k8s.io/v1
    metadata:
      name: agentgateway-proxy
      namespace: agentgateway-system
    spec:
      gatewayClassName: agentgateway
      listeners:
      - protocol: HTTP
        port: 80
        name: http
        allowedRoutes:
          namespaces:
            from: All
    EOF
    ```

[Host redirect](host-redirect.md)
