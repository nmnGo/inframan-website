# Billing

What Inframan charges for, how a bill is worked out, and where your organization's owners and admins see it.

[Read on the web](https://getinframan.online/docs/get-started/billing/)

Inframan’s standard fee follows CPU and memory **requests** from your running apps and installed add-ons. Your cloud provider bills you separately for the machines, disks and network themselves; this page is only about Inframan's own charge.

## What is charged

Standard pricing covers running workloads you deploy or install:

  * **Your applications** : every service, job and pipeline step you deploy.
  * **Add-ons** you install, such as PostgreSQL and Redis.



Pods that are waiting or have finished are excluded. Inframan’s own gateway, monitoring, and CI/CD services and cloud-provider system pods are excluded from the standard platform fee. Their infrastructure may still incur cloud charges.

A bill is priced at a price per **vCPU-month** and per **GB-month** , a month being 730 hours, so an hour costs 1/730 of the monthly price. See [pricing](https://getinframan.online/pricing/) for the published standard rates and use your Billing page to see the rates that apply to your account. What your workloads actually **used** is shown beside what they requested, for reference; it is never charged.

## See your bill

Your organization's **owners and admins** see its bill in the dashboard at [dashboard.inframan.cloud](https://dashboard.inframan.cloud), under **Billing**. Members do not.

The page shows, for the period you pick (this month, last month, or any range of days):

  * the amount for the period, any discount, and, while the month is running, an estimate for the whole month;
  * each instance, each of its infrastructures, and what each app on it requested and costs;
  * a chart of the cost day by day.



Days are UTC days. A day that is not billed, such as one before your billing started, is shown greyed out. An app Inframan does not charge you for is listed as **Included, not charged**.

**Note**

Usage for an hour arrives a few minutes after the hour ends, so the latest hour may not be on the page yet. If an instance stops reporting, the page says so: the bill is then missing hours, not lower.

## Questions about a bill

Open a ticket under **Support** in the dashboard, naming the period and the instance.
