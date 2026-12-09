# Connections

Connect a service to another service, a database, a cache or a bucket. Inframan fills in the address and keeps it pinned to the right version.

[Read on the web](https://getinframan.online/docs/deploy/connections/)

A **connection** tells Inframan that one service depends on something else: another service, a PostgreSQL or Redis add-on on a non-production infrastructure, or a Storage bucket. You choose the environment variable's name, and Inframan fills in its value every time it deploys.

Use a connection, never a hard-coded value in `env`, for any address inside the platform. Addresses change between releases, and passwords rotate. Connections keep up with both.


    services:
      web:
        port: 3000
        connections:
          API_URL: service/shop/api
      api:
        port: 8080
        connections:
          DATABASE_URL: postgres/main
          REDIS_URL: redis/cache
          UPLOADS_BUCKET: storage/uploads


## What you can connect to

Slug| The variable receives
---|---
`service/<application>/<service>`| The internal URL of a web service, such as `http://api-v42-00001.shop.svc.cluster.local`, or a TCP server's `host:port`, such as `broker.shop.svc.cluster.local:9092`
`postgres/<instance>`| A PostgreSQL URL with credentials, of one installed from the app store or declared in `appstore:`. See [PostgreSQL](https://getinframan.online/docs/provision/add-ons/postgresql/).
`redis/<instance>`| A Redis URL with its password, of one installed or declared alike. See [Redis](https://getinframan.online/docs/provision/add-ons/redis/).
`storage/<instance>`| The bucket's name. The service must be granted the bucket first. See [Storage](https://getinframan.online/docs/provision/add-ons/storage/).

A service slug always names the application as well as the service. The target must be a web service, or a TCP server (a worker that declares a `port`), of the same application or of another one in the same namespace.

## Versions stay in step

Every release deploys each service as a new version. When `web` connects to `api` in the same application, `web` receives the address of the `api` version that shipped in the same release, not whichever version happens to be getting traffic.

This matters when you [split traffic](https://getinframan.online/docs/deploy/revisions/) between revisions. A user's request may land on the old or the new revision at the edge, but once it's inside, every call between your services stays within that revision. Version 41 of `web` never calls version 42 of `api` by accident.

The URL has no port, because it points at port 80 of the version's internal service. If your code needs a host and port, parse them from the URL. A TCP server's address isn't pinned to a version: it's the same in every release.

## Connections set the deploy order

A service is deployed after everything it connects to. In the example above, `api` is deployed before `web`, and the add-ons are ready before `api`. An add-on the deployment declares in `appstore:` is installed by the release first, and waited for. See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/).

A service that another deployment's service connects to can't be deleted until that connection is gone. See [Deleting resources](https://getinframan.online/docs/deploy/deleting-resources/#what-stops-a-deletion).

Two services that connect to each other are refused, because neither could be deployed first. To fix a cycle, split out the side that's called back into its own service, built from the same image if that's simpler.

## Passwords stay out of your spec

The value of an add-on connection is read from a Kubernetes Secret when the pod starts. It's never written into the workload's spec, so someone who can read your deployment can't read your database password from it. If you set a plain variable with the same name as a connection, the connection wins and the plain variable is dropped.

## Add a connection in the console

On a service's **Variables** tab, add a connection and pick its target from the services and add-ons on the infrastructure. Like other environment edits, it's proposed as a pull request to `inframan.yaml`.
