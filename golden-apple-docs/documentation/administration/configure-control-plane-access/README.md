# Configure control plane access

<details>

<summary>On this page</summary>



</details>

The control plane's primary configuration is done via environment variables. For a full list of the options, run `coder server --help` or see our [CLI documentation](../../reference/command-line/coder-server.md).

{% hint style="success" %}
Need to look up an exact environment variable, CLI flag, or YAML key for a setting? See the [configuration reference](configuration-reference.md) for a searchable list of every option.
{% endhint %}

## Access URL <a href="#access-url" id="access-url"></a>

`CODER_ACCESS_URL` is required if you are not using the tunnel. Set this to the external URL that users and workspaces use to connect to Coder (for example, <a href="https://coder.example.com/" target="_blank">https://coder.example.com</a>). This should not be localhost.

Access URL should be an external IP address or domain with DNS records pointing to Coder.

### Tunnel <a href="#tunnel" id="tunnel"></a>

If an access URL is not specified, Coder will create a publicly accessible URL to reverse proxy your deployment for simple setup.

## Address <a href="#address" id="address"></a>

You can change which port(s) Coder listens on.

```
# Listen on port 80
export CODER_HTTP_ADDRESS=0.0.0.0:80

# Enable TLS and listen on port 443)
export CODER_TLS_ENABLE=true
export CODER_TLS_ADDRESS=0.0.0.0:443

## Redirect from HTTP to HTTPS
export CODER_REDIRECT_TO_ACCESS_URL=true

# Start the control plane
coder server
```

## Wildcard access URL <a href="#wildcard-access-url" id="wildcard-access-url"></a>

{% hint style="success" %}
Learn more about the [importance and benefits of wildcard access URLs](/broken/pages/6da2d5d3c71e83f6effc81dd3d96b600bd395f21)
{% endhint %}

`CODER_WILDCARD_ACCESS_URL` is necessary for [port forwarding](/broken/pages/26ea2ca3e8ba850660bf221922657a340f1cd386#dashboard) via the dashboard or running [coder\_apps](../../templates/) on an absolute path. Set it to a wildcard hostname that resolves to Coder, such as `*.coder.example.com` or `*-coder.example.com`. The suffix form creates application hostnames such as `8080--main--myworkspace--john-coder.example.com`. It requires a DNS record and TLS certificate for `*.example.com`.

{% hint style="info" %}
We do not recommend using a top-level-domain for Coder wildcard access (for example `*.workspaces`), even on private networks with split-DNS. Some browsers consider these "public" domains and will refuse Coder's cookies, which are vital to the proper operation of this feature.
{% endhint %}

If you are providing TLS certificates directly to the control plane, either

1. Use a single certificate and key for both the root and wildcard domains.
2.  Configure multiple certificates and keys via <a href="https://github.com/coder/coder/blob/release/2.40/helm/coder/values.yaml" target="_blank">`coder.tls.secretNames`</a> in the Helm Chart, or [`--tls-cert-file`](../../reference/command-line/coder-server.md#--tls-cert-file) and [`--tls-key-file`](../../reference/command-line/coder-server.md#--tls-key-file) command line options.

    These options both take a comma separated list of files. List certificates and their respective keys in the same order.

After you enable the wildcard access URL, you should [disable path-based apps](/broken/pages/0d45ebe5fc6c5c08ac5c24a7a9eb8ba4edc80466#disable-path-based-apps) for security.

## TLS & Reverse Proxy <a href="#tls--reverse-proxy" id="tls--reverse-proxy"></a>

The control plane can directly use TLS certificates with `CODER_TLS_ENABLE` and accompanying configuration flags. However, Coder can also run behind a reverse-proxy to terminate TLS certificates from LetsEncrypt.

* [Apache](/broken/pages/f7e733ba7eba11df0a4b5720b89bca1f1c834e0c)
* [Caddy](/broken/pages/f0029e26c3a7b850dc9fa5297e24dabe1750c0da)
* [NGINX](/broken/pages/d86af6c71eeb453dfeb547d14f227a658e140e40)

### Kubernetes TLS configuration <a href="#kubernetes-tls-configuration" id="kubernetes-tls-configuration"></a>

Below are the steps to configure Coder to terminate TLS when running on Kubernetes. You must have the certificate `.key` and `.crt` files in your working directory prior to step 1.

1.  Create the TLS secret in your Kubernetes cluster

    ```
    kubectl create secret tls coder-tls -n <coder-namespace> --key="tls.key" --cert="tls.crt"
    ```

    You can use a single certificate for the both the access URL and wildcard access URL. The certificate Common Name (CN) must match the wildcard domain, such as `*.example.coder.com`.
2.  Reference the TLS secret in your Coder Helm chart values

    ```
    coder:
      tls:
        secretNames:
          - coder-tls

      # Alternatively, if you use an Ingress controller to terminate TLS,
      # set the following values:
      ingress:
        enable: true
        tls:
          enable: true
          secretName: coder-tls
          wildcardSecretName: coder-tls
    ```

## PostgreSQL Database <a href="#postgresql-database" id="postgresql-database"></a>

Coder uses a PostgreSQL database to store users, workspace metadata, and other deployment information. Use `CODER_PG_CONNECTION_URL` to set the database that Coder connects to. If unset, PostgreSQL binaries will be downloaded from Maven (<a href="https://repo1.maven.org/maven2" target="_blank">https://repo1.maven.org/maven2</a>) and store all data in the config root. The built-in database uses PostgreSQL 13. If its data directory exists but `PG_VERSION` is missing or does not identify version 13, Coder refuses to start and leaves the data unchanged.

{% hint style="info" %}
Postgres 13 is the minimum supported version.
{% endhint %}

If you are using the built-in PostgreSQL deployment and need to use `psql` (aka the PostgreSQL interactive terminal), output the connection URL with the following command:

```
$ coder server postgres-builtin-url
psql "postgres://coder@localhost:49627/coder?sslmode=disable&password=feU...yI1"
```

### Migrate from the built-in database to an external database <a href="#migrate-from-the-built-in-database-to-an-external-database" id="migrate-from-the-built-in-database-to-an-external-database"></a>

To migrate from the built-in database to an external database, follow these steps:

1. Stop your Coder deployment.
2. Run `coder server postgres-builtin-serve` in a background terminal.
3. Run `coder server postgres-builtin-url` and copy its output command.
4. Run `pg_dump <built-in-connection-string> > coder.sql` to dump the internal database to a file.
5. Restore that content to an external database with `psql <external-connection-string> < coder.sql`.
6. Start your Coder deployment with `CODER_PG_CONNECTION_URL=<external-connection-string>`.

## Configure Coder behind a proxy <a href="#configure-coder-behind-a-proxy" id="configure-coder-behind-a-proxy"></a>

To configure Coder behind a corporate proxy, set the environment variables `HTTP_PROXY` and `HTTPS_PROXY`. Be sure to restart the control plane. Lowercase values (for example, `http_proxy`) are also respected in this case.

## Continue your setup with external authentication <a href="#continue-your-setup-with-external-authentication" id="continue-your-setup-with-external-authentication"></a>

Coder supports external authentication via OAuth2.0. This allows enabling integrations with Git providers, such as GitHub, GitLab, and Bitbucket.

External authentication can also be used to integrate with external services like JFrog Artifactory and others.

Refer to the [external authentication](../external-authentication.md) section for more information.

## Up Next <a href="#up-next" id="up-next"></a>

* [Setup and manage templates](../../templates/)
* [Setup external provisioners](../../install-coder-in-your-infrastructure/operate-and-maintain/external-provisioners.md)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/setup/index.md" target="_blank">Edit on GitHub</a>
