# Appearance

Premium

Customize your Coder deployment's appearance, including the logo, service banner, and application name.

<details open>

<summary>On this page</summary>



</details>

{% hint style="info" %}
Customizing Coder's appearance is a Premium feature. <a href="https://coder.com/pricing#compare-plans" target="_blank">Learn more</a>.
{% endhint %}

Customize the look of your Coder deployment to meet your enterprise requirements.

You can access the Appearance settings by navigating to `Deployment > Appearance`.

<img src="https://coder.com/docs/images/admin/setup/appearance/application-name-logo-url.png" alt="application name and logo url" height="882" width="1792">

## Application Name <a href="#application-name" id="application-name"></a>

Specify a custom application name to be displayed on the login page. The default is Coder.

## Logo URL <a href="#logo-url" id="logo-url"></a>

Specify a custom URL for your enterprise's logo to be displayed on the sign in page and in the top left corner of the dashboard. The default is the Coder logo.

## Announcement Banners <a href="#announcement-banners" id="announcement-banners"></a>

<img src="https://coder.com/docs/images/admin/setup/appearance/announcement_banner_settings.png" alt="announcement banner" height="420" width="1792">

Announcement Banners let admins post important messages to all site users. Only Site Owners can set the announcement banners.

Example: Use multiple announcement banners for concurrent deployment-wide updates, such as maintenance or new feature rollout.

<img src="https://coder.com/docs/images/admin/setup/appearance/multiple-banners.png" alt="Multiple announcements" height="1024" width="1792">

Example: Adhere to government network classification requirements and notify users of which network their Coder deployment is on.

<img src="https://coder.com/docs/images/admin/setup/appearance/service-banner-secret.png" alt="service banner secret" height="712" width="1792">

## OIDC Login Button Customization <a href="#oidc-login-button-customization" id="oidc-login-button-customization"></a>

[Use environment variables to customize](../users/openid-connect/#oidc-login-customization) the text and icon on the OpenID Connect (OIDC) button on the sign in page.

## Support Links <a href="#support-links" id="support-links"></a>

Support links let admins adjust the user dropdown menu to include links referring to internal company resources. The menu section replaces the original menu positions: documentation, report a bug to GitHub, or join the Discord server.

<img src="https://coder.com/docs/images/admin/setup/appearance/support-links.png" alt="support links" height="1024" width="1792">

### Icons <a href="#icons" id="icons"></a>

The link icons are optional, and can be set to any url or [builtin icon](../../templates/extend-templates/icons.md#bundled-icons), additionally `bug`, `chat`, `docs`, and `star` are available as special icons.

### Location <a href="#location" id="location"></a>

The `location` property is optional and determines where the support link will be displayed:

* `navbar` - displays the link as a button in the top navigation bar
* `dropdown` - displays the link in the user dropdown menu (default)

If the `location` property is not specified, the link will be displayed in the user dropdown menu.

### Configuration <a href="#configuration" id="configuration"></a>

#### Kubernetes <a href="#kubernetes" id="kubernetes"></a>

To configure support links in your Coder Kubernetes deployment, update your Helm chart values as follows:

```
coder:
  env:
    - name: CODER_SUPPORT_LINKS
      value: >
        [{"name": "Hello GitHub", "target": "https://github.com/coder/coder",
        "icon": "bug"},
         {"name": "Hello Slack", "target":
        "https://codercom.slack.com/archives/C014JH42DBJ", "icon":
        "/icon/slack.svg"},
         {"name": "Hello Discord", "target": "https://discord.gg/coder", "icon":
        "/icon/discord.svg", "location": "navbar"},
         {"name": "Hello Foobar", "target": "https://foo.com/bar", "icon":
        "/emojis/1f3e1.png"}]
```

#### System package <a href="#system-package" id="system-package"></a>

if running as a system service, set an environment variable `CODER_SUPPORT_LINKS` in `/etc/coder.d/coder.env` as follows,

```
CODER_SUPPORT_LINKS='[{"name": "Hello GitHub", "target": "https://github.com/coder/coder", "icon": "bug"}, {"name": "Hello Slack", "target": "https://codercom.slack.com/archives/C014JH42DBJ", "icon": "https://raw.githubusercontent.com/coder/coder/main/site/static/icon/slack.svg"}, {"name": "Hello Discord", "target": "https://discord.gg/coder", "icon": "https://raw.githubusercontent.com/coder/coder/main/site/static/icon/discord.svg", "location": "navbar"}, {"name": "Hello Foobar", "target": "https://discord.gg/coder", "icon": "/emojis/1f3e1.png"}]'
```

For CLI, use,

```
export CODER_SUPPORT_LINKS='[{"name": "Hello GitHub", "target": "https://github.com/coder/coder", "icon": "bug"}, {"name": "Hello Slack", "target": "https://codercom.slack.com/archives/C014JH42DBJ", "icon": "https://raw.githubusercontent.com/coder/coder/main/site/static/icon/slack.svg"}, {"name": "Hello Discord", "target": "https://discord.gg/coder", "icon": "https://raw.githubusercontent.com/coder/coder/main/site/static/icon/discord.svg", "location": "navbar"}, {"name": "Hello Foobar", "target": "https://discord.gg/coder", "icon": "/emojis/1f3e1.png"}]'
coder server
```

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/setup/appearance.md" target="_blank">Edit on GitHub</a>
