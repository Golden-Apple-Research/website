# Install Coder via Docker

<details>

<summary>On this page</summary>



</details>

You can install and run Coder using the official Docker images published on <a href="https://github.com/coder/coder/pkgs/container/coder" target="_blank">GitHub Container Registry</a>.

## Requirements <a href="#requirements" id="requirements"></a>

* Docker. See the <a href="https://docs.docker.com/install/" target="_blank">official installation documentation</a>.
* A Linux host.
* 2 CPU cores and 4 GB memory free on your machine.

{% hint style="warning" %}
This guide is for **Linux** hosts only. The `getent` and `--group-add` Docker socket patterns used below are Linux-specific and do not translate cleanly to macOS Docker runtimes. For macOS, install Coder using the <a href="https://coder.com/downloads" target="_blank">standalone binary</a> instead.
{% endhint %}

{% tabs %}
{% tab title="Install Coder via docker compose" %}
Coder publishes a <a href="https://github.com/coder/coder/blob/release/2.40/compose.yaml" target="_blank">docker compose example</a> which includes a PostgreSQL container and volume.

1. Make sure you have <a href="https://docs.docker.com/compose/install/" target="_blank">Docker Compose</a> installed.
2. Download the <a href="https://github.com/coder/coder/blob/release/2.40/compose.yaml" target="_blank">`docker-compose.yaml`</a> file.
3.  Update `group_add:` in `docker-compose.yaml` with the `gid` of `docker` group.

    You can get the `docker` group `gid` by running the below command:

    ```
    getent group docker | cut -d: -f3
    ```
4. Start Coder with `docker compose up`
5. Visit the web UI via the configured url.
6. Follow the on-screen instructions log in and create your first template and workspace

Coder configuration is defined via environment variables. Learn more about Coder's [configuration options](../../administration/configure-control-plane-access/).
{% endtab %}

{% tab title="Install Coder via docker run" %}
## Built-in database (quick) <a href="#built-in-database-quick" id="built-in-database-quick"></a>

For proof-of-concept deployments, you can run a complete Coder instance with the following command.

```
export CODER_DATA=$HOME/.config/coderv2-docker
export DOCKER_GROUP=$(getent group docker | cut -d: -f3)
mkdir -p $CODER_DATA
docker run --rm -it \
  -v $CODER_DATA:/home/coder/.config \
  -v /var/run/docker.sock:/var/run/docker.sock \
  --group-add $DOCKER_GROUP \
  ghcr.io/coder/coder:latest
```

## External database (recommended) <a href="#external-database-recommended" id="external-database-recommended"></a>

For production deployments, we recommend using an external PostgreSQL database (version 13 or higher). Set `CODER_ACCESS_URL` to the external URL that users and workspaces will use to connect to Coder.

```
export DOCKER_GROUP=$(getent group docker | cut -d: -f3)
docker run --rm -it \
  -e CODER_ACCESS_URL="https://coder.example.com" \
  -e CODER_PG_CONNECTION_URL="postgresql://username:password@database/coder" \
  -v /var/run/docker.sock:/var/run/docker.sock \
  --group-add $DOCKER_GROUP \
  ghcr.io/coder/coder:latest
```
{% endtab %}
{% endtabs %}

## Install the preview release <a href="#install-the-preview-release" id="install-the-preview-release"></a>

{% hint style="success" %}
We do not recommend using preview releases in production environments.
{% endhint %}

You can install and test a <a href="https://github.com/coder/coder/pkgs/container/coder-preview" target="_blank">preview release of Coder</a> by using the `coder-preview:latest` image tag. This image is automatically updated with the latest changes from the `main` branch.

Replace `ghcr.io/coder/coder:latest` in the `docker run` command in the [steps above](install-coder-via-docker.md#install-coder-via-docker-run) with `ghcr.io/coder/coder-preview:latest`.

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

### Cannot connect to the Docker daemon <a href="#cannot-connect-to-the-docker-daemon" id="cannot-connect-to-the-docker-daemon"></a>

If you see an error like:

```
Error: Error pinging Docker server: Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?
```

Docker is not installed or not running on the host. Install Docker and start the daemon before creating a workspace from a Docker-based template. Refer to the [Troubleshooting section of the get started guide](../../quickstart/#cannot-connect-to-the-docker-daemon) for platform-specific steps.

If Docker is installed and running but Coder still cannot connect, the daemon might expose its socket at a path other than `/var/run/docker.sock`. This can happen on any operating system when Docker runs through a tool that uses a per-user socket, such as rootless Docker on Linux, or Colima, Podman, or Rancher Desktop on macOS. Point Coder at the right socket with `DOCKER_HOST`.

Find the socket path first. For example, run `colima status` for Colima, or `docker context inspect` to read the endpoint of the active Docker context. Default socket paths vary by tool, so consult your tool's documentation and treat the following as examples only:

```
# rootless Docker (Linux)
export DOCKER_HOST="unix://${XDG_RUNTIME_DIR}/docker.sock"

# Colima (macOS)
export DOCKER_HOST="unix://${HOME}/.colima/default/docker.sock"
```

To persist the setting, add the `export` line to your shell's startup file, such as `~/.bashrc`, `~/.zshrc`, or `~/.config/fish/config.fish`. Then restart the control plane.

### Docker-based workspace is stuck in "Connecting..." <a href="#docker-based-workspace-is-stuck-in-connecting" id="docker-based-workspace-is-stuck-in-connecting"></a>

Make sure you have an externally-reachable `CODER_ACCESS_URL` set. See [troubleshooting templates](../../templates/troubleshoot-templates.md) for more steps.

### Permission denied while trying to connect to the Docker daemon socket <a href="#permission-denied-while-trying-to-connect-to-the-docker-daemon-socket" id="permission-denied-while-trying-to-connect-to-the-docker-daemon-socket"></a>

See Docker's official documentation to <a href="https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user" target="_blank">Manage Docker as a non-root user</a>

### I cannot add Docker templates <a href="#i-cannot-add-docker-templates" id="i-cannot-add-docker-templates"></a>

Coder runs as a non-root user, we use `--group-add` to make sure Coder has permissions to manage Docker via `docker.sock`. If the host systems `/var/run/docker.sock` is not group writable or does not belong to the `docker` group, the above might not work as-is.

### I cannot add cloud-based templates <a href="#i-cannot-add-cloud-based-templates" id="i-cannot-add-cloud-based-templates"></a>

In order to use cloud-based templates (for example, Kubernetes, AWS), you must have an external URL that users and workspaces will use to connect to Coder. For proof-of-concept deployments, you can use [Coder's tunnel](../../administration/configure-control-plane-access/#tunnel). For production deployments, we recommend setting an [access URL](../../administration/configure-control-plane-access/#access-url)

## Next steps <a href="#next-steps" id="next-steps"></a>

* [Create your first template](../../templates/write-a-template-from-scratch.md)
* [Control plane configuration](../../administration/configure-control-plane-access/)

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/server/docker.md" target="_blank">Edit on GitHub</a>
