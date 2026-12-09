# Manage deployments

Restart, deactivate, reactivate and delete deployments, delete some of their resources, change their default branch, and work with configuration pull requests.

[Read on the web](https://getinframan.online/docs/deploy/manage-applications/)

Once a deployment is running, most changes are a push: edit `inframan.yaml` or your code, and the next release applies it. An images, chart or agent deployment changes by a new version of its manifest instead. This page covers the rest.

## Restart

Restarting re-applies the running revision exactly as it was released, with no downtime. It doesn't read any new configuration, so use it to clear a stuck process, not to apply a change. Changes go out with a push.

When traffic is split, you choose which revision to restart.

## Deactivate

Deactivating removes a deployment's services from the cluster, so they stop using nodes, but keeps the deployment, its revisions and its history. Pushes that arrive while it's inactive are recorded but not released. The PostgreSQL and Redis its file declares keep running, and stay the deployment's.

## Reactivate

Reactivating releases a new revision, either from the **last image** that ran or from the **latest push**. It isn't possible while the traffic mode is **Fixed** or **Split**. See [Revisions and traffic](https://getinframan.online/docs/deploy/revisions/).

## Delete some of its resources

A release never deletes a service, an agent, a PostgreSQL or a Redis that its file stops declaring: it stops instead. To delete some of a deployment's resources, use **Delete…** , under the deployment's **Settings** → **Danger zone** or on a service in its **Overview** 's list, and choose for each what data to keep. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).

## Delete

Under the deployment's **Settings** → **Danger zone** , **Delete forever** removes the deployment, its services and its history for good. Only Admins can do this, and only in the console. A connected AI assistant can deactivate a deployment but can't delete it.

The PostgreSQL and Redis its file declared aren't deleted with it: each stays, with its data, as an install of the infrastructure's app store, which you can connect to or uninstall from its own page.

[![A deployment's Settings: its name, namespace, repository and branch, with Pipelines, Identities and the Danger zone](https://getinframan.online/assets/docs/app-settings.webp)](https://getinframan.online/assets/docs/app-settings.webp)A deployment's Settings: its name, namespace, repository and branch, with Pipelines, Identities and the Danger zone

## Change the default branch

A repository deployment's **Settings** → **General** → **Default branch** sets the branch a release builds when no push names one, the branch Inframan's pull requests target by default, and the branch an on-demand agent's run clones when its trigger names no commit. Changing it releases nothing by itself, and doesn't change which pushes release, which its pipelines' trigger branches decide, or what a replay or a reactivation builds. See [Branches](https://getinframan.online/docs/deploy/branches/).

## Configuration pull requests

Inframan never edits your configuration behind your back. Settings you change in the console, such as environment variables, connections and env groups, are collected into **one pull request** against your `inframan.yaml`, on the branch you choose, the last release's branch offered first. Merging it is the push that rolls the change out. While that pull request is open, further console edits are blocked, so two sets of changes can't collide.

Inframan also opens a pull request itself in two cases:

Pull request| Opened when
---|---
**auto-fix: immutable inframan.yaml fields drifted**|  A push changed `application` or `namespace`, which can't change. The release fails, and the pull request puts the fields back.
**auto inframan.yaml generated to release**|  A push to a branch with no `inframan.yaml`. The release fails, and the pull request adds one.

## Day-to-day views

A deployment's page has these tabs, under its name and its infrastructure's in the header:

Tab| What's there
---|---
**Overview**|  Its last release, each service and its state, the PostgreSQL and Redis it declares, and the services' right-sizing recommendations
**Releases**| **Revisions** , with traffic routing, and **Runs** , every service's part of every release and its status
**Metrics** , **Logs**|  The deployment's metrics and logs. See [Monitor](https://getinframan.online/docs/monitor/overview/).
**Variables**|  Variables shared across the deployment
**Activity**|  Builds, deploys, jobs, configuration and traffic changes, deletions, with who made them
**Settings**| **General** (its default branch and repository), **Pipelines** , **Manifest** for an images deployment, **Identities** and **Danger zone** (deleting resources, deactivation, deletion and the data it kept)

A service's page has **Overview** , **Runs** , **Logs** , **Monitoring** , **Alerts** , **Vulnerabilities** , **Variables** and **Settings** , whose sections are **Scaling** , **Network** , **Identity** and **inframan.yaml**.

A chart deployment and an agent deployment have pages of their own. See [Deployments](https://getinframan.online/docs/deploy/deployments/#what-each-one-opens-onto).
