# Faster, cheaper builds

Skip builds that wouldn't change anything, and size the build machines to your team.

[Read on the web](https://getinframan.online/docs/optimize/builds/)

## Builds that skip themselves

The cheapest build is the one that doesn't run. Inframan skips a service's build when:

  * The commit was already built for that service.
  * Nothing the service depends on changed since its last image. Declare what that is with `watch_paths`, so a monorepo push rebuilds only the services it touched.
  * Another service in the same release has an identical build. They share one image.




    services:
      api:
        port: 8080
        build:
          dockerfile: services/api/Dockerfile
          watch_paths: [services/api, packages/shared]


When a build does run, Docker's layer cache is kept in your registry, so only the layers after the first change are rebuilt. Order your `Dockerfile` so that what changes least, such as installing dependencies, comes first.

To skip a release entirely, put `[skip inframan]` or `[skip ci]` in the commit message.

## Build machines

Open the infrastructure's **Settings** and select **Builds** : the CI/CD app's own configuration, also on the **Apps** tab under **CI/CD**. Under **Build servers** :

Setting| What it does
---|---
**Machine type** , **Server size**|  The machine family and size for builds. Bigger builds faster and costs more per minute. On AWS, **Server size** alone.
**Servers at most**|  How many builds can run on separate servers at once
**Servers kept warm**|  Machines that wait between builds, so a build starts without waiting for one. A warm machine bills while idle. In the cluster, this is the build pool's minimum size.
**Builds per server**|  How many builds share one server
**Build timeout (minutes)**|  When a build is stopped, from 5 to 180 minutes. 30 by default.
**Server pricing**|  Builder machines only: Spot, the default, or on-demand

[![Settings → Builds: the build servers' machine type, size, disk, how many and how many kept warm, Spot or on-demand](https://getinframan.online/assets/docs/builds-settings.webp)](https://getinframan.online/assets/docs/builds-settings.webp)Settings → Builds: the build servers' machine type, size, disk, how many and how many kept warm, Spot or on-demand

By default one server is kept warm. Set **Servers kept warm** to `0` to scale builds to zero between pushes: you pay nothing while nobody pushes, and each build waits for a machine to start.

On non-production infrastructures, builds in the cluster run on Spot nodes. Builder machines on Google Cloud are Spot by default, and Inframan makes an on-demand one where a zone has no Spot capacity. A build on a Spot machine that Google takes back starts again on another one, once.
