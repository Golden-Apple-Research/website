# Deploy Coder on Rancher

<details open>

<summary>On this page</summary>



</details>

You can deploy Coder on Rancher as a <a href="https://ranchermanager.docs.rancher.com/getting-started/quick-start-guides/deploy-workloads/workload-ingress" target="_blank">Workload</a>.

## Requirements <a href="#requirements" id="requirements"></a>

* <a href="https://ranchermanager.docs.rancher.com/getting-started/installation-and-upgrade/install-upgrade-on-a-kubernetes-cluster" target="_blank">SUSE Rancher Manager</a> running Kubernetes (K8s) 1.19+ with <a href="https://documentation.suse.com/cloudnative/rancher-manager/latest/en/integrations/kubernetes-distributions.html" target="_blank">SUSE Rancher Prime distribution</a> (Rancher Manager 2.10+)
* Helm 3.5+ installed
* Workload Kubernetes cluster for Coder

## Overview <a href="#overview" id="overview"></a>

Installing Coder on Rancher involves four key steps:

1. Create a namespace for Coder
2. Set up PostgreSQL
3. Create a database connection secret
4. Install the Coder application via Rancher UI

## Create a namespace <a href="#create-a-namespace" id="create-a-namespace"></a>

Create a namespace for the Coder control plane. In this tutorial, we call it `coder`:

```
kubectl create namespace coder
```

## Set up PostgreSQL <a href="#set-up-postgresql" id="set-up-postgresql"></a>

Coder requires a PostgreSQL database to store deployment data. We recommend that you use a managed PostgreSQL service, but you can use an in-cluster PostgreSQL service for non-production deployments:

{% tabs %}
{% tab title="Managed PostgreSQL (Recommended)" %}
For production deployments, we recommend using a managed PostgreSQL service:

* <a href="https://cloud.google.com/sql/docs/postgres/" target="_blank">Google Cloud SQL</a>
* <a href="https://aws.amazon.com/rds/postgresql/" target="_blank">AWS Relational Database Service (RDS) for PostgreSQL</a>
* <a href="https://docs.microsoft.com/en-us/azure/postgresql/" target="_blank">Azure Database for PostgreSQL</a>
* <a href="https://www.digitalocean.com/products/managed-databases-postgresql" target="_blank">DigitalOcean Managed PostgreSQL</a>

Make sure that your PostgreSQL service:

* Is running and accessible from your cluster
* Is in the same network/project as your cluster
* Has proper credentials and a database created for Coder
{% endtab %}

{% tab title="In-Cluster PostgreSQL (Development/PoC)" %}
For proof-of-concept deployments, you can use Bitnami Helm chart to install PostgreSQL in your Kubernetes cluster:

```
helm repo add bitnami https://charts.bitnami.com/bitnami
helm install coder-db bitnami/postgresql \
    --set image.repository=bitnamilegacy/postgresql \
    --namespace coder \
    --set auth.username=coder \
    --set auth.password=coder \
    --set auth.database=coder \
    --set persistence.size=10Gi
```

After installation, the cluster-internal database URL will be:

```
postgres://coder:coder@coder-db-postgresql.coder.svc.cluster.local:5432/coder?sslmode=disable
```

For more advanced PostgreSQL management, consider using the <a href="https://github.com/zalando/postgres-operator" target="_blank">Postgres operator</a>.
{% endtab %}
{% endtabs %}

## Create the database connection secret <a href="#create-the-database-connection-secret" id="create-the-database-connection-secret"></a>

Create a Kubernetes secret with your PostgreSQL connection URL:

```
kubectl create secret generic coder-db-url -n coder \
  --from-literal=url="postgres://coder:coder@coder-db-postgresql.coder.svc.cluster.local:5432/coder?sslmode=disable"
```

{% hint style="warning" %}
If you're using a managed PostgreSQL service, replace the connection URL with your specific database credentials.
{% endhint %}

## Install Coder through the Rancher UI <a href="#install-coder-through-the-rancher-ui" id="install-coder-through-the-rancher-ui"></a>

<img src="https://coder.com/docs/images/install/coder-rancher.png" alt="Coder installed on Rancher" height="584" width="919">

1. In the Rancher Manager console, select your target Kubernetes cluster for Coder.
2. Navigate to **Apps** > **Charts**
3. From the dropdown menu, select **Partners** and search for `Coder`
4. Select **Coder**, then **Install**
5.  Select the `coder` namespace you created earlier and check **Customize Helm options before install**.

    Select **Next**
6.  On the configuration screen, select **Edit YAML** and enter your Coder configuration settings:

    ### Example values.yaml configuration
7.  Select a Coder version:

    * **Mainline**: `2.39.0`
    * **Stable**: `2.38.6`

    Learn more about release channels in the [Releases documentation](../../reference/releases.md).
8. Select **Next** when your configuration is complete.
9. On the **Supply additional deployment options** screen:
   1. Accept the default settings
   2. Select **Install**
10. A Helm install output shell will be displayed and indicates the installation status.

## Manage your Rancher Coder deployment <a href="#manage-your-rancher-coder-deployment" id="manage-your-rancher-coder-deployment"></a>

To update or manage your Coder deployment later:

1. Navigate to **Apps** > **Installed Apps** in the Rancher UI.
2. Find and select Coder.
3. Use the options in the **⋮** menu for upgrade, rollback, or other operations.

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Create your first template](../../templates/write-a-template-from-scratch.md)
* [Control plane configuration](../../administration/configure-control-plane-access/)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/server/rancher.md" target="_blank">Edit on GitHub</a>
