# PostgreSQL

Run PostgreSQL in your infrastructure with continuous backups and point-in-time restore, and connect services to it.

[Read on the web](https://getinframan.online/docs/provision/add-ons/postgresql/)

The PostgreSQL add-on runs a PostgreSQL database inside your infrastructure, managed by [CloudNativePG](https://cloudnative-pg.io). It's backed up continuously to your own cloud account, and you can restore it to any point inside the retention window.

[![A PostgreSQL instance: how a service connects to it, its engine, tier and namespace, daily backups, and the switches for external access and the database client](https://getinframan.online/assets/docs/postgres.webp)](https://getinframan.online/assets/docs/postgres.webp)A PostgreSQL instance: how a service connects to it, its engine, tier and namespace, daily backups, and the switches for external access and the database client

## Install

On the infrastructure's **Apps** tab, select **Add app** , choose **PostgreSQL** and fill in:

Field| Notes
---|---
**Infrastructure**|  Where the database runs
**Instance name**|  How services refer to it, for example `main`. Can't be changed later.
**Postgres version**|  16, 17 or 18. The default is 18.
**Backup hour (UTC)**|  When the daily base backup runs. The default is 03:00.
**Memory** and **Storage**|  The database's size

[![The create PostgreSQL instance form with Postgres version and Backup hour \(UTC\) boxed](https://getinframan.online/assets/docs/steps/addons-postgresql-1.webp)](https://getinframan.online/assets/docs/steps/addons-postgresql-1.webp)The create PostgreSQL instance form with Postgres version and Backup hour (UTC) boxed

The first install asks you to run a short script that creates the identity PostgreSQL writes its backups with. Until you run it and click **Verify** , nothing is created.

## Declare it in inframan.yaml

A deployment can declare a PostgreSQL of its own in its `appstore:` section instead. Its release installs it, waits until it's ready, then deploys the services that connect to it:


    appstore:
      main:
        app: postgres
        version: "18"
        instance_type: basic-1gb
        storage_gi: 20
        backup_hour_utc: 2
    services:
      api:
        port: 8080
        connections:
          DATABASE_URL: postgres/main


It belongs to that deployment. It's deleted from the deployment, with **Delete…** , never uninstalled from the app store, and deleting it can keep its backups and its password: its database goes either way, and each backup still expires 90 days after it was taken. While they're kept, no new PostgreSQL of that name can be made on the infrastructure. See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/#removing-an-item).

## Connect a service


    services:
      api:
        port: 8080
        connections:
          DATABASE_URL: postgres/main


`DATABASE_URL` receives a URL of the form:


    postgresql://<user>:<password>@<host>.svc.cluster.local:<port>/<database>?sslmode=require


The connection requires TLS. The database is reachable only from inside the cluster, unless you open its **External access** on the instance's **Overview** tab.

## A database per application

Turn on **A database per application** when you install a basic PostgreSQL to share it between applications safely. Each application that connects to it gets a database and a login of its own when it's first released: it owns its own database only, can't connect to any other, and may hold a quarter of the database's connections. Its `DATABASE_URL` names its own database.

  * Applications already connected when you turn this on keep using the shared database, and an application with a database of its own keeps it if you turn it off. A connected AI assistant switches it with `set_postgres_database_per_application`.
  * Deleting an application forever drops its database unless you choose to keep it, which lists it under [kept data](https://getinframan.online/docs/deploy/deleting-resources/#kept-data).
  * Backups cover every application's database.



## Backups

  * **Continuous:** every change is archived as it's written, through PostgreSQL's write-ahead log.
  * **Daily:** a full base backup at the backup hour you chose.
  * **Retention:** 7 days.
  * **On demand:** click **Back up now** on the **Backups** tab.



Backups are stored in your cloud account.

## Restore

A restore never overwrites your database. It creates a **new** PostgreSQL instance on the same infrastructure, so the original stays exactly as it was until you decide what to do with it.

  1. Open the instance and select the **Backups** tab.

[![A PostgreSQL instance's page with the Backups tab boxed](https://getinframan.online/assets/docs/steps/addons-postgresql-2.webp)](https://getinframan.online/assets/docs/steps/addons-postgresql-2.webp)A PostgreSQL instance's page with the Backups tab boxed
  2. Choose to restore, then pick what to **Recover to** : a backup, or a **Point in time** within the retention window.

[![The Backups tab's history with the newest completed backup's Restore button boxed](https://getinframan.online/assets/docs/steps/addons-postgresql-3.webp)](https://getinframan.online/assets/docs/steps/addons-postgresql-3.webp)The Backups tab's history with the newest completed backup's Restore button boxed [![The restore form with Recover to, set to a specific moment, and Point in time boxed](https://getinframan.online/assets/docs/steps/addons-postgresql-3b.webp)](https://getinframan.online/assets/docs/steps/addons-postgresql-3b.webp)The restore form with Recover to, set to a specific moment, and Point in time boxed
  3. Name the new instance and create it.

[![The restore form with Instance name, filled in as main-restored, and Create instance boxed](https://getinframan.online/assets/docs/steps/addons-postgresql-4.webp)](https://getinframan.online/assets/docs/steps/addons-postgresql-4.webp)The restore form with Instance name, filled in as main-restored, and Create instance boxed
  4. Point your services at the new instance by changing their connection, for example `DATABASE_URL: postgres/main-restored`, and deploy.

[![A service's Variables tab with its DATABASE_URL connection to a PostgreSQL instance boxed](https://getinframan.online/assets/docs/steps/addons-postgresql-5.webp)](https://getinframan.online/assets/docs/steps/addons-postgresql-5.webp)A service's Variables tab with its DATABASE_URL connection to a PostgreSQL instance boxed



## Monitoring

The instance's **Monitoring** tab charts capacity, throughput, connections and resources. The **Overview** tab runs health checks for:

  * The database being down.
  * Connections close to the limit.
  * Transaction ID wraparound risk.



A connected AI assistant can read 16 PostgreSQL metrics by name, including `connections`, `cache_hit_rate`, `database_size`, `deadlocks`, `replication_lag` and `longest_transaction`.

## Limits

  * PostgreSQL is for non-production infrastructures.
  * One tier, **Basic** : a single PostgreSQL instance.
  * On Google Cloud, a new database is placed on the system pool, beside the platform's other components, and gets a Spot node pool of its own only when the system pool can't hold it. See [How Inframan places the platform](https://getinframan.online/docs/provision/node-pools/#how-inframan-places-the-platform). When a node is reclaimed, the database restarts on a new one from its persistent volume.
  * Importing an existing database from a dump isn't available on AWS.
