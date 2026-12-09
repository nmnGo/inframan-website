# Redis

Run Redis in your infrastructure and connect services to it.

[Read on the web](https://getinframan.online/docs/provision/add-ons/redis/)

The Redis add-on runs a Redis instance inside your infrastructure, for caching, queues and session storage.

## Install

On the infrastructure's **Apps** tab, select **Add app** , choose **Redis** and fill in the **Infrastructure** , an **Instance name** such as `cache` (it can't be changed later), and its **Memory**. Choose whether to turn on **persistence** , which keeps the data on a volume across restarts.

On Google Cloud, the first install asks you to run a short script that creates Redis's identity. Until you run it and click **Verify** , nothing is created.

## Declare it in inframan.yaml

A deployment can declare a Redis of its own in its `appstore:` section instead. Its release installs it, waits until it's ready, then deploys the services that connect to it:


    appstore:
      cache:
        app: redis
        memory: 512mb
        persistence: false
    services:
      api:
        port: 8080
        connections:
          REDIS_URL: redis/cache


It belongs to that deployment, and is deleted from it with **Delete…**. A Redis keeps nothing when it's deleted: it's a cache. See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/).

## Connect a service


    services:
      api:
        port: 8080
        connections:
          REDIS_URL: redis/cache


`REDIS_URL` receives a URL of the form:


    redis://:<password>@<host>.svc.cluster.local:<port>


Redis requires its password, and is reachable only from inside the cluster unless you open its **External access** on the instance's **Overview** tab.

## Monitoring

The instance's **Monitoring** tab charts memory, throughput, connections and persistence. The **Overview** tab runs health checks for:

  * The instance being down.
  * Memory use above 80%.
  * A replication link that's down.
  * Clients above 90% of the limit.



A connected AI assistant can read 22 Redis metrics by name, including `ops_per_second`, `cache_hit_rate`, `memory_used_percent`, `evicted_keys` and `connected_clients`.

## Limits

  * Redis is for non-production infrastructures.
  * One tier, **Basic** : a single Redis instance.
  * Redis has no backups. Use persistence for data that should survive a restart, and keep anything you can't lose in [PostgreSQL](https://getinframan.online/docs/provision/add-ons/postgresql/).
