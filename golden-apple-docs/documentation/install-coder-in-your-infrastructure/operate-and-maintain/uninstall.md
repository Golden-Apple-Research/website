# Uninstall

<details open>

<summary>On this page</summary>



</details>

This article walks you through how to uninstall Coder.

To uninstall Coder, delete the following directories.

## The Coder binary and CLI <a href="#the-coder-binary-and-cli" id="the-coder-binary-and-cli"></a>

{% tabs %}
{% tab title="Linux" %}
{% tabs %}
{% tab title="Debian, Ubuntu" %}
```
sudo apt remove coder
```
{% endtab %}

{% tab title="Fedora, CentOS, RHEL, SUSE" %}
```
sudo yum remove coder
```
{% endtab %}

{% tab title="Alpine" %}
```
sudo apk del coder
```
{% endtab %}
{% endtabs %}

If you installed Coder manually or used the install script on an unsupported operating system, you can remove the binary directly:

```
sudo rm /usr/local/bin/coder
```
{% endtab %}

{% tab title="macOS" %}
```
brew uninstall coder
```

If you installed Coder manually, you can remove the binary directly:

```
sudo rm /usr/local/bin/coder
```
{% endtab %}

{% tab title="Windows" %}
```
winget uninstall Coder.Coder
```
{% endtab %}
{% endtabs %}

## Coder as a system service configuration <a href="#coder-as-a-system-service-configuration" id="coder-as-a-system-service-configuration"></a>

```
sudo rm /etc/coder.d/coder.env
```

## Coder settings, cache, and the optional built-in PostgreSQL database <a href="#coder-settings-cache-and-the-optional-built-in-postgresql-database" id="coder-settings-cache-and-the-optional-built-in-postgresql-database"></a>

There is a `postgres` directory within the `coderv2` directory that has the database engine and database. If you want to reuse the database, consider not performing the following step or copying the directory to another location.

{% tabs %}
{% tab title="Linux" %}
```
rm -rf ~/.config/coderv2
rm -rf ~/.cache/coder
```
{% endtab %}

{% tab title="macOS" %}
```
rm -rf ~/Library/Application\ Support/coderv2
```
{% endtab %}

{% tab title="Windows" %}
```
rmdir %AppData%\coderv2
```
{% endtab %}
{% endtabs %}

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/operate/uninstall.md" target="_blank">Edit on GitHub</a>
