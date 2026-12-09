# Business hours

Put an infrastructure to sleep outside the days and hours you set, and wake it on demand.

[Read on the web](https://getinframan.online/docs/optimize/business-hours/)

A non-production infrastructure is often idle at night and at weekends, but its nodes bill around the clock. **Business hours** puts an infrastructure to sleep when it isn't needed: your services and add-ons scale down, and its node pools shrink.

Business hours is off until you set it up.

## Set it up

  1. Open the infrastructure's **Settings**. **Business hours** is under **General**. The card reads as one line: **Runs around the clock.** , or the schedule, such as _Up Mon–Fri, 9:00 AM–7:00 PM, Europe/Berlin; asleep otherwise._

[![An infrastructure's Settings tab boxed, its General section showing the Business hours card](https://getinframan.online/assets/docs/steps/optimize-business-hours-1.webp)](https://getinframan.online/assets/docs/steps/optimize-business-hours-1.webp)An infrastructure's Settings tab boxed, its General section showing the Business hours card
  2. Select **Edit business hours** , then choose the days the infrastructure is up.

[![The infrastructure's Settings with the Business hours card boxed](https://getinframan.online/assets/docs/steps/optimize-business-hours-2.webp)](https://getinframan.online/assets/docs/steps/optimize-business-hours-2.webp)The infrastructure's Settings with the Business hours card boxed
  3. Set **Wakes at** , **Sleeps at** and the **Timezone** , then select **Save schedule**. **Cancel** puts back what was saved.

[![The Business hours card set to Monday to Friday, 9:00 to 19:00 in Europe/Berlin, with the days, the hours and timezone, and Save schedule boxed](https://getinframan.online/assets/docs/steps/optimize-business-hours-3.webp)](https://getinframan.online/assets/docs/steps/optimize-business-hours-3.webp)The Business hours card set to Monday to Friday, 9:00 to 19:00 in Europe/Berlin, with the days, the hours and timezone, and Save schedule boxed



### When it sleeps

The infrastructure is up during the days and hours you set, from **Wakes at** to **Sleeps at** , and sleeps outside them whether anyone is using it or not. A build or deploy that's running, or finished within the last hour, keeps it up past its stop time.

A window can't cross midnight. To cover a night shift, pick the days you mean instead.

A [maintenance window](https://getinframan.online/docs/optimize/maintenance-window/) that falls while the infrastructure sleeps wakes it for the window's length, and puts it back to sleep after.

## Wake it, or put it to sleep, now

  * **Wake now** brings a sleeping infrastructure back straight away. Outside business hours it stays up for 4 hours, then the schedule takes over again.
  * **Sleep now** puts it to sleep straight away, maintenance window or not.



The card shows the current state, and when the next change is due.

## What sleeping does

  * Everything in the cluster stops: your services and add-ons, the monitoring stack, CI/CD and the ingress gateway.
  * Every node is released, the system pool's included.
  * The ingress load balancer is deleted, and on AWS the NAT gateways too. Their addresses are kept, so DNS records and allow-lists still hold when it wakes.
  * Alerts are ignored while the infrastructure sleeps, so self-healing doesn't fight the sleep.



## What keeps running

Sleep removes the nodes your workloads use, but not everything an infrastructure is:

  * The Kubernetes control plane.
  * The reserved addresses of the load balancer and the NAT gateway, and on Google Cloud the Cloud NAT gateway itself.
  * Disks, including your databases' volumes.



A sleeping infrastructure costs much less than an awake one, but not nothing.

## With an AI assistant

A connected assistant can set business hours and wake an infrastructure, but can't put one to sleep straight away.
