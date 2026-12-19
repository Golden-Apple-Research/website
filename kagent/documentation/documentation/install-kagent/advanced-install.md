# Advanced Install

## Advanced Install

Verified : Automated tests passed for: End-to-end run: Every step ran in a fresh test environment and the results were checked.

Customize the CLI installation, or install each chart yourself with Helm against your own PostgreSQL database.

## Advanced Install

Customize the CLI installation, or install each chart yourself with Helm against your own PostgreSQL database.

This page covers the installations that need more than one command. To get kagent running quickly, see the [Quickstart](../../get-started/quickstart.md) instead. To compare every path, see [Install kagent](./).

kagent 1.0 runs every agent on [Agent Substrate](../overview/agent-substrate-architecture.md), so an installation sets up two systems in the same cluster. Agent Substrate provides the sandboxed compute that agents run on. kagent provides the Harness, AgentTemplate, and Agent API that you author against.

{% hint style="info" %}
These steps install kagent 1.0 fresh. kagent 1.0 does not support an in-place upgrade from the 0.10.x version line, and installing its custom resource definitions (CRDs) replaces the ones that a 0.10.x installation uses. To move an existing installation, start with [Upgrade from 0.x](../operations/run-and-maintain/upgrade-from-0.x.md#in-place-upgrade-blockers).
{% endhint %}

### Before you begin

1. Install <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a> and <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a> 3. The kagent CLI runs `helm` to install each chart.
2. Prepare a Kubernetes cluster at **1.37 or later**. Agent Substrate depends on the `PodCertificateRequest` and `ClusterTrustBundle` APIs. Both are generally available (GA) in 1.37 and served at `certificates.k8s.io/v1` by default.
3. Set the API key of your model provider. The CLI installation reads it from this variable. A Helm installation stores it in a Secret in a later step.

### Customize the CLI installation

#### Use another model provider

`kagent install` uses OpenAI by default. To use another provider, set that provider’s API key variable and pass its name in the `--provider` flag. For the supported providers, see [Configure model providers](configure-model-providers/).

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
kagent install --provider Anthropic
```

#### Install a specific release

The install script installs the newest kagent release, and the CLI installs the kagent release of its own version. To install a specific release instead, such as the release that these docs cover, pass `--version` to the script.

```bash
curl -sL https://kagent.dev/install | bash -s -- --version v1.1.0
kagent version --client
```

The bash script supports macOS and Linux on `amd64` and `arm64`. On Windows, it runs only in a bash-compatible shell such as Git Bash or MSYS, and installs `kagent.exe` for `amd64`. The PowerShell script installs the same binary without a bash shell. That binary also runs on `arm64`. To pin a release with the PowerShell script, set `KAGENT_VERSION` before you run it.

```powershell
$env:KAGENT_VERSION = "v1.1.0"
irm https://raw.githubusercontent.com/kagent-dev/kagent/main/scripts/get-kagent.ps1 | iex
kagent version --client
```

#### Pass Helm values to the kagent chart

`kagent install` does not take Helm flags of its own. To pass your own values to the kagent chart, list the values files in a CLI configuration file and pass the file with `--config`.

For example, if your cluster uses a DNS domain other than `cluster.local`, set `global.clusterDomain`. The chart builds the URLs of the controller and the built-in `kagent-tool-server` MCP server from this domain, so agents cannot reach either service when the value is wrong. `kagent install` does not detect the domain.

1.  Save a Helm values file.

    ```bash
    cat > kagent-values.yaml <<EOF
    global:
      clusterDomain: corp.example
    EOF
    ```
2.  Save a CLI configuration file.

    | Field                                                  | Description                                                                                                                                                                                                                                                                                                                                                |
    | ------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `install.kagent.valuesFiles`                           | The Helm values files that the installer passes to the kagent chart, in order. The last file wins.                                                                                                                                                                                                                                                         |
    | `install.substrate.valuesFiles`                        | Optional. The Helm values files that the installer passes to the Agent Substrate chart, in order. The last file wins.                                                                                                                                                                                                                                      |
    | `install.kagent.values` and `install.substrate.values` | Optional. Helm values written inline in the configuration file. Inline values override the values from `valuesFiles`, and the values that the installer sets override both.                                                                                                                                                                                |
    | `install.defaultModelProvider`                         | Optional. The provider to install with when you omit `--provider`. Defaults to `OpenAI`.                                                                                                                                                                                                                                                                   |
    | `install.bundledPostgresImage`                         | Optional. The image of the development PostgreSQL database that the installer deploys, for both the database container and its TLS reloader. Defaults to `postgres:18-alpine`, pinned by digest. To pull the image from a mirror, such as in an air-gapped cluster, set the full image reference, such as `mirror.example.com/library/postgres:18-alpine`. |
3.  Install kagent with the configuration file.

    ```bash
    kagent --config kagent-config.yaml install
    ```

#### What the CLI installs

`kagent install` installs the CRDs, Agent Substrate into `ate-system`, the Agent Substrate PodCertificate controller, and kagent into the `kagent` namespace, in the correct order. It also sets up the following.

* A development PostgreSQL database, `kagent-postgresql` in the kagent namespace. kagent and Agent Substrate connect to it with Pod Certificates. The database runs the stock `postgres` image, which does not include the `pgvector` extension that [long-term memory](../features/agents/agent-memory.md) needs. For production database requirements, see [Operational considerations](../operations/run-and-maintain/operational-considerations.md#choose-a-database).
* The `kagent-default` WorkerPool, and the `kagent-default`, `codex-default`, and `claude-default` Harnesses that run on it. An Agent in the kagent namespace can set `spec.harnessRef` to one of these Harnesses without you writing your own. `spec.harnessRef` is namespace-local, so an Agent in another namespace needs its own Harness.
* The `platform-agent` example Agent, its specialist AgentTemplates, and the built-in skills that the UI offers from the packaged `kagent-tools` image.
* gRPC server reflection on the controller, so that guides that use `grpcurl` can discover the controller API.

To check each component, see [Verify the installation](advanced-install.md#verify-the-installation).

### Install with Helm

Install the CRDs, the identity material, the database, Agent Substrate, and kagent. Follow these sections in that order, because each section creates objects that a later section needs. Note that as opposed to a CLI installation, a Helm installation connects to a PostgreSQL database that you provide. The charts do not deploy a database.

1. Install the following CLI tools. The Helm installation does not need the kagent CLI.
   * <a href="https://helm.sh/docs/intro/install/" target="_blank">`helm`</a>, the Kubernetes package manager. Use Helm 3.
   * <a href="https://kubernetes.io/docs/tasks/tools/#kubectl" target="_blank">`kubectl`</a>, the Kubernetes command line tool.
   * <a href="https://jqlang.org/download/" target="_blank">`jq`</a>, to read the cluster’s token issuer and the root certificate out of the generated certificate authority (CA) pool.
   * <a href="https://www.openssl.org/" target="_blank">`openssl`</a>, to convert the root certificate to Privacy Enhanced Mail (PEM) format.
   * <a href="https://www.postgresql.org/download/" target="_blank">`psql`</a> version 15 or later, to run the database setup scripts.
   *   <a href="https://github.com/kagent-dev/substrate/releases" target="_blank">`kubectl-ate`</a>, the Agent Substrate command line tool, published as a `kubectl` plugin with each Agent Substrate release.

       ```bash
       curl -fsSL -o kubectl-ate \
         "https://github.com/kagent-dev/substrate/releases/download/v1.1.0/kubectl-ate-$(uname -s | tr '[:upper:]' '[:lower:]')-$(uname -m | sed 's/x86_64/amd64/; s/aarch64/arm64/')"
       chmod +x kubectl-ate
       sudo mv kubectl-ate /usr/local/bin/
       kubectl ate --help
       ```
2.  Prepare a PostgreSQL instance at version 15 or later, and create an empty database for kagent, such as `kagent`. kagent and Agent Substrate share the database, each in its own schema. The instance must accept connections from pods in the `kagent` and `ate-system` namespaces. Save the connection string of a database administrator.

    ```bash
    export ADMIN_CONNECTION_STRING="postgresql://<admin-user>:<admin-password>@<host>:5432/kagent?sslmode=verify-full"
    ```

#### Install the CRDs

The kagent and Agent Substrate custom resource definitions (CRDs) install from their own Helm releases, separate from the charts that run the controllers.

1.  Install the kagent CRDs.

    ```bash
    helm upgrade --install kagent-crds \
      oci://ghcr.io/kagent-dev/kagent/helm/kagent-crds \
      --version 1.1.0 \
      --namespace kagent --create-namespace --wait
    ```
2.  Install the Agent Substrate CRDs.

    ```bash
    helm upgrade --install substrate-crds \
      oci://ghcr.io/kagent-dev/substrate/helm/substrate-crds \
      --version 1.1.0 \
      --namespace ate-system --create-namespace --wait
    ```

#### Set up certificates and identity

Agent Substrate authenticates its components with mutual Transport Layer Security (mTLS). You create the CA and JSON Web Token (JWT) pools that sign and verify those identities, and then install the controller that issues certificates from them. No Helm chart creates the pools. The `kubectl-ate` plugin writes each pool to a Kubernetes Secret, and the components that mount those Secrets stay in `ContainerCreating` until the pools exist.

1. Create the CA and JWT pools. Each command writes one pool Secret that Agent Substrate reads when it signs or verifies an identity. `make-ca-pool` and `make-jwt-pool` fail when the pool Secret already exists. To rotate a pool, delete its Secret and run the command again.
   1.  Create the namespace that holds the signer pools, then the CA pools that sign service DNS certificates, database login certificates, and pod identity certificates.

       ```bash
       kubectl create namespace podcertificate-controller-system --dry-run=client -o yaml | kubectl apply -f -
       for pool in service-dns-ca-pool postgres-ca-pool pod-identity-ca-pool; do
         kubectl ate admin make-ca-pool --ca-id=1 --key-type=ED25519 \
           --name=${pool} --secret-namespace=podcertificate-controller-system
       done
       ```
   2.  Create the actor identity pools that Agent Substrate uses to issue and verify actor credentials.

       ```bash
       kubectl ate admin make-jwt-pool --key-id=1 \
         --name=actor-id-jwt-pool --secret-namespace=ate-system
       kubectl ate admin make-ca-pool --ca-id=1 --key-type=ED25519 \
         --name=actor-id-ca-pool --secret-namespace=ate-system
       ```
   3.  Create the egress CA pool. Agent Substrate terminates outbound TLS at its egress gateway to inject model provider and Model Context Protocol (MCP) credentials. Without this pool, every outbound HTTPS call from an agent fails.

       ```bash
       kubectl ate admin make-ca-pool --ca-id=1 --key-type=ECDSAP256 \
         --name=egress-mitm-ca-pool --secret-namespace=ate-system
       ```
2. Configure the authentication that the Agent Substrate API server performs. The `kubernetes` provider accepts Kubernetes ServiceAccount tokens that are issued for the Agent Substrate API server audience.
   1.  Extract the actor identity root certificate, and store it in the Secret that the Agent Substrate API server reads.

       ```bash
       actor_id_ca_root="$(kubectl get secret actor-id-ca-pool -n ate-system \
         -o jsonpath='{.data.pool}' | base64 --decode \
         | jq -r '.CAs[0].RootCertificateDER' | base64 --decode \
         | openssl x509 -inform der -outform pem)"

       kubectl create secret generic actor-id-ca-certs -n ate-system \
         --from-literal=ca.crt="${actor_id_ca_root}"
       ```
   2.  Determine whether the issuer for the cluster is an internal or external issuer. Kubernetes distributions advertise different issuers, and the `ate-api-authentication` ConfigMap takes a different form for each kind of issuer. An issuer that does not match the cluster’s own is accepted when you create the ConfigMap, and later surfaces as `token issuer ... not trusted` on every `kubectl ate` call.

       ```bash
       k8s_issuer="$(kubectl get --raw /.well-known/openid-configuration | jq -r .issuer)"
       echo "${k8s_issuer}"
       ```

       * An in-cluster issuer, such as `https://kubernetes.default.svc.cluster.local` on a kind cluster, does not publish a discovery document that a public client can reach.
       * An external issuer, such as the `https://container.googleapis.com/...` issuer that a GKE cluster advertises, is reachable on the public internet.
   3. Create the authentication configuration for your issuer.
      *   For an in-cluster issuer, `certificateAuthorityFile` and `discoveryTokenFile` configure the API server to use its own projected ServiceAccount certificate authority and token.

          ```bash
          kubectl create configmap ate-api-authentication -n ate-system \
            --from-literal=authentication.yaml="jwtProviders:
          - name: kubernetes
            issuer: ${k8s_issuer}
            audiences: [api.ate-system.svc]
            certificateAuthorityFile: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
            discoveryTokenFile: /var/run/secrets/kubernetes.io/serviceaccount/token
          "
          ```
      *   For an external issuer, omit both lines. `certificateAuthorityFile` replaces the client’s root certificate authorities with the cluster’s own, so the TLS handshake with an external issuer fails when the field is set.

          ```bash
          kubectl create configmap ate-api-authentication -n ate-system \
            --from-literal=authentication.yaml="jwtProviders:
          - name: kubernetes
            issuer: ${k8s_issuer}
            audiences: [api.ate-system.svc]
          "
          ```
3.  Install the Agent Substrate PodCertificate controller, which signs the certificates that components present to each other.

    ```bash
    helm upgrade --install substrate-podcert \
      oci://ghcr.io/kagent-dev/substrate/helm/substrate-podcert \
      --version 1.1.0 \
      --namespace podcertificate-controller-system --create-namespace \
      --wait --timeout 5m
    ```

#### Prepare the PostgreSQL database

kagent and Agent Substrate each connect with an owner login, which applies migrations, and a read/write login, which serves runtime queries. Each project ships a `psql` script that creates its roles, logins, and schema. Each script reads the passwords from environment variables and must run in one transaction.

1.  Create the kagent roles and the `kagent` schema.

    ```bash
    curl -sSLo kagent-setup.sql https://raw.githubusercontent.com/kagent-dev/kagent/refs/tags/v1.1.0/go/core/pkg/postgressetup/setup.sql
    export KAGENT_OWNER_PASSWORD=<kagent-owner-password> KAGENT_READWRITE_PASSWORD=<kagent-readwrite-password>
    psql "$ADMIN_CONNECTION_STRING" --no-psqlrc --set=ON_ERROR_STOP=1 --single-transaction \
      --set=kagent_schema=kagent \
      --set=kagent_owner_role=kagent_owner \
      --set=kagent_owner_user=kagent_owner_user \
      --set=kagent_readwrite_role=kagent_readwrite \
      --set=kagent_readwrite_user=kagent_readwrite_user \
      --command='\getenv kagent_owner_password KAGENT_OWNER_PASSWORD' \
      --command='\getenv kagent_readwrite_password KAGENT_READWRITE_PASSWORD' \
      --file=kagent-setup.sql
    ```
2.  Create the Agent Substrate roles and the `substrate` schema in the same database.

    ```bash
    curl -sSLo substrate-setup.sql https://raw.githubusercontent.com/kagent-dev/substrate/refs/tags/v1.1.0/pkg/postgressetup/setup.sql
    export SUBSTRATE_OWNER_PASSWORD=<substrate-owner-password> SUBSTRATE_READWRITE_PASSWORD=<substrate-readwrite-password>
    psql "$ADMIN_CONNECTION_STRING" --no-psqlrc --set=ON_ERROR_STOP=1 --single-transaction \
      --set=substrate_schema=substrate \
      --set=substrate_owner_role=substrate_owner \
      --set=substrate_owner_user=substrate_owner_user \
      --set=substrate_readwrite_role=substrate_readwrite \
      --set=substrate_readwrite_user=substrate_readwrite_user \
      --command='\getenv substrate_owner_password SUBSTRATE_OWNER_PASSWORD' \
      --command='\getenv substrate_readwrite_password SUBSTRATE_READWRITE_PASSWORD' \
      --file=substrate-setup.sql
    ```
3.  Store the connection string of each login in a Secret. Both charts read these Secret names and keys, and the role and schema names that the setup scripts create, by default, so the releases do not need database values. Leave role settings out of the connection strings, because each component assumes its role after it connects.

    ```bash
    kubectl create secret generic kagent-postgres-owner -n kagent \
      --from-literal=ownerConnectionString="postgresql://kagent_owner_user:${KAGENT_OWNER_PASSWORD}@<host>:5432/kagent?sslmode=verify-full"
    kubectl create secret generic kagent-postgres-readwrite -n kagent \
      --from-literal=readWriteConnectionString="postgresql://kagent_readwrite_user:${KAGENT_READWRITE_PASSWORD}@<host>:5432/kagent?sslmode=verify-full"
    kubectl create secret generic substrate-postgres-owner -n ate-system \
      --from-literal=ownerConnectionString="postgresql://substrate_owner_user:${SUBSTRATE_OWNER_PASSWORD}@<host>:5432/kagent?sslmode=verify-full"
    kubectl create secret generic substrate-postgres-readwrite -n ate-system \
      --from-literal=readWriteConnectionString="postgresql://substrate_readwrite_user:${SUBSTRATE_READWRITE_PASSWORD}@<host>:5432/kagent?sslmode=verify-full"
    ```

    The `sslmode=verify-full` setting makes each component verify the server certificate of the database against a root certificate. How you provide that root certificate depends on the certificate authority (CA) that signed the server certificate.

    * For a publicly trusted CA, add `sslrootcert=system` to each connection string. Each component then verifies the server certificate against the root certificates in its container image.
    * For a private CA, such as the Amazon RDS CA, kagent reads the CA certificate from a file that you mount on the controller. Agent Substrate cannot mount a CA file in this release, so the Agent Substrate connection strings cannot verify a server certificate that a private CA signed.
      1.  Store the CA certificate in a Secret.

          ```bash
          kubectl create secret generic kagent-postgres-ca -n kagent \
            --from-file=ca.crt=<path-to-ca-certificate>
          ```
      2. Add `sslrootcert=/run/postgres-ca/ca.crt` to both kagent connection strings.
      3.  When you [install kagent](advanced-install.md#install-kagent-helm), add the following values to the command. The values mount the `kagent-postgres-ca` Secret on the controller as a read-only volume at `/run/postgres-ca`. The `sslrootcert` setting in the kagent connection strings reads the CA certificate from that path.

          ```yaml
          controller:
            volumes:
              - name: postgres-ca
                secret:
                  secretName: kagent-postgres-ca
            volumeMounts:
              - name: postgres-ca
                mountPath: /run/postgres-ca
                readOnly: true
          ```

    For the other database settings, such as the connection pool and the `pgvector` extension that [long-term memory](../features/agents/agent-memory.md) needs, see [Use an external PostgreSQL instance](../operations/run-and-maintain/operational-considerations.md#use-an-external-postgresql-instance).

#### Install Agent Substrate

Agent Substrate installs as two releases in the `ate-system` namespace. The `substrate-atelet` release runs `atelet`, the node agent that starts the Workers on each node. The `substrate` release runs the control plane and the rest of the data plane. The releases must be named `substrate-atelet` and `substrate`.

1. Save the object store values for `atelet`. The `substrate-atelet` release cannot read the settings of the bundled object store from the `substrate` release, so you set them.
   1.  Create a Secret with the default `rustfs.accessKey` and `rustfs.secretKey` values of the `substrate` chart.

       ```bash
       kubectl create secret generic kagent-rustfs-credentials -n ate-system \
         --from-literal=AWS_ACCESS_KEY_ID=rustfsadmin \
         --from-literal=AWS_SECRET_ACCESS_KEY=rustfsadmin
       ```
   2.  Save the values that point `atelet` to the bundled object store and the Secret. To use your own bucket instead, see [Move snapshots to an external bucket](../operations/run-and-maintain/tune-agent-substrate.md#move-snapshots-to-an-external-bucket).

       ```bash
       cat > substrate-atelet-values.yaml <<EOF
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
       ```
2.  Install `atelet`, and wait for the rollout to finish. The `preview` value must match the `preview` value of the `substrate` release. Do not continue until the output reports that the `atelet` DaemonSet rolled out.

    ```bash
    helm upgrade --install substrate-atelet \
      oci://ghcr.io/kagent-dev/substrate/helm/substrate-atelet \
      --version 1.1.0 \
      --namespace ate-system \
      --wait --timeout 10m \
      -f substrate-atelet-values.yaml
    kubectl rollout status daemonset/atelet -n ate-system --timeout=5m
    ```

    Example output:

    ```console
    daemon set "atelet" successfully rolled out
    ```
3.  Install the Agent Substrate control plane and data plane. The command sets the following values.

    * `atelet.enabled: false` leaves `atelet` out of the `substrate` release, because the `substrate-atelet` release runs it.
    * `preview` turns on the Agent Substrate feature gates that kagent needs. `PerTemplateSnapshotLocation` makes Agent Substrate store the snapshots of each agent at the location that its Harness names. `GoldenEgressPolicy` lets kagent give the Actor that builds an agent’s golden snapshot its own egress policy, so that the Actor can fetch its configuration from the kagent API.
    * `ateApi.authorization.bootstrapOwners` grants owner access to the Agent Substrate API to the kagent controller and to the `ate-client` ServiceAccount. The API server authorizes every call, and without the controller entry every Agent reports `RuntimePreparationFailed (PermissionDenied)`.
    * `atenetRouter.ingressAllowedSPIFFEIDs` lets the kagent controller send traffic to agents through the Agent Substrate router.
    * `credentialProvider.namespacePolicies` lets the `kagent` atespace read Secrets in the `kagent` namespace, where the agents and the Secrets that they read both live. The provider denies every request until a policy allows it.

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
4.  Verify that Agent Substrate is running.

    ```bash
    kubectl get pods -n ate-system
    ```

    In the output, verify that every pod reports `Running`. The `rustfs-bucket-init` pod belongs to a Job and reports `Completed`.

    ```console
    NAME                                       READY   STATUS      RESTARTS   AGE
    ate-api-server-d8c6d5b57-lzcbg             2/2     Running     0          74s
    ate-api-server-d8c6d5b57-twzg8             2/2     Running     0          74s
    ate-controller-64ff6c8445-mjz5x            1/1     Running     0          75s
    ate-idp-server-66fbf4d6c5-9hgmj            1/1     Running     0          75s
    ate-idp-server-66fbf4d6c5-vhrjl            1/1     Running     0          75s
    atelet-m6pkj                               2/2     Running     0          75s
    atenet-egress-787d98dc77-s92ws             1/1     Running     0          74s
    atenet-router-556c5ff957-9f4jt             1/1     Running     0          75s
    k8s-credential-provider-5c8b8fb5b6-5gb6f   1/1     Running     0          75s
    rustfs-545745bdf6-kc8g6                    1/1     Running     0          75s
    rustfs-bucket-init-v6sf4                   0/1     Completed   0          75s
    ```

#### Install kagent with Helm

Install the kagent control plane into the `kagent` namespace. The controller applies its database migrations when it starts.

1.  Store your model provider API key in the Secret that the chart reads by default. You create this Secret, so Helm does not own it, and you rotate the key by updating the Secret. For other providers, see [Configure model providers](configure-model-providers/).

    ```bash
    export OPENAI_API_KEY="your-api-key-here"
    kubectl create secret generic kagent-openai -n kagent \
      --from-literal=OPENAI_API_KEY="${OPENAI_API_KEY}"
    ```
2.  Label the `kagent` namespace so that the kagent controller can reach the Agent Substrate API server. Agent Substrate installs NetworkPolicies that deny ingress to the `ate-system` namespace by default. The policy of the API server admits only the namespaces that carry the `ate.dev/api-access=true` label. Without the label, the controller fails to connect at startup with `context deadline exceeded`.

    ```bash
    kubectl label namespace kagent ate.dev/api-access=true
    ```
3.  Install kagent. The command sets the following values.

    * `controller.substrateClientCertificate.enabled` mounts the certificates that the controller presents to the Agent Substrate API server, and the trust bundle that verifies the server.
    * `substrateWorkerPool` creates the `kagent-default` WorkerPool. `workerImage` tags the Worker image with the Agent Substrate version, because the Agent Substrate controller starts each Worker with the flags of its own version.
    * `harnesses.enabled` creates the `kagent-default`, `codex-default`, and `claude-default` Harnesses on that WorkerPool, which `kagent install` also creates. The chart leaves them off by default. Each Harness stores its snapshots at `harnesses.snapshotLocation`, which defaults to `s3://ate-snapshots/kagent/` in the bundled object store of Agent Substrate. To skip one runtime, set `harnesses.kagent.enabled`, `harnesses.codex.enabled`, or `harnesses.claude.enabled` to `false`.
    * `examples.enabled` creates the `platform-agent` example Agent and makes the built-in skills available in the UI. The example Agent also requires `harnesses.enabled`, `harnesses.kagent.enabled`, and `kagent-tools.enabled` to be set to `true`. The Prometheus skill and its specialist AgentTemplate appear only when `kagent-tools.tools.prometheus.url` is set to a URL that starts with `http://` or `https://`.
    * `config.server.grpcReflection` enables gRPC server reflection, so that guides that use `grpcurl` can discover the controller API.

    If your cluster uses a DNS domain other than `cluster.local`, also set `global.clusterDomain`. The chart builds the URLs of the controller and the built-in `kagent-tool-server` MCP server from this domain, so agents cannot reach either service when the value is wrong.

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
    examples:
      enabled: true
    EOF
    ```
4.  Wait for the controller to roll out.

    ```bash
    kubectl rollout status deployment/kagent-controller -n kagent --timeout=300s
    ```

    Example output:

    ```console
    deployment "kagent-controller" successfully rolled out
    ```

### Verify the installation

Before you create an agent, confirm that kagent and Agent Substrate are running, and find the address that clients use to reach the kagent API.

1.  Confirm that the kagent pods are running.

    ```bash
    kubectl get pods -n kagent
    ```

    In the output, verify that every pod reports `Running`. A Helm installation uses your own database, so it does not list the `kagent-postgresql` pod.

    Example output for a CLI installation:

    ```console
    NAME                                              READY   STATUS    RESTARTS   AGE
    kagent-controller-56c67b6cd7-hqj5z                1/1     Running   3          2m
    kagent-default-774d4496bd-sfx4b                   1/1     Running   0          2m
    kagent-postgresql-856b475f59-n258n                2/2     Running   0          2m
    kagent-tools-54959b659c-lfkrz                     1/1     Running   0          2m
    kagent-ui-5fdb6fd85c-vzb2z                        1/1     Running   0          2m
    ```
2.  Confirm that the WorkerPool reports a ready replica.

    ```bash
    kubectl get workerpools -n kagent
    ```

    Example output:

    ```console
    NAME             DESIRED   REPLICAS   READY   SANDBOXCONFIG    RESOLVED   AGE
    kagent-default   1         1          1       gvisor-default   True       2m
    ```
3.  Confirm that the default Harnesses exist. The output lists `kagent-default`, `codex-default`, and `claude-default`.

    ```bash
    kubectl get harnesses -n kagent
    ```
4. Get the address to reach the kagent gRPC API, which serves Agent, AgentTemplate, Session, and conversation calls. The guide to [create your first agent](../tutorials/build-and-configure/your-first-agent.md) assumes port-forwarding.
5.  Optional: Open the kagent UI. The UI is a separate `kagent-ui` service, so it needs its own port-forward in a second terminal. The UI is then available at <a href="http://localhost:8082/" target="_blank">http://localhost:8082</a>. For the `kagent dashboard` shortcut and a tour of the UI, see [Launch the UI](../features/ui/launch-the-ui.md).

    ```bash
    kubectl port-forward -n kagent svc/kagent-ui 8082:8080
    ```

    To serve the UI behind a reverse proxy under a prefix such as `/ui` (configurable with `ui.basePath`), see [Serve the UI under a sub-path](../features/ui/serve-the-ui-under-a-sub-path.md).

### Next steps

<table data-column-title-hidden data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Build your first agent</strong></td><td>Create your first agent in the kagent UI or as YAML.</td><td><a href="../../get-started/build-your-first-agent.md">build-your-first-agent.md</a></td></tr><tr><td><strong>Configure model providers</strong></td><td>Point kagent at OpenAI, Anthropic, Gemini, or a provider of your own.</td><td><a href="configure-model-providers/">configure-model-providers</a></td></tr><tr><td><strong>Operational considerations</strong></td><td>Replace the evaluation defaults for the database, controller replicas, and Worker node pools.</td><td><a href="../operations/run-and-maintain/operational-considerations.md">operational-considerations.md</a></td></tr><tr><td><strong>Rotate the model provider API key</strong></td><td>Change the API key in the kagent-openai Secret without breaking running agents.</td><td><a href="../operations/run-and-maintain/operational-considerations.md#rotate-the-model-provider-api-key">#rotate-the-model-provider-api-key</a></td></tr><tr><td><strong>Run agents in multiple namespaces</strong></td><td>Prepare more namespaces to run agents, and restrict the controller to the namespaces that you choose.</td><td><a href="../operations/run-and-maintain/run-agents-in-multiple-namespaces.md">run-agents-in-multiple-namespaces.md</a></td></tr><tr><td><strong>Export the installation to Helm</strong></td><td>Write the Helm commands and values that kagent install applies, and manage the installation with Helm.</td><td><a href="../operations/run-and-maintain/export-a-cli-installation-to-helm.md">export-a-cli-installation-to-helm.md</a></td></tr></tbody></table>

[Install](install-with-helm.md)[Configure models](configure-model-providers/)
