# Notifications

Have your instance tell you when one of your services' alerts fires or resolves, or a pipeline reaches a notify step, such as a release that fails, by email, Slack, Google Chat, Microsoft Teams or a signed webhook. Channels are where messages go; alert groups, named in inframan.yaml and in pipelines, are who hears what.

[Read on the web](https://getinframan.online/docs/monitor/notifications/)

Your instance can tell you what happened as it happens. An admin adds **channels** under **Settings** → **Notifications** , puts them in **alert groups** , and your `inframan.yaml` names the group an application or an alert is sent to. Every message says what happened and which group sent it, links to it in the console and, for an issue, carries **Start investigation**.

Notifications are your instance's own. Its channels, their secrets and its groups are set up in its console and kept in its own database, the secrets encrypted with the instance's key. Nothing of them goes anywhere else.

## How it fits together

  * A **channel** is where a message goes: an email sender, a Slack, Google Chat or Microsoft Teams webhook, or a webhook of your own. A channel is just a channel: it doesn't choose what it gets.
  * An **alert group** is a named group of channels, such as `shop-oncall`. It sends each of its messages to every one of its channels.
  * Your **`inframan.yaml`** names a group with `notify:`. An application's `notify:` is the default group of its services' alerts: every alert of it that names no group of its own. An alert's `notify:` is its own group, or `none` for no one.
  * A **pipeline** names a group, or channels, in a [notify step](https://getinframan.online/docs/deploy/pipelines/#notify-people): a step that sends a message when its release reaches it. It's how a release's outcome, its success or its failure, reaches anyone.




    version: v1
    applications:
      shop:
        notify: shop-oncall          # the application's group
        services:
          api:
            port: 8080
            alerts:
              - name: errors
                metric: error_rate
                above: 5
                notify: payments-oncall   # this alert's group
              - name: slow
                metric: request_latency_p95
                above: 1000               # names none: shop-oncall
              - name: noisy
                logs: '|= "retry"'
                above: 100
                notify: none              # no one, though the application has a group


An application of published images writes the same `notify:` in its manifest. A chart application has no alerts, so its manifest names no group: a `notify:` there is refused (`CHART_APPLICATION_NOTIFY`), and its installs' outcomes are on its page and its **Activity** tab. A group named nowhere is no one: the alert still shows in the console, with **Start investigation**.

## What is sent, to whom

Event| Group| Start investigation
---|---|---
A service's [custom alert](https://getinframan.online/docs/monitor/custom-alerts/) fires| The alert's group, else its application's| Yes
That alert resolves| The same, where the group sends resolves| Yes
A pipeline's notify step or notify release stage is reached| The group or channels it names| Where the release's failure is already in the console

Nothing else is sent. A release that fails, a chart application's install or upgrade that fails, and new vulnerabilities in an image are shown in the console, in the notification bell, on the **Activity** tab and on the **Vulnerabilities** pages, each with **Start investigation** , but no group is sent them by itself: to hear of a failed release, add a [notify release stage](https://getinframan.online/docs/deploy/pipelines/#when-a-release-fails) with `when: failure` or `always`. The platform's own alert rules and the standard Kubernetes rules notify no one, nor does an agent's tool call waiting for approval or an investigation's end.

**Alerts.** One message goes out when an alert fires and one when it resolves, where its group sends resolves. AlertManager repeats a firing alert while it lasts, and a repeat sends nothing. Alerts of one issue that arrive together are one message. An infrastructure sends none while it's asleep or waking.

**Pipelines.** A notify step sends when its run reaches it, as its `when` says: on success, on failure or always. A notify release stage sends once the release is live, or, with `when: failure` or `always`, once it fails. Each is sent once, however often its run is retried. Its message is kind **Pipeline** , at info when its run succeeded and critical when it failed, and links to the run, or a stage's to the deployment's **Releases** tab. A failure's message carries **Start investigation** for the release's failure once the console has it: a notify stage of a failed release always does, a step that sends while its run is still going may come before it. A stopped release sends nothing. See [Pipelines](https://getinframan.online/docs/deploy/pipelines/#notify-people) for the three examples: announcing a release, a note before migrations, and a stage for a failed release.

**Note**

Until 13 November 2026 an application's group was also sent its failed releases, its chart installs that failed and its images' new vulnerabilities. That came before notify steps, and with them told every failure twice. A release's outcome now reaches people only through its pipeline's notify steps and stages.

**When a change takes effect.** An alert's group is written into its rule by the application's next release, the application's group with it. An alert applied before alert groups existed notifies no one until then. A pipeline's notify step takes effect at its pipeline's next run.

## Alert groups

Each group under **Settings** → **Notifications** → **Alert groups** has:

Field| What it is
---|---
**Name**|  What `notify:` writes, such as `shop-oncall`: 1 to 40 lower-case letters, digits and hyphens, starting with a letter, never `none`. Fixed once the group is made, since files name it
**Description**|  What the group is for, at most 300 characters
**Channels**|  1 to 10 of the instance's channels. The group sends to each one that's on
**Send when resolved**|  Whether a message also goes out when an alert resolves. On for a new group
**On**|  A group that's off sends nothing: the way to silence one

An instance has up to 50 groups. Each group's card says which applications and alerts name it, and which pipelines' notify steps, each a link to its infrastructure's pipelines.

A release whose file names a group the instance doesn't have is refused before anything is built, naming the group and what names it (`ALERT_GROUP_NOT_FOUND`). So is saving an image application's manifest that does, and a change staged from a service's **Alerts** tab. An application's `notify: none` is refused: leave `notify:` out instead.

A group that an application, an alert or a pipeline's notify step names can't be deleted: change their `notify:` and release them, and change the pipeline, first, or turn the group off. A channel that a group sends to, or a pipeline's notify step names, can't be deleted either: take it out of the group, or the pipeline, first. A pipeline saved naming a group or a channel the instance doesn't have is refused (`ALERT_GROUP_NOT_FOUND`, `CHANNEL_NOT_FOUND`).

## Channels

Channel| What you enter| Kept encrypted
---|---|---
**Email**|  An SMTP server, its port and security, the user name and password it signs in with, the address and name messages come from, and who they go to| The password
**Slack**|  An incoming webhook's address| The address
**Google Chat**|  A space's webhook address| The address
**Microsoft Teams**|  A Workflows webhook's address| The address
**Webhook**|  An `https://` address of your own, and a signing secret| The signing secret

A secret is typed once. After that the channel says it's **Set** , and its form offers **Replace** : no one, an admin included, can read it back. An email channel whose SMTP host you change asks for its password again, since the password is only ever sent to the host it was set for.

An instance has up to 25 channels, each with a name of its own. A new channel is sent nothing until a group, or a pipeline's notify step, sends to it, and a channel that's off is sent nothing by any group or pipeline.

### Email

Any SMTP server works. Mail is sent over TLS only: **STARTTLS** (usually port 587), which the server must offer, or **TLS** (usually port 465). The server's certificate must be valid for the host you name. Messages go to up to 50 addresses, each as one email with a plain-text part and an HTML part.

To send from a Gmail account:

**Turn on two-step verification**

An app password needs two-step verification on the Google account. On a Google Workspace account, an administrator decides whether app passwords and SMTP are available.

**Make an app password**

In the Google account, open **Security** → **App passwords** and make one for Inframan.

**Add the channel**

Choose **Email** , and enter `smtp.gmail.com`, port `587`, **STARTTLS** , the Gmail address as the user name and the app password as the password. Use the same address as the from address.

[![The Add a notification channel dialog with Email chosen as the Channel, smtp.gmail.com on port 587 with STARTTLS, and the User name, each boxed](https://getinframan.online/assets/docs/steps/monitor-notifications-1.webp)](https://getinframan.online/assets/docs/steps/monitor-notifications-1.webp)The Add a notification channel dialog with Email chosen as the Channel, smtp.gmail.com on port 587 with STARTTLS, and the User name, each boxed

Microsoft 365, Amazon SES, SendGrid and other SMTP services work the same way. Inframan signs in by PLAIN or LOGIN, whichever the server offers.

### Slack

In Slack, make an app with **Incoming Webhooks** turned on, choose **Add New Webhook to Workspace** , and pick the channel. Paste the address it gives, which starts `https://hooks.slack.com/services/`. Messages show their buttons as Slack buttons.

### Google Chat

In the space, open **Apps & integrations** → **Webhooks** → **Add webhook**. Paste the whole address, which starts `https://chat.googleapis.com/v1/spaces/` and ends with its key and token. Messages are cards with their buttons.

### Microsoft Teams

In the Teams channel, open **Workflows** and choose **Post to a channel when a webhook request is received**. Paste the address the workflow gives, on `environment.api.powerplatform.com`. Messages are Adaptive Cards with their buttons. The older Office 365 connector webhooks, on `outlook.office.com`, aren't accepted: make a Workflows webhook instead.

### Webhook

A webhook of your own gets each message as JSON, `POST`ed to its `https://` address:


    {
      "event": "notification",
      "id": "6d8f2a1e-…",
      "instance_id": "…",
      "kind": "service_alert",
      "severity": "critical",
      "state": "firing",
      "title": "errors on shop/api",
      "summary": "api: Error Rate is above 5% for 5m",
      "facts": [{ "label": "Application", "value": "shop" }, { "label": "Service", "value": "api" }],
      "subject_key": "cluster_alert:…",
      "group": "shop-oncall",
      "links": {
        "console": "https://<console>/deployments/…/services/…?tab=alerts",
        "investigate": "https://<console>/investigate?subject=cluster_alert%3A…"
      },
      "at": "2026-11-11T10:00:00Z",
      "test": false
    }


`kind` is `service_alert` or `pipeline` (a pipeline's notify step or stage); a message sent before 13 November 2026 may also say `release_failed`, `chart_release_failed` or `vulnerabilities`. `state` is an alert's `firing` or `resolved`; `group` is the alert group that sent it, empty for a channel's own test and for a notify step that names channels.

Every message is signed with the channel's signing secret, 16 to 256 characters. The form's **Generate** makes one; give your receiver the same. A message carries:

Header| What it holds
---|---
`X-Inframan-Event`| `notification`
`X-Inframan-Delivery`| The delivery's ID, the same on every try of one message to the channel
`X-Inframan-Timestamp`| When it was sent, in Unix seconds
`X-Inframan-Signature`| `sha256=` and the hex HMAC-SHA256, keyed by the signing secret, of the timestamp, a `.`, and the body as sent

To check one, compute the HMAC of `<X-Inframan-Timestamp>.<body>` with the secret, compare it with the signature in constant time, and refuse a timestamp more than five minutes old.

The address must be a public host name, not an IP address or a name that resolves only inside a network. Inframan connects to it at public addresses only, verifies its certificate, and follows no redirect.

## Start investigation

A message about an issue carries **Start investigation** : a link to `/investigate?subject=<key>` in your console. It never starts anything by itself. It opens the console, which asks you to sign in, and shows that issue's button with its status, the same button as everywhere else. An investigation already running shows **Investigation running** ; one that finished shows **View findings**. Nothing starts until you click there. See [Investigations](https://getinframan.online/docs/monitor/investigations/).

On a hosting, where instances share one console address, the link also names its instance, and the console offers to switch to it.

## Test

Each channel has a **Test** button. It sends the channel a test message now, the same way a real one is sent, and shows what the channel answered: Slack's `no_service` for a webhook that was removed, an SMTP server's refusal of an app password, a host that isn't public. A channel that's off can be tested too.

Each group has a **Test** too. It sends each of the group's channels a test message as the group's messages come, and shows what each answered.

## Delivery

A message is tried for about an hour, waiting longer between tries, while the channel is busy or can't be reached. A refusal that would be the same on a second try, such as an address that no longer exists or a password that's wrong, isn't tried again.

Each outcome is on the activity feed as **Notification sent** or **Notification failed** , with the channel's name, the group and what the channel answered, never its address: on the deployment's **Activity** tab where the message is about one. A channel's **Messages** lists the newest 20 it was sent, each with how it went. Messages are kept for 30 days.

## Who can

Role| Can
---|---
Viewer| See the channels and groups, and what names each group, never a secret
Developer| The same, and name groups in `inframan.yaml` and in pipelines' notify steps
Admin| Add, change, test, turn off and delete channels and groups

A connected AI assistant can list the channels and groups, read what each channel was sent, write `notify:` in a file and add notify steps to a pipeline, but can't add, change or test a channel or a group.

## Not yet

  * A firing alert sent again while it lasts.
  * Quiet hours and mute timings.
  * Choosing how alerts are grouped into a message.
  * Routing by labels: a group is named in the file.
  * Changing an application's `notify:` from the console: it's written in the file.
  * PagerDuty and SMS, and per-person settings.
