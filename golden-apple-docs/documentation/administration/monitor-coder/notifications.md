# Notifications

<details>

<summary>On this page</summary>



</details>

Notifications are sent by Coder in response to specific internal events, such as a workspace being deleted or a user being created.

Available events might differ between versions. For a list of all events, visit your Coder deployment's `https://coder.example.com/deployment/notifications`.

## Event Types <a href="#event-types" id="event-types"></a>

Notifications are sent in response to internal events, to alert the affected user(s) of the event.

Coder supports the following list of events:

### Template Events <a href="#template-events" id="template-events"></a>

These notifications are sent to users with **template admin** roles:

* Report: Workspace builds failed for template
  * This notification is delivered as part of a weekly cron job and summarizes the failed builds for a given template.
* Template deleted
* Template deprecated

### User Events <a href="#user-events" id="user-events"></a>

These notifications are sent to users with **owner** and **user admin** roles:

* User account activated
* User account created
* User account deleted
* User account suspended

These account notifications cover both user and service accounts.

These notifications are sent to users themselves:

* User account suspended
* User account activated
* User password reset (One-time passcode)

### Workspace Events <a href="#workspace-events" id="workspace-events"></a>

These notifications are sent to the workspace owner:

* Workspace automatic build failure
* Workspace autostop reminder
* Workspace created
* Workspace deleted
* Workspace manual build failure
* Workspace manually updated
* Workspace marked as dormant
* Workspace marked for deletion
* Out of memory (OOM) / Out of disk (OOD)
  * Template admins can [configure OOM/OOD](notifications.md#configure-oomood-notifications) notifications in the template `main.tf`.
* Workspace automatically updated

## Delivery Methods <a href="#delivery-methods" id="delivery-methods"></a>

Notifications can be delivered through the Coder dashboard Inbox and by Simple Mail Transfer Protocol (SMTP) or webhook. OOM/OOD notifications can be delivered to users in VS Code.

You can configure:

* SMTP or webhooks globally with [`CODER_NOTIFICATIONS_METHOD`](../../reference/command-line/coder-server.md#--notifications-method) (default: `smtp`).
* Coder dashboard Inbox with [`CODER_NOTIFICATIONS_INBOX_ENABLED`](../../reference/command-line/coder-server.md#--notifications-inbox-enabled) (default: `true`).

Premium customers can configure which method to use for each of the supported [Events](notifications.md#workspace-events). See the [Preferences](notifications.md#delivery-preferences) section for more details.

## Configuration <a href="#configuration" id="configuration"></a>

You can modify the notification delivery behavior in your Coder deployment's `https://coder.example.com/deployment/notifications?tab=settings`, or with the following server flags:

| Required | CLI                                 | Env                                     | Type       | Description                                                                                                                           | Default |
| -------- | ----------------------------------- | --------------------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| Yes      | `--notifications-dispatch-timeout`  | `CODER_NOTIFICATIONS_DISPATCH_TIMEOUT`  | `duration` | How long to wait while a notification is being sent before giving up.                                                                 | 1m      |
| Yes      | `--notifications-method`            | `CODER_NOTIFICATIONS_METHOD`            | `string`   | Which delivery method to use (available options: 'smtp', 'webhook'). See [Delivery Methods](notifications.md#delivery-methods) below. | smtp    |
| -️       | `--notifications-max-send-attempts` | `CODER_NOTIFICATIONS_MAX_SEND_ATTEMPTS` | `int`      | The upper limit of attempts to send a notification.                                                                                   | 5       |
| -️       | `--notifications-inbox-enabled`     | `CODER_NOTIFICATIONS_INBOX_ENABLED`     | `bool`     | Enable or disable inbox notifications in the Coder dashboard.                                                                         | true    |

### Configure OOM/OOD notifications <a href="#configure-oomood-notifications" id="configure-oomood-notifications"></a>

You can monitor out of memory (OOM) and out of disk (OOD) errors and alert users when they overutilize memory and disk.

This can help prevent agent disconnects due to OOM/OOD issues.

To enable OOM/OOD notifications on a template, follow the steps in the [resource monitoring guide](../../templates/extend-templates/resource-monitoring.md).

## SMTP (Email) <a href="#smtp-email" id="smtp-email"></a>

Use the `smtp` method to deliver notifications by email to your users. Coder does not ship with an SMTP server, so you will need to configure Coder to use an existing one.

**Server Settings:**

| Required | CLI                 | Env                     | Type     | Description                                                       | Default   |
| -------- | ------------------- | ----------------------- | -------- | ----------------------------------------------------------------- | --------- |
| Yes      | `--email-from`      | `CODER_EMAIL_FROM`      | `string` | The sender's address to use (e.g. `"Coder <coder@example.com>"`). |           |
| Yes      | `--email-smarthost` | `CODER_EMAIL_SMARTHOST` | `string` | The SMTP relay to send messages (format: `hostname:port`)         |           |
| Yes      | `--email-hello`     | `CODER_EMAIL_HELLO`     | `string` | The hostname identifying the SMTP server.                         | localhost |

**Authentication Settings:**

| Required | CLI                          | Env                              | Type     | Description                                                               |
| -------- | ---------------------------- | -------------------------------- | -------- | ------------------------------------------------------------------------- |
| -        | `--email-auth-username`      | `CODER_EMAIL_AUTH_USERNAME`      | `string` | Username to use with PLAIN/LOGIN authentication.                          |
| -        | `--email-auth-password`      | `CODER_EMAIL_AUTH_PASSWORD`      | `string` | Password to use with PLAIN/LOGIN authentication.                          |
| -        | `--email-auth-password-file` | `CODER_EMAIL_AUTH_PASSWORD_FILE` | `string` | File from which to load password for use with PLAIN/LOGIN authentication. |
| -        | `--email-auth-identity`      | `CODER_EMAIL_AUTH_IDENTITY`      | `string` | Identity to use with PLAIN authentication.                                |

**TLS Settings:**

| Required | CLI                         | Env                           | Type     | Description                                                                                                                                                                                                                                              | Default |
| -------- | --------------------------- | ----------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| -        | `--email-force-tls`         | `CODER_EMAIL_FORCE_TLS`       | `bool`   | Force a TLS connection to the configured SMTP smarthost. If port 465 is used, TLS will be forced. See <a href="https://datatracker.ietf.org/doc/html/rfc8314#section-3.3" target="_blank">https://datatracker.ietf.org/doc/html/rfc8314#section-3.3</a>. | false   |
| -        | `--email-tls-starttls`      | `CODER_EMAIL_TLS_STARTTLS`    | `bool`   | Enable STARTTLS to upgrade insecure SMTP connections using TLS. Ignored if `CODER_EMAIL_FORCE_TLS` is set.                                                                                                                                               | false   |
| -        | `--email-tls-skip-verify`   | `CODER_EMAIL_TLS_SKIPVERIFY`  | `bool`   | Skip verification of the target server's certificate (**insecure**).                                                                                                                                                                                     | false   |
| -        | `--email-tls-server-name`   | `CODER_EMAIL_TLS_SERVERNAME`  | `string` | Server name to verify against the target certificate.                                                                                                                                                                                                    |         |
| -        | `--email-tls-cert-file`     | `CODER_EMAIL_TLS_CERTFILE`    | `string` | Certificate file to use.                                                                                                                                                                                                                                 |         |
| -        | `--email-tls-cert-key-file` | `CODER_EMAIL_TLS_CERTKEYFILE` | `string` | Certificate key file to use.                                                                                                                                                                                                                             |         |

**NOTE:** you _MUST_ use `CODER_EMAIL_FORCE_TLS` if your smarthost supports TLS on a port other than `465`.

### Send emails using G-Suite <a href="#send-emails-using-g-suite" id="send-emails-using-g-suite"></a>

After setting the required fields above:

1. Create an <a href="https://myaccount.google.com/apppasswords" target="_blank">App Password</a> using the account you wish to send from.
2.  Set the following configuration options:

    ```
    CODER_EMAIL_SMARTHOST=smtp.gmail.com:465
    CODER_EMAIL_AUTH_USERNAME=<user>@<domain>
    CODER_EMAIL_AUTH_PASSWORD="<app password created above (no spaces)>"
    ```

    **Note:** The `CODER_EMAIL_AUTH_PASSWORD` must be entered without spaces.

See <a href="https://support.google.com/a/answer/176600?hl=en" target="_blank">this help article from Google</a> for more options.

### Send emails using Outlook.com <a href="#send-emails-using-outlookcom" id="send-emails-using-outlookcom"></a>

After setting the required fields above:

1. Set up an account on Microsoft 365 or outlook.com
2.  Set the following configuration options:

    ```
    CODER_EMAIL_SMARTHOST=smtp-mail.outlook.com:587
    CODER_EMAIL_TLS_STARTTLS=true
    CODER_EMAIL_AUTH_USERNAME=<user>@<domain>
    CODER_EMAIL_AUTH_PASSWORD="<account password>"
    ```

See <a href="https://support.microsoft.com/en-us/office/pop-imap-and-smtp-settings-for-outlook-com-d088b986-291d-42b8-9564-9c414e2aa040" target="_blank">this help article from Microsoft</a> for more options.

## Webhook <a href="#webhook" id="webhook"></a>

The webhook delivery method sends an HTTP POST request to the defined endpoint. The purpose of webhook notifications is to enable integrations with other systems.

**Settings**:

| Required | CLI                                | Env                                    | Type  | Description                             |
| -------- | ---------------------------------- | -------------------------------------- | ----- | --------------------------------------- |
| Yes      | `--notifications-webhook-endpoint` | `CODER_NOTIFICATIONS_WEBHOOK_ENDPOINT` | `url` | The endpoint to which to send webhooks. |

Here is an example payload for Coder's webhook notification:

```
{
    "_version": "1.1",
    "msg_id": "88750cad-77d4-4663-8bc0-f46855f5019b",
    "payload": {
        "_version": "1.2",
        "notification_name": "Workspace Deleted",
        "notification_template_id": "f517da0b-cdc9-410f-ab89-a86107c420ed",
        "user_id": "4ac34fcb-8155-44d5-8301-e3cd46e88b35",
        "user_email": "danny@coder.com",
        "user_name": "danny",
        "user_username": "danny",
        "actions": [
            {
                "label": "View workspaces",
                "url": "https://et23ntkhpueak.pit-1.try.coder.app/workspaces"
            },
            {
                "label": "View templates",
                "url": "https://et23ntkhpueak.pit-1.try.coder.app/templates"
            }
        ],
        "labels": {
            "initiator": "danny",
            "name": "my-workspace",
            "reason": "initiated by user"
        },
        "data": null,
        "targets": null
    },
    "title": "Workspace \"my-workspace\" deleted",
    "title_markdown": "Workspace \"my-workspace\" deleted",
    "body": "Hi danny\n\nYour workspace my-workspace was deleted.\nThe specified reason was \"initiated by user (danny)\".",
    "body_markdown": "Hi danny\n\nYour workspace **my-workspace** was deleted.\nThe specified reason was \"initiated by user (danny)\"."
}
```

The top-level object has these keys:

* `_version`: describes the version of this schema and follows semantic versioning
* `msg_id`: the universally unique identifier (UUID) of the notification (matches the ID in the `notification_messages` table)
* `payload`: contains the specific details of the notification (described below)
* `title`: the title of the notification message (equivalent to a subject in SMTP delivery)
* `title_markdown`: the title of the notification message with Markdown formatting
* `body`: the body of the notification message (equivalent to the message body in SMTP delivery)
* `body_markdown`: the body of the notification message with Markdown formatting

The `payload` object has these keys:

* `_version`: describes the version of this inner schema and follows semantic versioning
* `notification_name`: name of the event which triggered the notification
* `notification_template_id`: ID of the notification template that the event used (UUID)
* `user_id`: Coder internal user identifier of the target user (UUID)
* `user_email`: email address of the target user
* `user_name`: name of the target user
* `user_username`: username of the target user
* `actions`: a list of calls to action (CTAs). These are mainly relevant for SMTP delivery in which they're shown as buttons
* `labels`: dynamic map of zero or more string key-value pairs. These vary from event to event
* `data`: structured data that the event passed with the notification, or `null` when the event passed none
* `targets`: list of UUIDs that the event passed with the notification, or `null` when the event passed none

## User Preferences <a href="#user-preferences" id="user-preferences"></a>

All users have the option to opt-out of any notifications. Go to **Account** -> **Notifications** to turn notifications on or off. The delivery method for each notification is indicated on the right hand side of this table.

<img src="https://coder.com/docs/images/admin/monitoring/notifications/user-notification-preferences.png" alt="User Notification Preferences" height="512" width="896">

## Delivery Preferences <a href="#delivery-preferences" id="delivery-preferences"></a>

{% hint style="info" %}
Delivery preferences is a Premium feature. <a href="https://coder.com/pricing#compare-plans" target="_blank">Learn more</a>.
{% endhint %}

Administrators can configure which delivery methods are used for each different [event type](notifications.md#event-types).

<img src="https://coder.com/docs/images/admin/monitoring/notifications/notification-admin-prefs.png" alt="preferences" height="512" width="896">

You can find this page under `https://$CODER_ACCESS_URL/deployment/notifications?tab=events`.

## Custom notifications <a href="#custom-notifications" id="custom-notifications"></a>

Custom notifications let you send an ad‑hoc notification to yourself using the Coder CLI. These are useful for surfacing the result of long-running tasks or important state changes. At this time, custom notifications can only be sent to the user making the request.

To send a custom notification, execute [`coder notifications custom <title> <message>`](/broken/pages/d53270733e45a08f0970ba08f129a6d693bd4f7f).

**Note:** The recipient is always the requesting user as targeting other users or groups isn’t supported yet.

### Examples <a href="#examples" id="examples"></a>

* Send yourself a quick update:

```
coder templates push -y && coder notifications custom "Template push complete" "Template version uploaded."
```

* Use in a script after a long-running task:

```
#!/usr/bin/env bash
set -o pipefail

if make test 2>&1 | tee test_output.log; then
  coder notifications custom "Tests Succeeded" $'Test results:\n  • ✅ success'
else
  failures=$(grep -Po '\d+(?=\s+failures)' test_output.log | tail -n1 || echo 0)
  coder notifications custom "Tests Failed" $'Test results:\n  • ❌ failed ('"$failures"' tests failed)'
  exit 1
fi
```

## Stop sending notifications <a href="#stop-sending-notifications" id="stop-sending-notifications"></a>

Administrators might wish to stop _all_ notifications across the deployment. We support a killswitch in the CLI for these cases.

To pause sending notifications, execute [`coder notifications pause`](/broken/pages/e055a871819710a6c3df5fdc10dba6ea9b03c96f).

To resume sending notifications, execute [`coder notifications resume`](/broken/pages/3b8641daefa68ffdf4170cce03854b03c4f2dc99).

## Troubleshooting <a href="#troubleshooting" id="troubleshooting"></a>

If notifications are not being delivered, use the following methods to troubleshoot:

1. Make sure notifications are being added to the `notification_messages` table.
2. Review any available error messages in the `status_reason` column
3. Review the logs. Search for the term `notifications` for diagnostic information.
   * If you do not see any relevant logs, set `CODER_LOG_FILTER=".*notifications.*"` to filter for notification-related logs.
4.  If you are on version 2.15.x, notifications must be enabled using the `notifications` [experiment](../../reference/feature-stages.md#early-access-features).

    Notifications are enabled by default in Coder v2.16.0 and later.

## Internals <a href="#internals" id="internals"></a>

The notification system is built to operate concurrently in a single- or multi-replica Coder deployment, and has a built-in retry mechanism. It uses the configured Postgres database to store notifications in a queue and facilitate concurrency.

All messages are stored in the `notification_messages` table.

Messages older than seven days are deleted.

### Message States <a href="#message-states" id="message-states"></a>

<img src="https://coder.com/docs/images/admin/monitoring/notifications/notification-states.png" alt="states" height="1024" width="1504">

_A notifier here refers to a Coder replica which is responsible for dispatching the notification. All running replicas act as notifiers to process pending messages._

* a message begins in `pending` state
* transitions to `leased` when a Coder replica acquires new messages from the database
  * new messages are checked for every `CODER_NOTIFICATIONS_FETCH_INTERVAL` (default: `15s`)
* if a message is delivered successfully, it transitions to `sent` state
* if a message encounters a non-retryable error (for example, misconfiguration), it transitions to `permanent_failure`
* if a message encounters a retryable error (for example, temporary server outage), it transitions to `temporary_failure`
  * this message will be retried up to `CODER_NOTIFICATIONS_MAX_SEND_ATTEMPTS` (default: 5)
  * this message will transition back to `pending` state after `CODER_NOTIFICATIONS_RETRY_INTERVAL` (default: 5m) and be retried
  * after `CODER_NOTIFICATIONS_MAX_SEND_ATTEMPTS` is exceeded, it transitions to `permanent_failure`

See [Troubleshooting](notifications.md#troubleshooting) above for more details.

<a href="https://github.com/coder/coder/blob/release/2.40/docs/admin/monitoring/notifications/index.md" target="_blank">Edit on GitHub</a>
