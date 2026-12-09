# Alerts

Your services' own alerts, the release failures that need a person, where to see each, and how to investigate one.

[Read on the web](https://getinframan.online/docs/monitor/alerts/)

Alerts reach you in two ways: your **services' alerts** , which you write for each service, and **platform alerts** for a release that failed. Next to each is **Start investigation** , which asks the platform's investigator for the root cause. See [Investigations](https://getinframan.online/docs/monitor/investigations/).

## Service alerts

Open the infrastructure's **Observability** tab and select **Alerts**. It lists every alert your services declare, grouped by application and then by service, firing ones first, and reads them again every 30 seconds while it's open. Each shows its condition in words, its severity, its state (**OK** , **Pending** or **Firing**) with the value it reads now, when it last fired, the [alert group](https://getinframan.online/docs/monitor/notifications/#alert-groups) it notifies, and **Start investigation** while it fires. The application and service filter at the top of the page narrows the list, and a service's name opens its own **Alerts** tab.

[![Observability → Alerts: each application's services' alerts, their state, and the group they notify](https://getinframan.online/assets/docs/alerts.webp)](https://getinframan.online/assets/docs/alerts.webp)Observability → Alerts: each application's services' alerts, their state, and the group they notify

An alert is an error rate above a threshold, a latency, a queue that backs up, a panic in the logs: written under each service in `inframan.yaml`, or added from the service's **Alerts** tab, and applied with each release. See [Custom alerts](https://getinframan.online/docs/monitor/custom-alerts/). Each is labelled `inframan_alert: custom` with its application and service, and its **Start investigation** is the service's, whichever of its pods or versions it fired on.

Only the alerts your services declare are listed. The platform's own rules and the standard Kubernetes rules, below, aren't.

## The cluster's own rules

Every infrastructure's Prometheus also evaluates rules of its own against the cluster around the clock. Inframan's own rules cover the failures that matter most in Kubernetes:

Alert| Fires when| Severity
---|---|---
`InframanOOMKilled`| A container was killed for running out of memory| Critical
`InframanCrashLoop`| A container keeps crashing and restarting|
`InframanCPUThrottle`| A container spends more than half its time throttled at its CPU limit|
`InframanImagePullBackOff`| A container's image can't be pulled| Critical
`InframanUnschedulable`| A pod can't be placed on any node|
`InframanPVCPending`| A volume claim can't be bound|
`InframanNodeNotReady`| A node stops reporting ready| Critical
`InframanReplicaMismatch`| Fewer replicas are running than asked for|

These rules watch the platform's own components and every node.

In place of the hundred-odd rules that ship with the Prometheus community stack, a short set of Kubernetes rules covers your services and the platform's alike:

Alert| Fires when| Severity
---|---|---
`KubePodCrashLooping`| A container has been crash looping for 15 minutes| Warning
`KubePodNotReady`| A pod, not a Job's, hasn't been ready for 15 minutes| Warning
`KubeContainerWaiting`| A container has been waiting to start for 15 minutes, for any reason but a crash loop| Warning
`KubeDeploymentReplicasMismatch`, `KubeStatefulSetReplicasMismatch`| Fewer replicas are available than asked for, and the rollout hasn't moved for 10 minutes| Warning
`KubeDaemonSetPodsUnavailable`| A DaemonSet's pods are unavailable on some nodes| Warning
`KubeJobFailed`| A Job failed| Warning
`KubeHpaMaxedOut`| An autoscaler has run at its maximum replicas for 15 minutes| Warning
`KubePersistentVolumeFillingUp`, `KubePersistentVolumeFillingUpPredicted`| A volume is over 85% full, or is expected to fill within four days| Warning
`NodeFilesystemFillingUp`, `NodeFilesystemFillingUpPredicted`, `NodeFilesystemFilesFillingUp`| A node's filesystem is over 85% full, is expected to fill within a day, or is running out of inodes| Warning
`KubeNodeNotReady`| A node hasn't been ready for 15 minutes| Warning
`KubeNodePressure`| A node reports memory, disk or process pressure| Warning
`CPUThrottlingHigh`| A container is throttled in more than a quarter of its CPU periods for 15 minutes| Info
`TargetDown`| More than 10% of a scrape job's targets have been down for 10 minutes| Warning
`CertificateExpiringSoon`, `CertificateNotReady`| A certificate expires in under 14 days, or isn't ready| Warning
`PostgresWALArchivingFailing`| A PostgreSQL instance is failing to archive its write-ahead log| Critical

None of them is listed in the console, and none is sent to anyone: [notifications](https://getinframan.online/docs/monitor/notifications/) carry your services' own alerts alone. A connected AI assistant can list the ones firing now. [Self-healing](https://getinframan.online/docs/monitor/self-healing/) doesn't act on them: the infrastructure's watcher sees the same failures on the platform's components sooner, and tells it directly. A heartbeat alert fires all the time, to prove alerting itself works, and is never sent.

## Platform alerts

Platform alerts appear in the notification bell at the top of the console. One is raised when **a release fails** , titled like **Release 42 of shop failed**. Traffic stays on the previous revision.

Click **Acknowledge** once you've dealt with one.

When self-healing can't settle one of the platform's own components, it doesn't come to your bell. From a control plane in your own Google Cloud project it goes to the Inframan team, who run the platform for you. On Inframan's hosting it's recorded, and nobody is told. See [When a person is needed](https://getinframan.online/docs/monitor/self-healing/#when-a-person-is-needed).

A connected AI assistant can list the cluster's firing alerts and platform alerts, list every service's own alerts on an infrastructure by application and service, count the ones not yet acknowledged, acknowledge them, and start an investigation of one when you ask it to.

## Notifications

Your services' alerts can be sent by email, Slack, Google Chat, Microsoft Teams or a signed webhook. An admin sets up channels and puts them in **alert groups** under **Settings** → **Notifications** , and `inframan.yaml` names the group with `notify:`: an alert's own, else its application's. A failed release, shown in the bell, is sent nowhere by itself: a pipeline's [notify step](https://getinframan.online/docs/deploy/pipelines/#notify-people) tells people of it. An alert sends a message when it fires, and when it resolves where its group sends resolves, every message with **Start investigation**. An alert that names no group, of an application that names none, is sent to no one, and each alert's row says who it notifies. See [Notifications](https://getinframan.online/docs/monitor/notifications/). Inframan doesn't send them to PagerDuty or by SMS.
