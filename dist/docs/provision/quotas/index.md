# Quotas

See what your cloud project's quotas hold back on an infrastructure, what runs meanwhile, and how to ask Google for more.

[Read on the web](https://getinframan.online/docs/provision/quotas/)

Your cloud provider caps what a project may use: how many vCPUs in a region, how many load balancers, how many addresses. When Inframan would make something a quota leaves no room for, it doesn't keep trying and failing. It **holds** it: what runs meanwhile keeps running, the infrastructure checks the quota again every 15 minutes, and the thing is made once the quota has room.

Inframan never raises a quota itself. It tells you which quota, by how much, and the command that asks Google for more.

## What can be held

Kind| What| Meanwhile
---|---|---
Nodes| The on-demand nodes that Loki, Tempo, kube-state-metrics and a replica of the edge and monitoring run on, on non-production Google Cloud| They run on-demand on another machine series whose quota has room, where the class offers one (n2d, once your cloud account's setup is current); otherwise they stay on Spot nodes
Nodes| New Spot nodes of the system pool, and the nodes a new home for an application pool's services needs| What runs stays where it is
Load balancers| A load balancer Google refused for a quota: the ingress gateway's, or a store's internal one on a zero-trust infrastructure| What it serves waits for it, and the component that makes it is applied again once the quota has room. A component held so says "held by the infrastructure's quota" on the app's page

## See them

Open the infrastructure's **Settings** , then **Quotas**.

  * **Held back** lists each thing held, by kind: what it is, the quota it's short of (how much is free and how much it needs), what runs meanwhile, and since when.
  * Below, the quotas Inframan's resources depend on, each with a bar of how much is used, its state (ok, near its limit at 80% or more, full, or none granted) and what uses it. **All quotas** lists the rest.
  * **Refresh** reads the quotas again now, and makes what they held once they have room.



While something is held, the infrastructure's **Overview** says a quota is holding something back, with a link to **Quotas**.

Quotas are read on Google Cloud only for now. Reading them uses the `inframanQuotaReader` role your cloud account's setup grants (see [Permissions](https://getinframan.online/docs/provision/permissions/)); an account set up before it says so, with a link to run the setup again.

## Ask Google for more

A quota that holds something, or is near its limit, has **How to ask Google for more** : a `gcloud quotas preferences create` command for the Cloud Quotas API, with the quota's ID, its region and a preferred value of at least what's used and what's held back. Run it in your project, in Cloud Shell or anywhere `gcloud` is signed in:


    gcloud quotas preferences create \
      --service=compute.googleapis.com \
      --quota-id=CPUS-per-project-region \
      --dimensions=region=asia-south1 \
      --preferred-value=8 \
      --project=my-project


  * Who may ask: someone with the Quota Administrator role (`roles/servicemanagement.quotaAdmin`), or any role with the `cloudquotas.quotas.update` permission, on the project.
  * Google reviews a request for more and answers by email. Until it grants the request, what's held stays held.
  * A quota's ID is Cloud Quotas' name for it. The steps under the command include one that prints the ID as your project has it: use that ID if it differs.
  * You can also ask on the Console's **Quotas** page; the link is there too.



Once Google grants the request, select **Refresh** , or wait for the next check.

## With an AI assistant

A connected assistant can read the quotas and what they hold, with `get_infrastructure_quotas`, and read them again with `refresh_infrastructure_quotas`. It can't raise a quota.
