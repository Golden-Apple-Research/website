# Licensing

<details open>

<summary>On this page</summary>



</details>

Some features are only accessible with a Premium license, including [AI Governance](../../ai-governance/). See our <a href="https://coder.com/pricing" target="_blank">pricing page</a> for more details. To try paid features, you can <a href="https://coder.com/trial" target="_blank">request a trial</a> or <a href="https://coder.com/contact" target="_blank">contact sales</a>.

<img src="../../.gitbook/assets/licenses screen.png" alt="Licenses screen shows license information and seat consumption" height="512" width="896">

## Offline license validation <a href="#offline-license-validation" id="offline-license-validation"></a>

Coder license keys are signed JSON Web Tokens (JWTs) that are validated locally using cryptographic signatures. No outbound connection to Coder's servers is required for license validation. This means licenses work in [air-gapped and offline deployments](air-gapped-deployments.md) without any additional configuration.

## Add your license key <a href="#add-your-license-key" id="add-your-license-key"></a>

There are two ways to add a license to a Coder deployment:

{% tabs %}
{% tab title="Coder UI" %}
1. With an `Owner` account, go to **Admin settings** > **Deployment**.
2.  Select **Licenses** from the sidebar, then **Add a license**:

    <img src="../../.gitbook/assets/licenses nolicense.png" alt="Add a license from the licenses screen" height="352" width="896">
3.  On the **Add a license** screen, drag your `.jwt` file into **Upload your license** or paste it into **Paste your license**, then select **Upload license**:

    <img src="../../.gitbook/assets/add license ui.png" alt="Add a license screen" height="512" width="896">
{% endtab %}

{% tab title="Coder CLI" %}
1. Make sure you have the <a href="https://coder.com/downloads" target="_blank">Coder CLI</a> installed.
2. Save your license key to disk and make note of the path.
3. Open a terminal.
4.  Log in to your Coder deployment:

    ```
    coder login <access url>
    ```
5. Run `coder licenses add`:
   *   For a `.jwt` license file:

       ```
       coder licenses add -f <path to your license key>
       ```
   *   For a text string:

       ```
       coder licenses add -l 1f5...765
       ```
{% endtab %}
{% endtabs %}

## FAQ <a href="#faq" id="faq"></a>

### Find your deployment ID <a href="#find-your-deployment-id" id="find-your-deployment-id"></a>

You'll need your deployment ID to request a trial or license key.

From your Coder dashboard, select your user avatar, then select the **Copy to clipboard** icon at the bottom:

<img src="../../.gitbook/assets/deployment id copy clipboard.png" alt="Copy the deployment ID from the bottom of the user avatar dropdown" height="542" width="634">

### How we calculate license seat consumption <a href="#how-we-calculate-license-seat-consumption" id="how-we-calculate-license-seat-consumption"></a>

Licenses are consumed based on the status of user accounts. Only users who have been active in the last 90 days consume license seats.

Consult the [user status documentation](../../administration/users/#user-status) for more information about active, dormant, and suspended user statuses.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/install/prepare/licensing.md" target="_blank">Edit on GitHub</a>
