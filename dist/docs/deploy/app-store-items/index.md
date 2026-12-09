# App store items in inframan.yaml

Declare the PostgreSQL and Redis a deployment runs with in its inframan.yaml. Its release installs them and waits for them, and they belong to the deployment.

[Read on the web](https://getinframan.online/docs/deploy/app-store-items/)

A deployment's file can declare the PostgreSQL and Redis it runs with, in its `appstore:` section. Its release installs each one the infrastructure doesn't have yet, waits until it's ready, and only then deploys the services that connect to it. An item declared there belongs to its deployment: it's listed on the deployment's page, and no other deployment's file can declare it.


    version: v1
    application: shop
    appstore:
      main:                       # its services connect to it as postgres/main
        app: postgres
        version: "18"
        instance_type: basic-256mb
        storage_gi: 10
      sessions:                   # and to this one as redis/sessions
        app: redis
        memory: 512mb
    services:
      api:
        port: 8080
        connections:
          DATABASE_URL: postgres/main
          REDIS_URL: redis/sessions


The section works the same in a repository's `inframan.yaml` and in an images deployment's manifest. In a file of several deployments, each section under `applications:` declares its own. A chart deployment declares none: its chart is what it runs, so install a database from the app store and give the chart its address in its values.

## Two ways to have one

| Installed from the app store| Declared in `appstore:`
---|---|---
Made by| A person, on the infrastructure's **Apps** tab, or an assistant's `install_addon`| The release of the deployment that declares it
Belongs to| The infrastructure: any deployment on it can connect| The deployment whose file declares it
Changed| On its own page| On its own page. The file creates it, and never changes it
Removed| By uninstalling it, on its page| By **Delete…** on the deployment
Deployment deleted| It stays| It stays, with its data, as an install of the app store's
Connected to as| `postgres/<name>` or `redis/<name>`| The same

Either way it's the same add-on, with the same operator, backups and monitoring. See [PostgreSQL](https://getinframan.online/docs/provision/add-ons/postgresql/) and [Redis](https://getinframan.online/docs/provision/add-ons/redis/).

## The fields

Each key under `appstore:` is an item's **name** : what its connections say, as in `postgres/main`. A name is lower-case letters, digits and hyphens, at most 53 characters, and one of a kind for its app on the infrastructure. It becomes part of the install's namespace, so it can't change.

**app · string**

`postgres` or `redis`. Every other app of the store is refused here, and the refusal says where it comes from instead: Grafana, KEDA, Knative, LikeC4, pgweb and Agents are installed once per infrastructure, for every deployment on it, from the app store; a storage bucket is installed from the app store and connected as `storage/<name>`; and the gateway, Monitoring and CI/CD are part of every infrastructure.

**tier · string**

`basic`, the only tier there is. You can leave it out.

### PostgreSQL

**version · string**

The major version: `"16"`, `"17"` or `"18"`.

**instance_type · string**

Its memory and CPU: `basic-256mb`, `basic-1gb` or `basic-4gb`. Unset, `basic-256mb` on a non-production infrastructure and `basic-1gb` on a production one.

**storage_gi · integer**

Its disk, in GiB, from 1 to 1000. Unset, the tier's default.

**backup_hour_utc · integer**

The hour of the day, 0 to 23 in UTC, its daily base backup runs.

### Redis

**memory · string**

How much data it holds, such as `512mb`, `1gb` or `2gb`, or in Kubernetes' units, such as `512Mi`. Its pod is sized a quarter above that. Unset, the tier's default.

**persistence · boolean**

Whether its data is kept on a disk that outlives its pod. Off is cheaper for a pure cache, which then comes back empty after a restart. It can't change once the item is installed.

A Redis's disk is its tier's own, so `storage_gi` is a PostgreSQL's field alone.

Each field belongs to one app, and a field of the other app is refused, as is a key no item takes. An item is made once from its file, so a misspelt key or a disk written as `0` would otherwise be read as unset, and the item made at its default for good. The release then checks the version, the instance type and the sizes against what the infrastructure offers, before it installs anything.

## Who owns an item

A declaration is matched with the install of that app and name on the infrastructure:

On the infrastructure| The release
---|---
No such install| Installs it, owned by this deployment.
One this deployment declared| Goes on: the item is there already.
One another deployment declared| Stops with `APPSTORE_NAME_TAKEN`, naming the deployment that owns it. Choose another name.
One installed from the app store| Stops with `APPSTORE_NOT_DECLARED_HERE`. Take it out of `appstore:` and connect to it with `connections:`, as to any add-on.

A file can't take over an install made in the app store yet.

## What a release does

A release whose file declares an item makes sure it's there before anything else:

  1. After its checks, and before anything is built, it wakes the infrastructure if it's asleep.
  2. It creates each item that's missing, with the checks the app store's install makes: the infrastructure's Secret Manager, which keeps the item's password, the cloud account's grants, and the item's identity in your cloud account.
  3. It installs the item and waits until it's ready, a few minutes for a new database. An install that's already under way is waited for, not started again.
  4. Then it builds and deploys as every release does, and a service that connects to the item gets its connection URL.



An item that's installed and ready already costs the release nothing. A release that brings back an earlier one, such as a rollback or a replay, installs nothing: it reads an earlier file.

A release that can't have its items stops before anything is built, with one of these codes:

Code| Why| What to do
---|---|---
`APPSTORE_INVALID`| The infrastructure doesn't offer what an entry asks for: an instance type, a version or a size, or an app it can't run| Correct the entry, and release again
`APPSTORE_NAME_TAKEN`| Another deployment's file declares an item of that app and name| Choose another name
`APPSTORE_NOT_DECLARED_HERE`| An item of that app and name was installed from the app store| Take it out of `appstore:`, and connect to it with `connections:`
`APPSTORE_NEEDS_SETUP`| The item waits for its identity in your cloud account| Run its setup, below, and release again
`APPSTORE_DIFFERS`| The file asks for something other than what the item runs| See below
`APPSTORE_UNINSTALLING`| The item is being uninstalled| Wait until it's gone: the next release installs a new one
`APPSTORE_INSTALL_FAILED`| Its install failed| Read why on the item's page. The next release tries it again
`APPSTORE_BACKUPS_KEPT`| A deleted PostgreSQL of that name kept its backups on the infrastructure, in the bucket a new one would archive to| Delete the kept backups first, or choose another name

### When an item needs its setup

On Google Cloud every PostgreSQL and Redis needs an identity in your cloud account before its pod exists, and Inframan can't create it for you. The first time a release meets an item that needs one, it stops with `APPSTORE_NEEDS_SETUP`, naming the item and linking its setup:

  1. Open the link, run the script it shows in Cloud Shell, and click **Verify**.
  2. Release again. The item was kept, held with what the file asked for, and this release carries on with its install.



One setup covers every later item of the same app on that infrastructure: a second PostgreSQL needs none, and a first Redis needs its own.

### When a declaration differs from what runs

A file creates an item, and never changes it. A release whose file asks for something other than what runs, such as another app, another version, another disk size, another instance type or another amount of memory, stops with `APPSTORE_DIFFERS`, naming the difference. Make the change on the item's own page, under the infrastructure's **Apps** tab, then write the file to say what runs.

## On the deployment's page

The deployment's **Overview** lists the items its file declares, each with its status, such as installing, ready, awaiting setup or failed, and a link to its own page under the infrastructure's **Apps** tab: **Overview** , **Monitoring** , **Configuration** , **Backups** and **Settings** , as for any add-on.

## Removing an item

An item is removed the way a service is: with **Delete…** on the deployment, never by taking it out of the file. A release whose file no longer declares an item the deployment owns stops with `RELEASE_WOULD_DELETE`, naming it, as in "main (a Postgres)". See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).

  * **The Delete dialog lists the deployment's items** after its services, each with its type and its data. Tick one, and the pull request takes it out of `appstore:`, the whole section with its last item.
  * **A PostgreSQL** can keep its backups and its password, which is chosen to begin with. Its database goes either way. What's kept is listed under **Kept data** , until you delete it there, and each backup still expires 90 days after it was taken. While a PostgreSQL's backups are kept, no new PostgreSQL of that name can be made on the infrastructure, since it would archive into their bucket: delete them first, or choose another name.
  * **A Redis** keeps nothing: it's a cache, and its data goes with it.
  * **The release deletes it.** The release that merging the pull request starts deletes the services the deletion names first, then uninstalls each item, waking the infrastructure if it's asleep and waiting for the uninstall. An uninstall that fails stops the release with `APPSTORE_REMOVAL_FAILED`, and the next release tries it again.
  * **A service that still connects to it** stops that release with `SERVICE_STILL_CONNECTED`: take the connection out of the file too, or tick the service in the same deletion.



The app store refuses to uninstall an item a deployment declared (`DECLARED_BY_APPLICATION`), and names the deployment to delete it from. Read through the API, each install says which deployment declares it, as `application_name`. A deactivated deployment's items keep running and stay its.

Deleting the deployment itself, with **Delete forever** , deletes none of its items: each stays, with its data, as an install of the app store's, and is uninstalled from there.

## Configuration pull requests keep the section

A pull request Inframan opens for a change you make in the console edits only the lines that change, so `appstore:` stays as you wrote it. For a repository with no `inframan.yaml`, the file Inframan writes includes the deployment's declared items.

## With an AI assistant

An assistant declares an item by changing the file, as for any change to it. `list_declared_appstore_items` lists a deployment's declared items, each with its install's status and what the file declares, and `get_app_metric` reads an item's metrics, as for any add-on.

## Not available yet

  * Apps of the store other than PostgreSQL and Redis.
  * Taking over an install made in the app store.
  * Changing an item from its file. A larger disk and another instance type are next.
  * Restoring a deleted PostgreSQL from the backups it kept. They can only be deleted.
  * Keeping a Redis's data when it's deleted.
