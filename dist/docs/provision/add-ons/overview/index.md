# Add-ons

Install PostgreSQL, Redis, object storage, serverless and event-driven scaling, Grafana, LikeC4, a database client and the agent gateway into an infrastructure, and connect your services to them.

[Read on the web](https://getinframan.online/docs/provision/add-ons/overview/)

An infrastructure's **Apps** tab adds capabilities to it. Add-ons run inside your cluster, or in your cloud account in the case of Storage, so their data stays in your account, and each is monitored by the infrastructure's own monitoring stack.

## What's available

Add-on| What you get| Google Cloud| AWS
---|---|---|---
[PostgreSQL](https://getinframan.online/docs/provision/add-ons/postgresql/)| A PostgreSQL database run by CloudNativePG, with continuous backups and point-in-time restore, on a non-production infrastructure| Yes| Yes
[Redis](https://getinframan.online/docs/provision/add-ons/redis/)| A Redis instance, with optional persistence, on a non-production infrastructure| Yes| Yes
[Storage](https://getinframan.online/docs/provision/add-ons/storage/)| A Cloud Storage or S3 bucket in your account| Yes| Yes
[Knative](https://getinframan.online/docs/provision/add-ons/knative/)| Serverless scaling for web services: request-based autoscaling and scale to zero| Yes| Yes
[Agents](https://getinframan.online/docs/agents/connect-a-model/)| The agent gateway: what an infrastructure's agents call a model through, with your model connection| Yes| Yes

Also under **Add app** , one each per infrastructure:

App| What you get
---|---
**KEDA**|  Event-driven autoscaling: a service scales on a queue, a stream, a cron window or a Prometheus query, with `scaling.type: event`. See [Autoscaling](https://getinframan.online/docs/optimize/autoscaling/#services).
**Grafana**|  Dashboards over the infrastructure's own metrics, logs and traces, at an HTTPS address, with Grafana's login or your OAuth provider. Its database is kept in a bucket in your account, so an uninstall can keep it for a reinstall. Applications list their dashboards in `inframan.yaml` under `grafana_dashboards`.
**LikeC4**|  An architecture site built from the LikeC4 models your applications keep in their repositories and list in `inframan.yaml` under `likec4`, at an HTTPS address, with a password or your OAuth provider.
**DbGate**|  A web client for the infrastructure's PostgreSQL databases: browse and edit tables, run queries, import and export. It reaches only the databases whose **Database client** switch is on.

**Add app** lists these under **Open source**. The Apps tab's **Installed** view lists the gateway, CI/CD and monitoring under **Platform components** : every infrastructure has them, and they can't be removed. See [What every infrastructure includes](https://getinframan.online/docs/provision/landing-zone/).

## Install an add-on

**Choose the add-on**

Open the infrastructure's **Apps** tab, select **Add app** , and choose the add-on.

[![The infrastructure's Apps, Add app, with the PostgreSQL card boxed](https://getinframan.online/assets/docs/steps/addons-overview-1.webp)](https://getinframan.online/assets/docs/steps/addons-overview-1.webp)The infrastructure's Apps, Add app, with the PostgreSQL card boxed

**Fill in the form**

Pick the **Infrastructure** and give the add-on an **Instance name**. The name can't be changed later, and it's how services refer to the add-on. Then set its size, for example **Memory** and **Storage**.

Tier and persistence are fixed after creation.

[![The create PostgreSQL instance form with Infrastructure and Instance name, filled in as main, boxed](https://getinframan.online/assets/docs/steps/addons-overview-2.webp)](https://getinframan.online/assets/docs/steps/addons-overview-2.webp)The create PostgreSQL instance form with Infrastructure and Instance name, filled in as main, boxed[![The same form further down with the memory and CPU choice, Basic-1gb selected, and Storage, set to 10 GB, boxed](https://getinframan.online/assets/docs/steps/addons-overview-2b.webp)](https://getinframan.online/assets/docs/steps/addons-overview-2b.webp)The same form further down with the memory and CPU choice, Basic-1gb selected, and Storage, set to 10 GB, boxed

**Set up its identity, if asked**

Some add-ons need an identity in your cloud account, for example to write backups. The first time you install one, Inframan shows a script. Run it in Cloud Shell or AWS CloudShell and click **Verify**.

Until you do, the install waits and nothing is created or billed.

**Wait for it to be ready**

The instance's **Overview** tab shows its health checks once it's running.

[![A PostgreSQL instance's Overview tab with its Status card, Ready and healthy, boxed](https://getinframan.online/assets/docs/steps/addons-overview-4.webp)](https://getinframan.online/assets/docs/steps/addons-overview-4.webp)A PostgreSQL instance's Overview tab with its Status card, Ready and healthy, boxed

## Or declare one in inframan.yaml

A PostgreSQL or a Redis can also be declared in a deployment's `appstore:` section. Its release installs it, and it belongs to that deployment: it's listed on the deployment's page and deleted from the deployment. Every other add-on is installed here, once for every deployment on the infrastructure. See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/).

## Connect a service

A service reaches an add-on through a **connection** in its [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/). You choose the variable name, and Inframan fills in its value at deploy time:


    services:
      api:
        port: 8080
        connections:
          DATABASE_URL: postgres/main
          CACHE_URL: redis/cache
          UPLOADS_BUCKET: storage/uploads


The part after the slash is the add-on's instance name. Connection URLs are read from a Kubernetes Secret rather than written into the service's spec, so the password in them is never visible to someone who can only read the workload.

Connections also order your deploys: an add-on, or a service, that another service connects to is deployed first. See [Connections](https://getinframan.online/docs/deploy/connections/).

## Manage an add-on

Each add-on instance has its own page: a PostgreSQL or Redis instance with **Overview** , **Monitoring** , **Configuration** , **Backups** and **Settings** tabs, and a bucket with **Overview** , **Access** and **Settings**. Uninstalling or deleting an add-on is done from the console by an Admin. One a deployment declares can't be uninstalled here: delete it from its deployment instead (`DECLARED_BY_APPLICATION` names it).

## With an AI assistant

A connected assistant can install PostgreSQL, Redis and Storage, retry a failed install, and continue an install once you've run its setup script. It can't install the other apps, and it can't uninstall or delete an add-on.

## Limits

  * PostgreSQL and Redis are for non-production infrastructures.
  * PostgreSQL and Redis come in one tier, **Basic** : a single instance.
  * On Google Cloud, a new PostgreSQL or Redis instance is placed on the system pool, beside the platform's other components. It gets a Spot node pool of its own only when the system pool can't hold it. See [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform).
  * On AWS, PostgreSQL and Redis run on the infrastructure's system pool.
