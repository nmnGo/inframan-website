# Maintenance window

Choose when Inframan may restart its own components to save money, and keep those restarts out of the hours your infrastructure serves traffic.

[Read on the web](https://getinframan.online/docs/optimize/maintenance-window/)

Some savings cost a restart. Packing an infrastructure onto fewer nodes moves its workloads, and moving one of the platform's stores, such as Prometheus or Loki, restarts it. A **maintenance window** is when such moves may happen: a few hours on the days you choose, when a restart disturbs nobody.

An infrastructure has no maintenance window until you set one.

## What waits for the window

The window governs the moves Inframan makes on a non-production Google Cloud infrastructure, where it [places the platform and your services](https://getinframan.online/docs/provision/node-pools/#node-classes-on-non-production-google-cloud) on the machines that cost least.

| Without a window| With a window, outside it| In the window
---|---|---|---
Moves made only to save money: packing onto fewer nodes, emptying a node pool, moving to a cheaper machine| Made as Inframan finds them| Wait for the window| Made
Moving Prometheus, AlertManager, Loki or Tempo to save money| Never made by Inframan alone| Wait for the window| Made
Repairs: a node pool that's full, a Spot node about to be reclaimed, workloads that must run on on-demand nodes| Made at once| Made at once| Made at once

A move that waits is listed on the infrastructure's **Incidents & actions** tab as held until the maintenance window, with when it next opens. **Apply** makes it now.

On a production infrastructure, and on AWS, nothing waits for the window yet. You can still set one, for the maintenance that will.

## Set it up

  1. Open the infrastructure's **Settings**. **Maintenance window** is under **General** , below **Business hours**. With no window, the card says so: optimizations that restart platform components wait for one, and repairs never wait.
  2. Select **Add maintenance window**.
  3. Choose the days it opens, when it opens, how long it stays open (1 to 12 hours) and the timezone. It starts in the business hours' timezone. A window may run past midnight.
  4. Select **Save window**.



The card then shows the window, when it next opens, and what it does on this infrastructure. **Edit** changes it, and **Remove** takes it away.

### A window while the infrastructure serves traffic

Inframan asks once more before it saves a window that falls inside the infrastructure's [business hours](https://getinframan.online/docs/optimize/business-hours/), the hours it serves traffic. In such a window platform components may restart while people use the infrastructure:

  * on non-production, a store that runs a single replica, Loki or Tempo, is down while it moves to another node; Prometheus and AlertManager keep a replica serving;
  * on production, the platform runs its components as replicas, and the others keep serving while one moves.



Select **Continue** to save it anyway. An infrastructure that runs around the clock serves traffic at every hour, so every window asks.

### A window while the infrastructure sleeps

A window that falls while business hours have the infrastructure asleep wakes it for the window's length, so the moves can happen, and puts it back to sleep after. The card says so. **Sleep now** still puts the infrastructure to sleep straight away, window or not.

## With an AI assistant

A connected assistant can read an infrastructure's maintenance window, with `get_maintenance_window`, but can't set it: the window is a promise that restarts are fine then, which only someone who knows the infrastructure's traffic can make.
