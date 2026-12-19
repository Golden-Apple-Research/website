# HTTPS

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Create an HTTPS listener on your gateway proxy to terminate TLS traffic.

Create an HTTPS listener on your agentgateway proxy so that your proxy listens for secured HTTPS traffic.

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
3. Decide whether to set up a listener inline on the Gateway resource or as a separate ListenerSet resource. For more information, see the [Listener overview](listener-overview.md).

## Create a TLS certificate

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

## Set up an HTTPS listener

Set up an HTTPS listener on your Gateway.

1. Create a Gateway resource with an HTTPS listener. The following Gateway listener terminates incoming TLS traffic on port 443 by using the TLS certificates that you created earlier.
2.  Check the status of the Gateway to make sure that your configuration is accepted. Note that in the output, a `NoConflicts` status of `False` indicates that the Gateway is accepted and does not conflict with other Gateway configuration.

    ```sh
    kubectl get gateway https -n agentgateway-system -o yaml
    ```
3. Create an HTTPRoute resource for the httpbin app that is served by the Gateway or ListenerSet that you created.
4.  Verify that the HTTPRoute is applied successfully.

    ```sh
    kubectl get httproute/httpbin-https -n httpbin -o yaml
    ```

    Example output: Notice in the `status` section that the parentRef is either the Gateway or the ListenerSet, depending on how you attached the HTTPRoute.

    ```yaml
    ...
    status:
    ...
      parentRef:
        group: gateway.networking.k8s.io
        kind: Gateway
        name: https
        namespace: agentgateway-system
    ```
5. Verify that the listener now has a route attached.
6. Get the external address of the gateway and save it in an environment variable.
7.  Send a request to the httpbin app and verify that you see the TLS handshake and you get back a 200 HTTP response code.

    Example output:

    ```
    * Added https.example.com:443:172.18.0.5 to DNS cache
    * Hostname https.example.com was found in DNS cache
    *   Trying 172.18.0.5:443...
    * Connected to https.example.com (172.18.0.5) port 443
    * ALPN: curl offers h2,http/1.1
    * (304) (OUT), TLS handshake, Client hello (1):
    * (304) (IN), TLS handshake, Server hello (2):
    * (304) (IN), TLS handshake, Unknown (8):
    * (304) (IN), TLS handshake, Certificate (11):
    * (304) (IN), TLS handshake, CERT verify (15):
    * (304) (IN), TLS handshake, Finished (20):
    * (304) (OUT), TLS handshake, Finished (20):
    * SSL connection using TLSv1.3 / AEAD-AES256-GCM-SHA384 / [blank] / UNDEF
    * ALPN: server accepted h2
    * Server certificate:
    *  subject: CN=*.example.com; O=any domain
    *  issuer: O=any domain; CN=*
    *  SSL certificate verify result: unable to get local issuer certificate (20), continuing anyway.
    * using HTTP/2
    * [HTTP/2] [1] OPENED stream for https://https.example.com:443/status/200
    * [HTTP/2] [1] [:method: GET]
    * [HTTP/2] [1] [:scheme: https]
    * [HTTP/2] [1] [:authority: https.example.com]
    * [HTTP/2] [1] [:path: /status/200]
    * [HTTP/2] [1] [user-agent: curl/8.7.1]
    * [HTTP/2] [1] [accept: */*]
    > GET /status/200 HTTP/2
    > Host: https.example.com
    > User-Agent: curl/8.7.1
    > Accept: */*
    > 
    * Request completely sent off
    < HTTP/2 200 
    HTTP/2 200 
    ...
    ```

## Share the HTTPS port with a TLS passthrough listener

An HTTPS listener and a TLS passthrough listener can share a port on one Gateway. The proxy uses each connection’s Server Name Indication (SNI) hostname to select a listener.

* **HTTPS**: The gateway terminates TLS.
* **TLS passthrough**: The backend terminates TLS. Use this for services that manage their own certificates or require end-to-end mutual TLS.

Sharing a port avoids a second Gateway and often a second load balancer and IP address. The listeners must claim different hostnames. This example creates a separate `https-passthrough` Gateway so that the `https` Gateway from the previous sections stays unchanged. In your own setup, you can add the TLS listener to an existing Gateway instead. For conflict rules, see [Listener precedence](listener-overview.md#listener-precedence).

The following steps reuse the root certificate, the `https` Secret, and the httpbin app from the previous sections.

1.  Create a server certificate for `passthrough.example.com`, signed by the existing root certificate. The passthrough backend presents this certificate.

    ```sh
    openssl req -new -nodes -newkey rsa:2048 \
      -keyout example_certs/passthrough.key -out example_certs/passthrough.csr \
      -subj "/CN=passthrough.example.com"
    printf "subjectAltName=DNS:passthrough.example.com\n" > example_certs/passthrough.ext
    openssl x509 -req -sha256 -days 365 \
      -CA example_certs/root.crt -CAkey example_certs/root.key -set_serial 1 \
      -in example_certs/passthrough.csr -out example_certs/passthrough.crt \
      -extfile example_certs/passthrough.ext
    ```

    Example output of the last command:

    ```console
    Certificate request self-signature ok
    subject=CN=passthrough.example.com
    ```
2.  Store the certificate in a Secret in the `httpbin` namespace, where the passthrough backend runs.

    ```sh
    kubectl create secret tls passthrough-server-certs -n httpbin \
      --key example_certs/passthrough.key \
      --cert example_certs/passthrough.crt
    kubectl label secret passthrough-server-certs -n httpbin example=httpbin-https
    ```

    Example output:

    ```console
    secret/passthrough-server-certs created
    secret/passthrough-server-certs labeled
    ```
3.  Deploy an nginx server that terminates TLS with that certificate.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: passthrough-nginx
      namespace: httpbin
      labels:
        example: httpbin-https
    data:
      nginx.conf: |
        events {}
        http {
          server {
            listen 8443 ssl;
            server_name passthrough.example.com;
            ssl_certificate /etc/nginx-server-certs/tls.crt;
            ssl_certificate_key /etc/nginx-server-certs/tls.key;
            location / {
              default_type text/plain;
              return 200 "hello from the TLS passthrough backend\n";
            }
          }
        }
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: passthrough-nginx
      namespace: httpbin
      labels:
        example: httpbin-https
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: passthrough-nginx
      template:
        metadata:
          labels:
            app: passthrough-nginx
        spec:
          containers:
          - name: nginx
            image: nginx:1.31
            ports:
            - containerPort: 8443
            volumeMounts:
            - name: config
              mountPath: /etc/nginx/nginx.conf
              subPath: nginx.conf
              readOnly: true
            - name: certs
              mountPath: /etc/nginx-server-certs
              readOnly: true
          volumes:
          - name: config
            configMap:
              name: passthrough-nginx
          - name: certs
            secret:
              secretName: passthrough-server-certs
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: passthrough-nginx
      namespace: httpbin
      labels:
        example: httpbin-https
    spec:
      selector:
        app: passthrough-nginx
      ports:
      - name: https
        port: 443
        targetPort: 8443
    EOF
    ```

    Example output:

    ```console
    configmap/passthrough-nginx created
    deployment.apps/passthrough-nginx created
    service/passthrough-nginx created
    ```
4.  Create a Gateway with an HTTPS listener and a TLS passthrough listener on port 443.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: Gateway
    metadata:
      name: https-passthrough
      namespace: agentgateway-system
      labels:
        example: httpbin-https
    spec:
      gatewayClassName: agentgateway
      listeners:
      - name: https
        protocol: HTTPS
        port: 443
        hostname: https.example.com
        tls:
          mode: Terminate
          certificateRefs:
          - name: https
            kind: Secret
        allowedRoutes:
          namespaces:
            from: All
      - name: tls-passthrough
        protocol: TLS
        port: 443
        hostname: passthrough.example.com
        tls:
          mode: Passthrough
        allowedRoutes:
          namespaces:
            from: All
    EOF
    ```

    Review the following table to understand this configuration.

    | Setting                      | Description                                                                                                                                                           |
    | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `spec.listeners[].port`      | Both listeners use port 443. Only an `HTTPS` listener and a `TLS` listener can share a port this way. Any other mix of protocols on one port is a `ProtocolConflict`. |
    | `spec.listeners[].hostname`  | The SNI hostname that selects the listener. Each listener on the port must claim a different hostname.                                                                |
    | `spec.listeners[0].tls.mode` | `Terminate` for the HTTPS listener. The gateway decrypts the connection with the `https` Secret and routes the HTTP request.                                          |
    | `spec.listeners[1].tls.mode` | `Passthrough` for the TLS listener. The gateway forwards the encrypted connection without decrypting it.                                                              |
5.  Create an HTTPRoute for the HTTPS listener and a TLSRoute for the TLS passthrough listener.

    ```yaml
    kubectl apply -f- <<EOF
    apiVersion: gateway.networking.k8s.io/v1
    kind: HTTPRoute
    metadata:
      name: httpbin-shared-port
      namespace: httpbin
      labels:
        example: httpbin-https
    spec:
      parentRefs:
      - name: https-passthrough
        namespace: agentgateway-system
        sectionName: https
      hostnames:
      - https.example.com
      rules:
      - backendRefs:
        - name: httpbin
          port: 8000
    ---
    apiVersion: gateway.networking.k8s.io/v1
    kind: TLSRoute
    metadata:
      name: passthrough-nginx
      namespace: httpbin
      labels:
        example: httpbin-https
    spec:
      parentRefs:
      - name: https-passthrough
        namespace: agentgateway-system
        sectionName: tls-passthrough
      hostnames:
      - passthrough.example.com
      rules:
      - backendRefs:
        - name: passthrough-nginx
          port: 443
    EOF
    ```

    Example output:

    ```console
    httproute.gateway.networking.k8s.io/httpbin-shared-port created
    tlsroute.gateway.networking.k8s.io/passthrough-nginx created
    ```
6.  Verify that both listeners are accepted and programmed. Each should have one route attached.

    ```sh
    kubectl get gateway https-passthrough -n agentgateway-system \
      -o jsonpath='{range .status.listeners[*]}{.name}{": attachedRoutes="}{.attachedRoutes}{"\n"}{range .conditions[*]}{"  "}{.type}={.status} ({.reason}){"\n"}{end}{end}'
    ```

    Example output:

    ```console
    https: attachedRoutes=1
      Accepted=True (Accepted)
      Conflicted=False (NoConflicts)
      Programmed=True (Programmed)
      ResolvedRefs=True (ResolvedRefs)
    tls-passthrough: attachedRoutes=1
      Accepted=True (Accepted)
      Conflicted=False (NoConflicts)
      Programmed=True (Programmed)
      ResolvedRefs=True (ResolvedRefs)
    ```
7. Get the address of the Gateway.
8.  Send a request to the HTTPS hostname. The gateway presents its own `*.example.com` certificate and returns the httpbin response.

    Example output:

    ```console
    * ALPN: server accepted h2
    * Server certificate:
    *  subject: CN=*.example.com; O=any domain
    *  subjectAltName: host "https.example.com" matched cert's "*.example.com"
    *  issuer: O=any domain; CN=*
    ...
    < HTTP/2 200
    ```
9.  Send a request to the passthrough hostname. The gateway forwards the encrypted connection. The nginx server presents its `passthrough.example.com` certificate and answers the request.

    Example output:

    ```console
    * ALPN: server accepted http/1.1
    * Server certificate:
    *  subject: CN=passthrough.example.com
    *  subjectAltName: host "passthrough.example.com" matched cert's "passthrough.example.com"
    *  issuer: O=any domain; CN=*
    ...
    < HTTP/1.1 200 OK
    < Server: nginx/1.27.5
    ...
    hello from the TLS passthrough backend
    ```

## Cleanup

You can remove the resources that you created in this guide.

{% tabs %}
{% tab title="Gateway listeners" %}
```sh
kubectl delete -A gateways,httproutes,secret -l example=httpbin-https
rm -rf example_certs
```
{% endtab %}

{% tab title="ListenerSet" %}
```sh
kubectl delete -A gateways,httproutes,listenersets,secret -l example=httpbin-https
rm -rf example_certs
```
{% endtab %}
{% endtabs %}

If you shared the HTTPS port with a TLS passthrough listener, also delete the TLSRoute and the nginx server.

```sh
kubectl delete -A tlsroutes,deployments,services,configmaps -l example=httpbin-https
```

[HTTP](http.md)[mTLS (FrontendTLS)](mtls-frontendtls.md)
