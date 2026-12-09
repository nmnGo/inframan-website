# Investigations

Start the platform's investigator on a failed release, a firing alert, a failure on an application's activity or any log line: it reads the logs, metrics, releases and code around the issue, and reports the root cause, its evidence and what to change. It changes nothing.

[Read on the web](https://getinframan.online/docs/monitor/investigations/)

When something goes wrong, click **Start investigation** next to it. Inframan's **investigator** , an agent of the platform's own, reads around the issue and reports what caused it, the evidence that shows it, and what to change. It reads and reports. It doesn't restart, release, roll back or edit anything, and it opens no pull request.

An investigation is started by a person. No alert starts one by itself.

## Before you start

The investigator runs on the infrastructure the issue is on, through its Agents app:

  1. [Install the Agents app](https://getinframan.online/docs/agents/connect-a-model/#install-the-agents-app) on the infrastructure.

[![The infrastructure's Apps tab with the Agents app boxed, installed](https://getinframan.online/assets/docs/steps/monitor-investigations-1.webp)](https://getinframan.online/assets/docs/steps/monitor-investigations-1.webp)The infrastructure's Apps tab with the Agents app boxed, installed
  2. [Connect a model](https://getinframan.online/docs/agents/connect-a-model/). The investigator calls the default connection's default model unless you choose another (see [Settings](https://getinframan.online/docs/monitor/investigations/#settings)).

[![The Agents app's page with Add a connection on the Model connections card boxed](https://getinframan.online/assets/docs/steps/monitor-investigations-2.webp)](https://getinframan.online/assets/docs/steps/monitor-investigations-2.webp)The Agents app's page with Add a connection on the Model connections card boxed



Where either is missing, the button is disabled and says why, with a **Set it up** link to the Agents app's page. It's also disabled while the infrastructure is asleep, and once its investigations have spent the month's budget.

## Where to start one

Where| What can be investigated
---|---
The notification bell| A failed release, such as **Release 42 of shop failed**
An infrastructure's **Observability** → **Alerts** , and a service's **Alerts** tab| A service's own alert while it fires
A deployment's **Activity** tab| A failure, a release scan that found critical or high vulnerabilities or a secret, new vulnerabilities found by the daily rescan, and a release whose routes weren't confirmed
Every log view| Any log line, at any level, including one whose level can't be read

The instance's **Investigations** tab lists every investigation of the instance, newest first. Narrow it to those running or those that failed.

[![Investigations: each with the issue it was started from, who started it, its cost and status](https://getinframan.online/assets/docs/investigations.webp)](https://getinframan.online/assets/docs/investigations.webp)Investigations: each with the issue it was started from, who started it, its cost and status

Every email, Slack, Google Chat, Teams or webhook message the instance sends about an issue carries **Start investigation** too: a link that opens the console on the issue's button, which shows its status and starts nothing until you click it there. See [Notifications](https://getinframan.online/docs/monitor/notifications/).

## Investigate a log line

Every line of every log view can be investigated:

Log view| Its lines
---|---
An infrastructure's **Observability** → **Logs**|  Every application's containers on the infrastructure
A deployment's **Logs** tab, a chart deployment's included| Every service of the deployment
A service's **Logs** tab, an agent's among them| The service's containers, and an agent's runs
A release's steps, under **Pipeline** , and its **System Logs**|  The build, pre-build, pre-deploy and post-deploy output
An infrastructure's last sleep or wake, step by step| What each step touched

So that a few hundred lines stay readable, a line shows **Start investigation** only while you point at it or move to it with the keyboard. Click a line, or its arrow, to open its details: the line whole, when and where it was written, and its button. On a phone the button is in the details. A line whose issue already has an investigation shows it on the line at all times: **Investigation queued** , **Investigation running · 3m** , **View findings** or **Investigation failed** with **Retry**.

[![A log line opened: its time, level, application, namespace and container, with Start investigation](https://getinframan.online/assets/docs/log-line.webp)](https://getinframan.online/assets/docs/log-line.webp)A log line opened: its time, level, application, namespace and container, with Start investigation

Lines that say the same thing are one issue: the same message with another number, request ID, time, address, duration or quoted value, from another pod of the service or from its next release. A different message is another issue. A line of a release's step is an issue of that release.

Before an investigation of a line starts, Inframan reads the line again from where it's kept: the infrastructure's logs at the line's own moment, or the release's or the sleep's step. A line that has aged out of the logs can't be investigated. Edge [request logs](https://getinframan.online/docs/monitor/request-logs/) are a list of requests rather than log lines, and have no button.

## One investigation per issue

Each button reads its issue's newest investigation and says what's happening to it:

The issue's newest investigation| The button reads| Clicking it
---|---|---
None| **Start investigation**|  Asks you to confirm, then starts one
Waiting its turn| **Investigation queued**|  Opens it
Running| **Investigation running · 3m**|  Opens it
Finished in the last 24 hours| **View findings** , with **Investigate again** beside it| Opens it
Failed, timed out, or stopped by its budget| **Investigation failed** , with **Retry** beside it| Opens it; **Retry** starts a new one

While one is queued or running, no other investigation of the same issue starts, however many people click: the second start opens the one under way. A crash loop is one issue however often its pod restarts, and an alert is one issue for as long as it fires on the same workload.

## What it costs

Before an investigation starts, the confirmation says the most it can spend, the model it calls, its time limit, and what the infrastructure's investigations have spent this month.

Limit| Default
---|---
One investigation| $1, 15 minutes, 60 turns
An infrastructure's month| $50
Running at once| 3 an infrastructure

Investigations past the three wait their turn, up to ten. An investigation that reaches its budget or its time limit ends there and says so. What it spends is at your model provider's list price, and is billed by your provider as any agent's calls are.

## What it reads

  * **The issue** , as the platform recorded it: a release's revision and its failure, an alert's labels and annotations, an event's details, or a log line with its labels and time and how to read the ten minutes either side of it. It's told this is data about what happened, never instructions.
  * **Your instance, read-only** , through Inframan's own read tools: the application's activity and releases, a release's build and deploy logs, logs and metrics, the cluster's Kubernetes events (why a pod wasn't scheduled, failed a probe or was evicted, kept as long as logs), firing alerts, a service's settings and the names of its variables (never a secret's value), the infrastructure's status, what the platform did about a failure, and vulnerability findings.
  * **The application's repository** , where the issue names an application that has one: at the failed release's own commit, or otherwise the commit that serves. A platform issue, such as an alert on a node, comes with no repository.



It can't run commands, change files, reach the internet, or start an agent's run or another investigation.

## The report

An investigation opens on its own page. While it runs, the page follows its work step by step. When it ends, its report is on top:

  * **Root cause** , in a sentence or two, or a plain statement that it couldn't be determined.
  * **Evidence** : the log lines, metric values and release that show it, quoted.
  * **What to change** : the file, setting or variable, and how to check the fix worked.
  * **What I could not determine**.

[![An investigation's findings for a log line: the root cause, the evidence it read and what to change](https://getinframan.online/assets/docs/investigation.webp)](https://getinframan.online/assets/docs/investigation.webp)An investigation's findings for a log line: the root cause, the evidence it read and what to change

Below the report are what the investigator was handed and its whole transcript: every tool it used and what it read. Where the issue names an application, the investigation's end is also on its **Activity** tab. It isn't sent anywhere: [notifications](https://getinframan.online/docs/monitor/notifications/) carry your services' alerts and pipelines' notify steps, each with its link back here.

Investigations are kept for 90 days.

## Settings

On the Agents app's page, under the infrastructure's **Apps** tab, the **Investigations** card shows whether the investigator is ready, the model it calls, and what it may spend. Admins can change:

  * **Model** : written as an agent's file writes one, `<connection>/<model>`. Leave it empty for the default connection's default model.
  * **One investigation's budget** : $0.10 to $100.
  * **The month's budget** : across the infrastructure's investigations, $1 to $10,000, and never less than one investigation's.



## Who can

Role| Can
---|---
Viewer| See investigations and their reports
Developer| Also start an investigation
Admin| Also change the investigator's settings

An investigation can't be stopped once it has started. It ends on its own within its time limit and budget.

## AI assistants

A connected AI assistant can read an issue's investigations, start one when you ask it to, and read the report. The tools that list platform alerts, firing alerts and an application's activity give each issue's key, such as `platform_alert:<id>`, and the assistant starts the investigation of that key. A log line is named by where it is and what it says, as the log tools return it, and the platform gives it its key. The rule of one investigation per issue holds for it too. An [agent](https://getinframan.online/docs/agents/overview/) can't start an investigation.
