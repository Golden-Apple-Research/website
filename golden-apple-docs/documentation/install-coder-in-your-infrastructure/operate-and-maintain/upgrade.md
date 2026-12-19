# Upgrade

<details open>

<summary>On this page</summary>



</details>

This article describes how to upgrade your Coder deployment.

{% hint style="warning" %}
Prior to upgrading a production Coder deployment, take a database snapshot since Coder does not support rollbacks.
{% endhint %}

For upgrade recommendations and troubleshooting, see [Upgrading Best Practices](/broken/pages/b7ef484df3e751e5a1ea937ffbe6985631c914c9).

## Reinstall Coder to upgrade <a href="#reinstall-coder-to-upgrade" id="reinstall-coder-to-upgrade"></a>

To upgrade your Coder deployment, reinstall Coder using your original method of [install](../).

### Coder install script <a href="#coder-install-script" id="coder-install-script"></a>

1.  If you installed Coder using the `install.sh` script, re-run the below command on the host:

    ```
    curl -fsSL https://coder.com/install.sh | sh
    ```
2.  If you're running Coder as a system service, you can restart it with `systemctl`:

    ```
    systemctl daemon-reload
    systemctl restart coder
    ```

{% hint style="info" %}
In Coder v2.34.0 and later, an option set to an empty value in `/etc/coder.d/coder.env` no longer keeps its default. The deb, RPM, and apk packages for Coder v2.39 and earlier shipped a `CODER_HTTP_ADDRESS=` line with no value, and an upgrade keeps your existing file. If the service fails to start with `TLS is disabled. Enable with --tls-enable or specify a HTTP address`, add a `#` at the start of that line, and then restart the service.
{% endhint %}

### Other upgrade methods <a href="#other-upgrade-methods" id="other-upgrade-methods"></a>

{% tabs %}
{% tab title="docker-compose" %}
If you installed using `docker-compose`, run the below command to upgrade the Coder container:

```
docker-compose pull coder && docker-compose up -d coder
```
{% endtab %}

{% tab title="Kubernetes" %}
See [Upgrade Coder via Helm](../install-the-control-plane/install-coder-on-kubernetes/#upgrade-coder-via-helm).
{% endtab %}

{% tab title="Coder AMI on AWS" %}
1.  Run the Coder installation script on the host:

    ```
    curl -fsSL https://coder.com/install.sh | sh
    ```

    The script will unpack the new `coder` binary version over the one currently installed.
2.  Restart the Coder system process with `systemctl`:

    ```
    systemctl daemon-reload
    systemctl restart coder
    ```
{% endtab %}

{% tab title="Windows" %}
Download the latest Windows installer or binary from the <a href="https://coder.com/downloads" target="_blank">Coder downloads page</a>, or upgrade from Winget.

```
winget install Coder.Coder
```
{% endtab %}
{% endtabs %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/operate/upgrade.md" target="_blank">Edit on GitHub</a>
