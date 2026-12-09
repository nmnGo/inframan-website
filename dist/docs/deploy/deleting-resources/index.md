# Deleting resources and kept data

A file adds and never removes. Delete a deployment's services, agents, PostgreSQL and Redis in the console, choose the data to keep, and find what was kept.

[Read on the web](https://getinframan.online/docs/deploy/deleting-resources/)

A release creates whatever its file declares and the deployment doesn't have yet: a service, an agent, an image, a PostgreSQL or a Redis. It never deletes anything. To delete something, use **Delete…** on the deployment: you choose what goes and which data to keep, Inframan opens a pull request that takes it out of `inframan.yaml`, and the release that merging it starts deletes exactly what you chose.

## A release never deletes

When a deployment's file no longer declares something the deployment runs, a service, an agent, or a PostgreSQL or Redis under `appstore:`, its release stops before anything is built or changed, with `RELEASE_WOULD_DELETE`:

> inframan.yaml no longer declares backend-worker (a worker) and main (a Postgres). A release never deletes what a deployment runs. To delete them, use Delete on the deployment; to keep them, put them back in inframan.yaml.

Where a deletion of one of them already waits for its pull request, the refusal says so too: "The deletion of backend-worker waits for pull request #41 to merge."

  * **The whole release stops.** Nothing of it ships, not even the changes to services it would have kept, so the deployment goes on running what it ran.
  * **It's shown where you'll look.** The deployment's page has a banner, "The release of abc1234 stopped", saying what the file no longer declares, with **Delete it…** or **Delete them…**. Its **Activity** tab records the stopped release (`release_would_delete`), naming each item and the commit.
  * **Two ways on.** Put the items back in the file and push, or click **Delete them…** , which opens the Delete dialog with them ticked. Its branch step then says **Approve the deletion** : where the branch you choose no longer declares them, the deletion is approved at once, with nothing to merge, and Inframan releases the branch as a push to it would. That release deletes them. Where the branch still declares them, a pull request removes them first. The next release that passes takes the banner away.
  * **Every file is held to it.** A file of several deployments is held section by section, and a deployment released to several infrastructures is held on each of them.
  * **A release that runs an earlier file deletes nothing, and isn't stopped.** A replay of a release, a reactivation on the images that last ran, and a release the platform makes itself run what an earlier release ran, and leave running whatever that file doesn't mention.
  * **An images deployment** is held to it as its manifest is saved: a version that no longer declares a service, an agent or an app store item the deployment runs is refused with the same code, its sentence naming the manifest, before it's kept. A service that never ran can be taken out.



## Delete from the console

**Open the Delete dialog**

On the deployment's **Settings** → **Danger zone** , click **Delete…** , above **Deactivate** and **Delete forever**. Or choose **Delete…** on a service in the **Overview** 's list of services, which opens the dialog with that service ticked.

**Tick what to delete**

The dialog lists the deployment's services and agents, then the PostgreSQL and Redis its file declares, each with its type and the data it holds, such as "Worker · 10 GiB disk" or "Postgres · 10 GiB database and its backups". Tick one or several. With every service ticked, **Continue** is held, since that's the deployment itself: "That is every service shop runs". A PostgreSQL or a Redis is never the last thing a deployment runs. Something that can't be deleted says why under it, and its box can't be ticked. See [What stops a deletion](https://getinframan.online/docs/deploy/deleting-resources/#what-stops-a-deletion).

**Choose the data to keep**

Under each ticked item that holds data you can keep, choose whether to keep it or delete it. Keep is chosen to begin with. A Redis's data can't be kept, which is said under it once it's ticked. See [What can be kept](https://getinframan.online/docs/deploy/deleting-resources/#what-can-be-kept). A line under the list says what the deletion does, such as "Deletes 2 services; keeps backend-worker's 10 GiB disk."

**Confirm**

When any data would be deleted, type the deployment's name to confirm, since nothing brings it back. Then click **Continue**.

**Choose the branch**

**Delete through a pull request** asks the branch it merges into, under **Merge into** : **Last release** , the branch the deployment's last release was built from, comes first where it isn't the default branch, then **Default branch** and **Other branch**. Click **Open pull request into** the branch. See [Branches](https://getinframan.online/docs/deploy/branches/#choosing-a-branch-for-a-pull-request). Inframan opens the pull request, in a new tab, and the deployment's page shows the deletion in a banner.

**Merge it**

Review the pull request and merge it. The deletion is then approved, and the next release, the one the merge starts, deletes exactly what you chose and keeps what you chose to keep. Until it merges, nothing is deleted. See [What the release does](https://getinframan.online/docs/deploy/deleting-resources/#what-the-release-does).

An images deployment has no pull request. Its dialog says **Delete and release** : the manifest's next version, without what you ticked, is kept and released at once, and that release deletes it.

A chart deployment's resources are its chart's own, and an agent deployment is its agent, so neither has **Delete…** : deactivate or delete the deployment itself. See [Manage deployments](https://getinframan.online/docs/deploy/manage-applications/).

### An example

In this deployment, `backend-worker` keeps its jobs on a disk of its own and its reports in a PostgreSQL of its own, `reports`, and `docs-keeper` is an agent that runs on merges:


    version: v1
    application: shop
    appstore:
      reports:
        app: postgres
        storage_gi: 10
    services:
      api:
        port: 8080
      backend-worker:
        type: worker
        start_command: node dist/worker.js
        scaling: {type: "off", min_replicas: 1}
        storage: {size: 10Gi, path: /var/lib/jobs}
        connections:
          DATABASE_URL: postgres/reports
      docs-keeper:
        type: agent
        agent:
          instructions: agents/docs-keeper/AGENT.md
          on:
            - event: pull_request_merged
              branch: main


Pushing the file without `backend-worker`, `reports` and `docs-keeper` stops its release. Instead, tick all three in the Delete dialog, and keep `backend-worker`'s disk and `reports`'s backups and password. The pull request takes the two services out of `services:` and `reports` out of `appstore:`, which goes with its last item, and leaves `api` as it was. When it merges, its release deletes the worker and keeps its 10 GiB disk, deletes the agent with its runs, then uninstalls `reports` and keeps its backups and password. The disk and the backups are both listed under **Kept data**.

## The pull request

Inframan edits `inframan.yaml` on the branch you chose, in place: it takes each ticked service or agent out of this deployment's `services:`, and each ticked PostgreSQL or Redis out of its `appstore:`, with the comment just above each and those inside it, and leaves every other line and comment as it was, other deployments' sections included. An `appstore:` whose last item goes is taken out whole. It's titled "Inframan: delete backend-worker, docs-keeper and reports", and its description says what it deletes, what each loses and keeps, and that merging it releases the deployment and that release deletes them, while closing it without merging deletes nothing. It's opened from a branch of its own, `inframan/config-delete-<deployment>-<time>`, whose push releases nothing.

  * Like every configuration pull request, it holds the deployment's other console changes while it's open.
  * A branch with no `inframan.yaml`, a file that doesn't parse or doesn't declare the deployment, a file that declares an item's name as another app than the deployment runs, and a file Inframan can't edit in place are refused with `FILE_NOT_EDITABLE`, said in the branch step, where you can choose another branch. For the last, take the items out by hand and delete again: a deletion never writes the file out whole.
  * A file released to several infrastructures, one deployment of its name on each, makes one pull request and a deletion for each of them.
  * Whether you merge, squash or rebase, the merge counts.



## While it waits

While a deletion waits, the deployment's page says so in a banner, titled "Deleting backend-worker, docs-keeper and reports":

Status| The banner says
---|---
**Pending**|  "Waiting for PR #41 to merge. Other changes to inframan.yaml wait for it too."
**Approved**|  "Approved: PR #41 merged, and they are deleted at the next release of main."

**Cancel** , on the banner, cancels the deletion and closes its pull request. Closing the pull request without merging it cancels the deletion too, and so does cancelling it as a configuration pull request. A cancelled deletion deletes nothing. Cancelling an approved one, after its pull request merged, leaves a file that no longer declares what it named: the next release stops with `RELEASE_WOULD_DELETE`, until you put them back in the file or delete them again. **Cancel** asks you to confirm, with **Cancel the deletion** or **Keep it** , and says which it leaves: nothing deleted, or, once the pull request has merged, a release that stops. If the pull request couldn't be closed, it says so: close it on GitHub.

Once a release has deleted everything a deletion names, the deletion is **applied** and its banner goes. The deployment's **Activity** tab records each step: the pull request opened, approved or cancelled, and what was deleted and kept.

## What the release does

The release that merging the pull request starts deletes what the deletion names, and nothing else:

  1. Each service and agent goes, with its history. An agent's triggers go first, and its runs, conversations and usage with it. A service's disk is deleted, or kept and listed under **Kept data**.
  2. Then each PostgreSQL and Redis is uninstalled. The infrastructure is woken first if it's asleep, and each uninstall is waited for. A PostgreSQL whose data you kept leaves its backups and password in your cloud account, listed under **Kept data**.
  3. Then it builds and deploys what the file still declares, as every release does.



Two things stop it:

Code| Why| What to do
---|---|---
`SERVICE_STILL_CONNECTED`| A service still connects to what's deleted: one of this deployment's, by the file being released, or another deployment's, by what it last released| Remove the connection from the file as well, or put the deleted item back
`APPSTORE_REMOVAL_FAILED`| A PostgreSQL's or a Redis's uninstall failed, or didn't finish in time: "main (a Postgres) was not uninstalled: …. The next release tries again."| Read why on the item's page under the infrastructure's **Apps** tab. The next release tries it again

What was deleted before a stop stays deleted, and the deletion stays approved until the next release deletes the rest.

## What stops a deletion

Under the item| Why| What to do
---|---|---
Another deployment connects to it| A service of another deployment has a connection to it (`CONNECTED_FROM_OUTSIDE`)| Release that deployment without the connection first
A service of this one connects to it| Deleting it alone would leave that service's connection pointing nowhere| Tick that service too, or remove its connection first
A deletion names it already| Another deletion is pending or approved (`DELETION_PENDING`)| Cancel that one, or wait for its release
It is every service it runs| Deleting every service is deleting the deployment (`LAST_RESOURCE`)| Deactivate or delete the deployment instead

While a configuration pull request of the deployment is open, no deletion can be opened (`CONFIG_PR_OPEN`): merge it or close it first. The dialog links it.

## What can be kept

Ticked item| Keeping its data keeps| Deleting its data deletes
---|---|---
A service with `storage:`| Its disk, in the deployment's namespace| Its disk
A PostgreSQL| Its backups and its password, in your cloud account. Its database goes either way| Its database, its backups and its password
A Redis with persistence| Nothing: it's a cache, and offers no choice| Its volume
A Redis without persistence| Nothing: it holds nothing on disk| —
An agent| Nothing: its conversations, runs, usage and approvals go with it| —
A service with no disk| Nothing to keep| —
An application's database on a shared PostgreSQL, when the application is deleted forever| Its database and its login, in the PostgreSQL (`keep_databases`)| Its database and its login

Deleting data is a person's choice, made in the console. A connected AI assistant can open a deletion only when it keeps the data of every item it deletes, so it can't delete a Redis with persistence at all.

## Kept data

What a deletion keeps is listed, so it's never forgotten, or billing unseen:

  * On the deployment's **Settings** → **Danger zone** , under **Kept data** : what its own deletions kept.
  * On the infrastructure's **Settings** → **Danger zone** : everything kept on the infrastructure, a deleted deployment's too, each naming its deployment.



Each entry says what it is, a disk, a PostgreSQL's backups and password, or an application's database on a [PostgreSQL shared by applications](https://getinframan.online/docs/provision/add-ons/postgresql/#a-database-per-application), with its name, its size and when it was kept. Deleting an application's kept database drops it and its login. **Delete** deletes it for good once you've typed its name:

  * **A disk** is deleted with the data on it. A disk a service declared again has taken back, or that a pod still mounts, can't be deleted here (`KEPT_DATA_IN_USE`): delete that service instead.
  * **A PostgreSQL's backups and password** are deleted with the bucket that holds them. The bucket is emptied first, so the entry says they're being deleted, and leaves the list once they're gone. They can't be deleted while a PostgreSQL of that name is on the infrastructure, the one still being uninstalled included (`KEPT_DATA_IN_USE`).



What happens to what's kept:

  * **A disk comes back.** Declare a service of the same name in the deployment again, with its `storage:`, and its release mounts the kept disk with its data.
  * **A PostgreSQL's backups keep its name.** While they're kept, no PostgreSQL of that name can be made on the infrastructure, since it would archive into their bucket: a release that declares one stops with `APPSTORE_BACKUPS_KEPT`, and the app store refuses to install one. Delete the kept backups first, or choose another name.
  * **Kept backups still expire.** The bucket deletes each backup 90 days after it was taken, so they don't last for good. Restoring a database from them isn't available yet.
  * **Destroying the infrastructure** deletes every disk on it, kept disks included. A PostgreSQL's kept backups and password are handed back to you instead, with the commands that delete them. See [Destroy an infrastructure](https://getinframan.online/docs/provision/destroy-infrastructure/).



## Who can delete

Anyone who can see a deployment can see what a deletion would take and follow one. Opening a deletion, cancelling one and deleting kept data take the permission to delete services, which only Admins have: the console offers them to Admins alone, and tells everyone else to ask one. A connected AI assistant acts with your role:

Tool| What it does
---|---
`preview_resource_deletion`| Lists what a deployment's deletion could take, its services and agents and then its app store items, each with its data and what stops it
`delete_application_resources`| Opens a deletion, given each item's name with `keep_data: true`, and for a repository deployment the base branch. An app store item that shares its name with a service also takes `kind: appstore`
`get_resource_deletions`| Lists a deployment's deletions, each with its status, its items and its pull request
`cancel_resource_deletion`| Cancels a deletion and closes its pull request
`list_kept_data`| Lists an infrastructure's kept data, or one deployment's

An assistant's deletion that would delete data, a PostgreSQL's backups or a Redis with persistence among it, is refused with `DELETING_DATA_IS_HUMAN_ONLY`. A name the deployment doesn't run is refused with `NOT_DECLARED`, and a name a service and an app store item share, without `kind`, with `INVALID_RESOURCES`. Deleting kept data stays with a person, in the console.
