# Self-healing

How Inframan keeps the platform it runs for you healthy: a watcher sees a failure as it happens, Inframan finds the root cause, sizes the fix from what the container used, applies it in place where it can, and escalates what it can't settle.

[Read on the web](https://getinframan.online/docs/monitor/self-healing/)

Inframan runs a set of platform components in every infrastructure: the ingress gateway, cert-manager, the monitoring stack, and the platform apps you install, such as Knative and Grafana. It also keeps them healthy for you. When one of them runs out of memory, is starved of CPU, crashes or goes missing, Inframan fixes it without waiting for a person.

## How it works

Diagram notation


    flowchart LR
      A[The watcher sees a failure] --> B[Inframan records the incident]
      B --> C[Find the root cause]
      C --> D{Acted on already?}
      D -- No --> E[Size the fix and apply it]
      D -- Yes, waiting --> G[Wait for it to take effect]
      D -- Three times this episode --> F[Escalate]


  1. A watcher in Inframan's workers follows every platform workload of each infrastructure through the cluster's API, and reports a failure as it happens:
     * a container killed for running out of memory, about a second after the kill;
     * a crash loop, or an image that can't be pulled;
     * a pod no node takes for two minutes;
     * a pod that runs but fails its readiness check for two minutes;
     * a workload that should have pods and has none;
     * a container's memory near its limit, or its CPU throttled;
     * a container using well above what it reserves, on average over fifteen minutes.
  2. Reports that arrive together are handled together, one component at a time. While anything else is working on the component's app, such as an install or an upgrade, self-healing waits for it to finish.
  3. Inframan works out the **root cause** before acting. A component that keeps crashing because it runs out of memory needs more memory, not a restart, so a crash loop that follows an out-of-memory kill in the last 15 minutes is treated as a memory problem. Of several causes it acts on the deepest: a pod can't run out of memory if its image never pulled.
  4. A failure it has already acted on waits a few minutes for the fix to take effect, unless it shows something newer, such as another out-of-memory kill after the raise.



The alerts on the [Alerts](https://getinframan.online/docs/monitor/alerts/) view are your services' own, for you to read, and are sent to the [alert group](https://getinframan.online/docs/monitor/notifications/) each names, or its application's. Self-healing doesn't act on them, since it changes only the platform's components (see [Your own services](https://getinframan.online/docs/monitor/self-healing/#your-own-services)), nor on the cluster's own alert rules: the watcher sees the same failures sooner.

## What it fixes

Problem| Fix
---|---
Out of memory, or memory near its limit| Raise the memory limit to the most the container used, plus a quarter
CPU throttled| Raise the CPU limit by how much of the time it was throttled
Using well above its reservation for fifteen minutes| Raise the reservation to what it used
Image can't be pulled, or no pods| Apply the component again
Running but not ready, with nothing to explain it| Restart that pod
Crash loop, or no node takes a pod, with nothing to explain it| [Escalate](https://getinframan.online/docs/monitor/self-healing/#when-a-person-is-needed) at once

A container killed for running out of memory is taken to have reached its limit, since a spike that kills in seconds can fall between measurements.

Every fix is sized from a measurement, never by a fixed step, and never past the room of the largest node the component can run on. Raising a limit leaves the reservation alone: only what a container actually uses moves its reservation.

### How a fix is applied

The new values are saved first, so every pod made from now on starts with them. Then:

  * **In place** , where the cluster can resize a running pod: the container gets its new resources without restarting.
  * **Rolled out** , where it can't: a Deployment starts its new pod before the old one stops, and a StatefulSet replaces one pod at a time, so a component that runs replicated keeps serving throughout.
  * A component that keeps crashing is restarted from its new settings at once, rather than left to wait out its back-off.



A component whose install or upgrade failed while its workload was broken is applied again once the workload is healthy, so it doesn't stay marked failed.

[![Incidents & actions: requested against used memory and CPU, with a line for each thing the actor, Karpenter or the optimizer did, and a table of what was done and what waits for you](https://getinframan.online/assets/docs/incidents.webp)](https://getinframan.online/assets/docs/incidents.webp)Incidents & actions: requested against used memory and CPU, with a line for each thing the actor, Karpenter or the optimizer did, and a table of what was done and what waits for you

## When a person is needed

A failure comes in episodes. An episode lasts while the failure keeps being reported, and ends after an hour with no report of it. If three fixes of the same kind in one episode haven't settled it, the next report is escalated instead of fixed again.

What self-healing can't explain or size is escalated at once: a crash loop with no cause it can see, a pod no node takes with nothing to blame, or a raise with no room left on any node.

Where an escalation goes depends on where your control plane runs:

  * **In your own Google Cloud project:** it goes to the Inframan team, who run the platform for you, not to your console's notification bell.
  * **Hosted by Inframan:** it's recorded, and nobody is told.



Either way, self-healing then leaves that failure alone while its episode lasts, so it never fights a person working on it. An [agent](https://getinframan.online/docs/agents/runs-and-triggers/#events) that runs on `actor_escalated` starts on every escalation, wherever it goes.

Infrastructures that are asleep don't act on failures. See [Business hours](https://getinframan.online/docs/optimize/business-hours/).

## Your own services

Self-healing changes only the platform's components. Your services keep the resources you set in `inframan.yaml`, so a change to them is always one you made, and Redis and PostgreSQL keep the size of the tier you chose. What protects your services:

  * Kubernetes restarts a container that crashes or fails its liveness probe.
  * [Autoscaling](https://getinframan.online/docs/optimize/autoscaling/) adds replicas under load.
  * On Google Cloud, the optimizer recommends requests close to what each service uses, applied by a pull request you open. See [Right-sizing](https://getinframan.online/docs/optimize/right-sizing/#recommendations-for-your-services).
  * A release that fails keeps traffic on the previous revision and raises a platform alert. See [Revisions and traffic](https://getinframan.online/docs/deploy/revisions/).
  * An alert you write for a service, on its restarts or its memory, says when it's crashing or running out of memory, so you can raise its limits, and its [alert group](https://getinframan.online/docs/monitor/notifications/) is told. **Start investigation** on the alert asks the platform's investigator why. See [Custom alerts](https://getinframan.online/docs/monitor/custom-alerts/) and [Investigations](https://getinframan.online/docs/monitor/investigations/).
