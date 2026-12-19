# Install with Helm

## Install with Helm

Install kagent and Agent Substrate with Helm alone, on a development database, to get a working installation.

## Install with Helm

Install kagent with Helm and kubectl alone, in five steps, on a development database. For a production setup, follow Advanced Install.

[Start with the CRDs](install-with-helm.md#install-the-crds)

This page gets a working installation running with Helm, without the `kagent` CLI. It makes the simplest choices at each step, so that you can copy the commands as they are.

{% hint style="warning" %}
The database and the object store in this page are for evaluation only. The database runs in the cluster with fixed passwords, without TLS, and without durable storage, and the object store uses the fixed `rustfsadmin` credentials. For an installation that you keep, use your own PostgreSQL, as described in [Advanced Install](advanced-install.md#install-with-helm).
{% endhint %}

### Before you begin

1. Have a Kubernetes cluster at version **1.37 or later**. To create a local one, see <a href="../../get-started/quickstart.md#before-you-begin" target="_blank">Before you begin</a> in the Quickstart.
2. Install <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a> 3, <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, <a href="https://jqlang.org/download/" target="_blank">`jq`</a>, and <a href="https://www.openssl.org/" target="_blank">`openssl`</a>.
3.  Install `kubectl-ate`, the Agent Substrate plugin for `kubectl`. You use it once, to create the identity material.

    ```bash
    curl -fsSL -o kubectl-ate \
      "https://github.com/kagent-dev/substrate/releases/download/v1.1.0/kubectl-ate-$(uname -s | tr '[:upper:]' '[:lower:]')-$(uname -m | sed 's/x86_64/amd64/; s/aarch64/arm64/')"
    chmod +x kubectl-ate
    sudo mv kubectl-ate /usr/local/bin/
    kubectl ate --help
    ```
4.  Set your model provider API key. This page uses OpenAI. For other providers, see <a href="configure-model-providers/" target="_blank">Configure model providers</a>.

    ```bash
    export OPENAI_API_KEY="your-api-key-here"
    ```

### Install the CRDs

The custom resource definitions of kagent and Agent Substrate install from their own charts. These commands also create the `kagent` and `ate-system` namespaces.

```bash
helm upgrade --install kagent-crds \
  oci://ghcr.io/kagent-dev/kagent/helm/kagent-crds \
  --version 1.1.0 \
  --namespace kagent --create-namespace --wait

helm upgrade --install substrate-crds \
  oci://ghcr.io/kagent-dev/substrate/helm/substrate-crds \
  --version 1.1.0 \
  --namespace ate-system --create-namespace --wait
```

### Set up identity

Agent Substrate signs and verifies the identity of every component. You create the keys that it signs with, tell its API server how to verify callers, and install the controller that issues certificates.

1.  Create the certificate and token pools.

    ```bash
    kubectl create namespace podcertificate-controller-system

    for pool in service-dns-ca-pool postgres-ca-pool pod-identity-ca-pool; do
      kubectl ate admin make-ca-pool --ca-id=1 --key-type=ED25519 \
        --name=${pool} --secret-namespace=podcertificate-controller-system
    done

    kubectl ate admin make-jwt-pool --key-id=1 \
      --name=actor-id-jwt-pool --secret-namespace=ate-system
    kubectl ate admin make-ca-pool --ca-id=1 --key-type=ED25519 \
      --name=actor-id-ca-pool --secret-namespace=ate-system
    kubectl ate admin make-ca-pool --ca-id=1 --key-type=ECDSAP256 \
      --name=egress-mitm-ca-pool --secret-namespace=ate-system
    ```
2.  Configure how the Agent Substrate API server authenticates callers.

    ```bash
    actor_id_ca_root="$(kubectl get secret actor-id-ca-pool -n ate-system \
      -o jsonpath='{.data.pool}' | base64 --decode \
      | jq -r '.CAs[0].RootCertificateDER' | base64 --decode \
      | openssl x509 -inform der -outform pem)"

    kubectl create secret generic actor-id-ca-certs -n ate-system \
      --from-literal=ca.crt="${actor_id_ca_root}"

    k8s_issuer="$(kubectl get --raw /.well-known/openid-configuration | jq -r .issuer)"

    kubectl create configmap ate-api-authentication -n ate-system \
      --from-literal=authentication.yaml="jwtProviders:
    - name: kubernetes
      issuer: ${k8s_issuer}
      audiences: [api.ate-system.svc]
      certificateAuthorityFile: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
      discoveryTokenFile: /var/run/secrets/kubernetes.io/serviceaccount/token
    "
    ```

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>This configuration suits a cluster whose token issuer is inside the cluster, such as kind. A managed cluster with a public issuer, such as GKE, needs a different form. See <a href="advanced-install.md#set-up-certificates-and-identity" target="_blank">Set up certificates and identity</a>.</p></div>
3.  Install the controller that issues the certificates.

    ```bash
    helm upgrade --install substrate-podcert \
      oci://ghcr.io/kagent-dev/substrate/helm/substrate-podcert \
      --version 1.1.0 \
      --namespace podcertificate-controller-system \
      --wait --timeout 5m
    ```

### Start a development database

kagent and Agent Substrate share one PostgreSQL database, each in its own schema. The charts do not deploy a database, so start one, create the roles and schemas, and store the connection strings.

1.  Run PostgreSQL in the cluster. The `readinessProbe` field holds the rollout until PostgreSQL accepts TCP connections, because the `psql` step fails during database initialization.

    ```yaml
    kubectl apply -f - <<EOF
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: postgres
      namespace: kagent
    spec:
      selector:
        matchLabels:
          app: postgres
      template:
        metadata:
          labels:
            app: postgres
        spec:
          containers:
            - name: postgres
              image: postgres:18-alpine
              env:
                - name: POSTGRES_PASSWORD
                  value: dev-admin-password
                - name: POSTGRES_DB
                  value: kagent
              ports:
                - containerPort: 5432
              readinessProbe:
                exec:
                  command: ["pg_isready", "-h", "127.0.0.1", "-U", "postgres", "-d", "kagent"]
                periodSeconds: 2
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: postgres
      namespace: kagent
    spec:
      selector:
        app: postgres
      ports:
        - port: 5432
    EOF
    kubectl rollout status deploy/postgres -n kagent --timeout=180s
    ```
2.  Create the roles and schemas. Each project ships a setup script, which you run with the `psql` that is inside the database pod.

    ```bash
    export KAGENT_OWNER_PASSWORD=dev-kagent-owner KAGENT_READWRITE_PASSWORD=dev-kagent-rw
    export SUBSTRATE_OWNER_PASSWORD=dev-substrate-owner SUBSTRATE_READWRITE_PASSWORD=dev-substrate-rw

    curl -sSLo kagent-setup.sql https://raw.githubusercontent.com/kagent-dev/kagent/refs/tags/v1.1.0/go/core/pkg/postgressetup/setup.sql
    curl -sSLo substrate-setup.sql https://raw.githubusercontent.com/kagent-dev/substrate/refs/tags/v1.1.0/pkg/postgressetup/setup.sql

    kubectl exec -i -n kagent deploy/postgres -- \
      env KAGENT_OWNER_PASSWORD="$KAGENT_OWNER_PASSWORD" KAGENT_READWRITE_PASSWORD="$KAGENT_READWRITE_PASSWORD" \
      psql -U postgres -d kagent --no-psqlrc --set=ON_ERROR_STOP=1 --single-transaction \
      --set=kagent_schema=kagent \
      --set=kagent_owner_role=kagent_owner --set=kagent_owner_user=kagent_owner_user \
      --set=kagent_readwrite_role=kagent_readwrite --set=kagent_readwrite_user=kagent_readwrite_user \
      --command='\getenv kagent_owner_password KAGENT_OWNER_PASSWORD' \
      --command='\getenv kagent_readwrite_password KAGENT_READWRITE_PASSWORD' \
      --file=/dev/stdin < kagent-setup.sql

    kubectl exec -i -n kagent deploy/postgres -- \
      env SUBSTRATE_OWNER_PASSWORD="$SUBSTRATE_OWNER_PASSWORD" SUBSTRATE_READWRITE_PASSWORD="$SUBSTRATE_READWRITE_PASSWORD" \
      psql -U postgres -d kagent --no-psqlrc --set=ON_ERROR_STOP=1 --single-transaction \
      --set=substrate_schema=substrate \
      --set=substrate_owner_role=substrate_owner --set=substrate_owner_user=substrate_owner_user \
      --set=substrate_readwrite_role=substrate_readwrite --set=substrate_readwrite_user=substrate_readwrite_user \
      --command='\getenv substrate_owner_password SUBSTRATE_OWNER_PASSWORD' \
      --command='\getenv substrate_readwrite_password SUBSTRATE_READWRITE_PASSWORD' \
      --file=/dev/stdin < substrate-setup.sql
    ```
3.  Store the connection strings in the Secrets that the charts read.

    ```bash
    DB="postgres.kagent.svc:5432/kagent?sslmode=disable"

    kubectl create secret generic kagent-postgres-owner -n kagent \
      --from-literal=ownerConnectionString="postgresql://kagent_owner_user:${KAGENT_OWNER_PASSWORD}@${DB}"
    kubectl create secret generic kagent-postgres-readwrite -n kagent \
      --from-literal=readWriteConnectionString="postgresql://kagent_readwrite_user:${KAGENT_READWRITE_PASSWORD}@${DB}"
    kubectl create secret generic substrate-postgres-owner -n ate-system \
      --from-literal=ownerConnectionString="postgresql://substrate_owner_user:${SUBSTRATE_OWNER_PASSWORD}@${DB}"
    kubectl create secret generic substrate-postgres-readwrite -n ate-system \
      --from-literal=readWriteConnectionString="postgresql://substrate_readwrite_user:${SUBSTRATE_READWRITE_PASSWORD}@${DB}"
    ```

### Install Agent Substrate

Agent Substrate installs as two releases: `substrate-atelet`, the agent that runs on each node, and `substrate`, the control plane.

1.  Install `atelet`, and wait for it to roll out. The values point `atelet` at the RustFS object store at `rustfs.ate-system.svc:9000`, which is installed with the control plane in the next step.

    ```bash
    kubectl create secret generic kagent-rustfs-credentials -n ate-system \
      --from-literal=AWS_ACCESS_KEY_ID=rustfsadmin \
      --from-literal=AWS_SECRET_ACCESS_KEY=rustfsadmin

    helm upgrade --install substrate-atelet \
      oci://ghcr.io/kagent-dev/substrate/helm/substrate-atelet \
      --version 1.1.0 \
      --namespace ate-system \
      --wait --timeout 10m \
      -f - <<EOF
    preview:
      - PerTemplateSnapshotLocation
      - GoldenEgressPolicy
    objectStore:
      backend: s3
      endpoint: http://rustfs.ate-system.svc:9000
      region: us-east-1
      pathStyle: true
      credentialsSecret: kagent-rustfs-credentials
    EOF

    kubectl rollout status daemonset/atelet -n ate-system --timeout=5m
    ```
2.  Install the control plane.

    ```bash
    helm upgrade --install substrate \
      oci://ghcr.io/kagent-dev/substrate/helm/substrate \
      --version 1.1.0 \
      --namespace ate-system \
      --wait --timeout 10m \
      -f - <<EOF
    atelet:
      enabled: false
    preview:
      - PerTemplateSnapshotLocation
      - GoldenEgressPolicy
    ateApi:
      authorization:
        bootstrapOwners:
          - spiffe://cluster.local/ns/kagent/sa/kagent-controller
          - system:serviceaccount:ate-system:ate-client
    atenetRouter:
      ingressAllowedSPIFFEIDs:
        - spiffe://cluster.local/ns/kagent/sa/kagent-controller
    credentialProvider:
      namespacePolicies:
        - atespace: kagent
          allowedNamespaces: [kagent]
    EOF
    ```

### Install kagent

1.  Store your API key, and let the `kagent` namespace reach the Agent Substrate API.

    ```bash
    kubectl create secret generic kagent-openai -n kagent \
      --from-literal=OPENAI_API_KEY="${OPENAI_API_KEY}"

    kubectl label namespace kagent ate.dev/api-access=true
    ```
2.  Install kagent. The values create the worker pool and the three default harnesses, so that you can build an agent straight away.

    ```bash
    helm upgrade --install kagent \
      oci://ghcr.io/kagent-dev/kagent/helm/kagent \
      --version 1.1.0 \
      --namespace kagent --timeout 12m \
      -f - <<EOF
    config:
      server:
        grpcReflection: true
    controller:
      substrateClientCertificate:
        enabled: true
    substrateWorkerPool:
      create: true
      workerImage: "ghcr.io/kagent-dev/substrate/ateworker-gvisor:v1.1.0"
    harnesses:
      enabled: true
    EOF

    kubectl rollout status deployment/kagent-controller -n kagent --timeout=300s
    ```

### Check the installation

1.  List the releases. All six show `deployed`.

    ```bash
    helm list -A
    ```

    Example output:

    ```console
    NAME               NAMESPACE                          STATUS    CHART
    kagent             kagent                             deployed  kagent-1.1.0
    kagent-crds        kagent                             deployed  kagent-crds-1.1.0
    substrate          ate-system                         deployed  substrate-1.1.0
    substrate-atelet   ate-system                         deployed  substrate-atelet-1.1.0
    substrate-crds     ate-system                         deployed  substrate-crds-1.1.0
    substrate-podcert  podcertificate-controller-system   deployed  substrate-podcert-1.1.0
    ```
2.  Wait until the kagent pods are running.

    ```bash
    kubectl wait pods --all -n kagent --for=condition=Ready --timeout=300s
    ```
3.  Open the UI. Leave the command running, and open <a href="http://localhost:8082/" target="_blank">http://localhost:8082</a>.

    ```bash
    kubectl port-forward -n kagent svc/kagent-ui 8082:8080
    ```

Now <a href="../../get-started/build-your-first-agent.md" target="_blank">build your first agent</a>.

### Go further

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Build your first agent</strong></td><td>Create your first agent in the kagent UI or as YAML.</td><td><a href="../../get-started/build-your-first-agent.md">build-your-first-agent.md</a></td></tr><tr><td><strong>Advanced Install</strong></td><td>Your own PostgreSQL, TLS, and every choice explained.</td><td><a href="advanced-install.md#install-with-helm">#install-with-helm</a></td></tr><tr><td><strong>Helm reference</strong></td><td>Every value of the kagent chart.</td><td><a href="../reference/helm-reference.md">helm-reference.md</a></td></tr><tr><td><strong>Operational considerations</strong></td><td>What to change before production.</td><td><a href="../operations/run-and-maintain/operational-considerations.md">operational-considerations.md</a></td></tr></tbody></table>

[Advanced Install](advanced-install.md)
