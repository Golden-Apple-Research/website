# Spend management

Premium

<details open>

<summary>On this page</summary>



</details>

Coder controls agent spend with AI Gateway budgets, and surfaces the resulting spend to both admins and users.

## Budgets <a href="#budgets" id="budgets"></a>

Coder Agents spend is controlled by AI Gateway budgets, which cap all AI Gateway usage (including Coder Agents chats) per user over the budget period.

* **Group budgets**: set a budget for a group from the group's settings page. The deployment budget policy resolves which group budget applies when a user belongs to multiple budgeted groups, which defaults to the group with the highest budget.
* **Per-user overrides**: set a custom budget for an individual user, attributed to one of their groups. Per-user overrides take priority over group budgets in the organization of the override's assigned group.

For budget settings, limits, and how Coder picks a user's budget group, refer to [AI Governance cost control](/broken/pages/e95fb712daccbdfa3740c548671d1b11215f141d).

A chat uses the budgets of the chat's organization. For users in several organizations, refer to [Request organization](/broken/pages/4b87179e55af0d8721dbabb00c2f8d8f6cc8e18c).

{% hint style="warning" %}
Budget controls in the Coder UI, the group budget endpoints (`/api/v2/groups/{group}/ai/budget`), and the AI spend status and reporting endpoints all require the AI Gateway entitlement. No experiment is needed.

Coder v2.37 removed native chat usage limits and native cost tracking. Coder does not move the old limits, per-model prices, or cost history to AI Gateway. After the upgrade, the **Spend** page, the per-model price fields, and the old cost endpoints are not available. To keep the old data, [export it before you upgrade](spend-management.md#export-native-cost-data-before-you-upgrade).
{% endhint %}

The API reference documents how to [get](/broken/pages/9859505a1e4ad534fb39be5be60e0a420846b15c#get-group-ai-budget), [upsert](/broken/pages/9859505a1e4ad534fb39be5be60e0a420846b15c#upsert-group-ai-budget), and [delete](/broken/pages/9859505a1e4ad534fb39be5be60e0a420846b15c#delete-group-ai-budget) a group budget.

### Enforcement <a href="#enforcement" id="enforcement"></a>

* The AI Gateway checks the user's current spend before forwarding each request. When spend meets or exceeds the budget, the request is rejected and the chat shows a terminal error explaining that the budget was exceeded.
* Brief overage is possible when concurrent requests are in flight, because cost is recorded after the large language model (LLM) responds.

### User-facing status <a href="#user-facing-status" id="user-facing-status"></a>

The usage indicator on the Agents page and the summary in the user menu both show the signed-in user's current AI spend, their budget, and the period reset date. Both appear only when the deployment has the AI Gateway entitlement. For a user in several organizations, both can show a different budget from the one that applies to a chat, as [Where spend reports can differ](/broken/pages/4b87179e55af0d8721dbabb00c2f8d8f6cc8e18c#where-spend-reports-can-differ) explains.

### Export native cost data before you upgrade <a href="#export-native-cost-data-before-you-upgrade" id="export-native-cost-data-before-you-upgrade"></a>

Do these steps on your current server, before you upgrade to Coder v2.37 or later.

1. Record the per-model prices in **Admin settings** > **AI** > **Models**.
2.  Choose a start date and an end date that cover all the history you need. Use RFC 3339 UTC timestamps.

    If you do not set the dates, the endpoints return only the last 30 days.
3.  Get the first page of users:

    `GET /api/experimental/chats/cost/users?start_date=<start>&end_date=<end>&limit=100&offset=0`
4. If `offset + users.length` is less than `count`, get the next page. For each page, increase `offset` by 100.
5.  For each `users[].user_id`, get the summary with the same dates:

    `GET /api/experimental/chats/cost/{user_id}/summary?start_date=<start>&end_date=<end>`

    Each summary has the user's totals and the `by_model` and `by_chat` breakdowns.

After you upgrade, set up AI Gateway budgets. AI Gateway reports do not include the old cost history.

## Spend details <a href="#spend-details" id="spend-details"></a>

Spend is shown where it is actionable:

* **Admin settings** > **AI** > **Spend**: AI Gateway spend for an organization, in total and per user. Refer to [Spend page](/broken/pages/e95fb712daccbdfa3740c548671d1b11215f141d#spend-page).
* **Agents page and user menu**: the signed-in user's spend against their budget, as described previously.
* **Group settings**: each member's spend against the group's budget, for admins who can manage the group.
* **Chat summary panel**: the cost of one chat tree, on a chat's Summary tab. A subagent reports the total for its whole tree, including the chat that started it.
* **Chat overview card**: the same chat tree cost, in the card at the top right of a wide chat.

For organization spend exports, refer to [AI Gateway spend export](/broken/pages/e95fb712daccbdfa3740c548671d1b11215f141d#spend-export).

The AI Gateway [sessions views](/broken/pages/babf1d9e6ed94877573c89ab59e4a774e0bb3045#navigate-the-ui) show per-request token usage, which is the input to those costs rather than the costs themselves.

AI Gateway data is subject to its own [retention period](/broken/pages/f4962c553c0658cf49e05946e958587db979d00e#data-retention), 60 days by default, which is configured independently of chat retention. Spend for requests older than that period is no longer reported, so a chat for which gateway records have been pruned reports no cost.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/coder-agents/platform-controls/spend-management.md" target="_blank">Edit on GitHub</a>
