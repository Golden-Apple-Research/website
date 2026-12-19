# Sample app

Verified : Automated tests passed for: Kubernetes resources: The Kubernetes resources on this page were checked against their API schemas. End-to-end run: Every step ran in a fresh test environment and the results were checked.

Set up the httpbin sample app to try traffic management, security, and resiliency guides.

The httpbin app lets you test out agentgateway for non-agentic HTTP traffic by sending requests to it and receiving responses.

## About

Review the following diagram to understand the setup.

```
    flowchart LR
    A[client] -->|example.com| B[gateway proxy]
    B --> C[httpbin backend]
  
```

* The client calls the `www.example.com` hostname that you set up in the Gateway configuration.
* The agentgateway proxy receives the request. Based on the routing rules that you set up in the Gateway configuration, the gateway proxy forwards the traffic to the backend destination, which is the httpbin service. The gateway proxy is available from an external LoadBalancer service that is backed by an IP address that your cloud provider typically assigns. For testing in a local cluster where you do not have an external service, you can enable port-forwarding so that the gateway proxy listens on the localhost instead.
* The httpbin service receives and responds to the request. Note that the httpbin service does not have to be publicly exposed because the gateway proxy handles the external traffic. Instead, it can have an internal service type, such as ClusterIP.

## Before you begin

[Install the agentgateway control plane](../get-started/).

## Install httpbin

### Step 1: Install the httpbin app

Install the sample httpbin app.

1.  Install the httpbin app.

    ```sh
    kubectl apply -f https://raw.githubusercontent.com/kgateway-dev/kgateway/refs/heads/main/examples/httpbin.yaml
    ```
2.  Verify that the httpbin app is up and running.

    ```sh
    kubectl get pods -n httpbin
    ```

### Step 2: Create a route to the httpbin app

Create an HTTPRoute resource that routes requests to the httpbin app through the Gateway that you created before you began.

```sh
kubectl apply -f- <<EOF
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: httpbin
  namespace: httpbin
spec:
  parentRefs:
    - name: agentgateway-proxy
      namespace: agentgateway-system
  hostnames:
    - "www.example.com"
  rules:
    - backendRefs:
        - name: httpbin
          port: 8000
EOF
```

### Step 3: Send a request to the httpbin app

Send a request to the httpbin app through the agentgateway proxy.

{% tabs %}
{% tab title="Cloud Provider LoadBalancer" %}
1.  Get the external address of the gateway proxy and save it in an environment variable.

    ```sh
    export INGRESS_GW_ADDRESS=$(kubectl get svc -n agentgateway-system agentgateway-proxy -o=jsonpath="{.status.loadBalancer.ingress[0]['hostname','ip']}")
    echo $INGRESS_GW_ADDRESS
    ```
2.  Send a request to the httpbin app and verify that you get back a 200 HTTP response code. Note that it might take a few seconds for the load balancer service to become fully ready and accept traffic.

    ```sh
    curl -i http://$INGRESS_GW_ADDRESS:80/headers -H "host: www.example.com"
    ```

    Example output:

    ```txt
    HTTP/1.1 200 OK
    access-control-allow-credentials: true
    access-control-allow-origin: *
    content-type: application/json; encoding=utf-8
    content-length: 330
    ```

    ```json
    {
      "headers": {
       "Accept": [
         "*/*"
       ],
       "Host": [
         "www.example.com"
       ],
       "User-Agent": [
         "curl/8.7.1"
       ]
     }
    }
    ```
{% endtab %}

{% tab title="Port-forward for local testing" %}
1.  Port-forward the gateway proxy `http` pod on port 8080.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 8080:80
    ```
2.  Send a request to the httpbin app and verify that you get back a 200 HTTP response code.

    ```sh
    curl -i localhost:8080/headers -H "host: www.example.com"
    ```

    Example output:

    ```txt
    HTTP/1.1 200 OK
    access-control-allow-credentials: true
    access-control-allow-origin: *
    content-type: application/json; encoding=utf-8
    content-length: 330
    ```

    ```json
    {
      "headers": {
        "Accept": [
          "*/*"
        ],
        "Host": [
          "www.example.com"
        ],
        "User-Agent": [
          "curl/8.7.1"
        ]
      }
    }
    ```
{% endtab %}
{% endtabs %}

## Verify in the UI

You can also confirm that the proxy received your configuration in the read-only [UI](/broken/pages/097306a01fbd967ebd05aae97b336673ac448087). In Kubernetes mode, the UI reflects the configuration that the agentgateway controller pushes to the proxy, so it is a quick way to check that your resources took effect.

1.  Forward port 15000 from the `agentgateway-proxy` deployment to your local machine.

    ```sh
    kubectl port-forward deployment/agentgateway-proxy -n agentgateway-system 15000
    ```
2. While the port-forward is running, open <a href="http://localhost:15000/ui/" target="_blank">http://localhost:15000/ui/</a> in your browser.
3. From the **Traffic** menu, click **Routes**. Find your route, and click the view (eye) icon in its row to inspect the route and backend details.

<figure><img src="../../.gitbook/assets/agentgateway ui kube route http.png" alt="" width="600"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/agentgateway ui kube route http dark.png" alt="" width="600"><figcaption></figcaption></figure>

## Next steps

Now that you have agentgateway set up and running, check out the following guides to expand your API gateway capabilities.

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Traffic management</strong></td><td>Add routing capabilities to your httpbin route.</td><td><a href="../traffic-management/">traffic-management</a></td></tr><tr><td><strong>Resiliency</strong></td><td>Make your routes more resilient to failures and disruptions.</td><td><a href="../resiliency/">resiliency</a></td></tr><tr><td><strong>Security</strong></td><td>Secure routes with external authentication and rate limiting policies.</td><td><a href="../security/">security</a></td></tr></tbody></table>

## Cleanup

You can remove the resources that you created in this guide.

1.  Delete the httpbin app.

    ```sh
    kubectl delete -f https://raw.githubusercontent.com/kgateway-dev/kgateway/refs/heads/main/examples/httpbin.yaml
    ```
2.  Delete the HTTPRoute.

    ```sh
    kubectl delete httproute httpbin -n httpbin
    ```
3.  Delete the Gateway.

    ```sh
    kubectl delete gateway http -n agentgateway-system
    ```

[GKE with Cluster Toolkit](gke-with-cluster-toolkit.md)[Advanced settings](advanced-settings.md)
