# Builds

How Inframan builds your images from a Dockerfile or with buildpacks, where builds run, and how unchanged services skip the build entirely.

[Read on the web](https://getinframan.online/docs/deploy/builds/)

Inframan builds a container image for each service, from its `Dockerfile` or with buildpacks, and pushes it to your infrastructure's registry: Artifact Registry on Google Cloud or Amazon ECR on AWS. Each image is then scanned for vulnerabilities. See [Vulnerability scanning](https://getinframan.online/docs/secure/vulnerabilities/).

## What you need

  * A `Dockerfile` for each service, or [buildpacks](https://getinframan.online/docs/deploy/builds/#without-a-dockerfile) on builder machines.
  * `path` and `build.dockerfile` in [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/#build), if the defaults don't fit. `path` is the build context, and `dockerfile` is relative to it.



Images are built for `linux/amd64`.

## Where builds run

You choose when you [create the infrastructure](https://getinframan.online/docs/provision/create-infrastructure/):

Option| How it works| Clouds
---|---|---
**In this infrastructure** (default)| Each build is a Kubernetes Job on the infrastructure's own build node pool, apart from the pools that serve traffic. The pool keeps one warm node by default, so builds start without waiting for a node.| Google Cloud, AWS
**Builder machines**|  Each build runs on a short-lived build machine in your project, created for the build and removed after it. One machine is kept warm by default.| Google Cloud, with the control plane in your own project

[![The CI/CD app: where builds run \(builder machines or in this infrastructure\) and the registry, build server, server count and timeout](https://getinframan.online/assets/docs/builds-cicd.webp)](https://getinframan.online/assets/docs/builds-cicd.webp)The CI/CD app: where builds run (builder machines or in this infrastructure) and the registry, build server, server count and timeout

On Inframan's hosting, every infrastructure builds in its own cluster: builder machines run beside a control plane in your own Google Cloud project.

A build is stopped if it runs for longer than 30 minutes, or the **Build timeout** you set. See [Build machines](https://getinframan.online/docs/optimize/builds/#build-machines).

[![Settings → Builds: the build servers' machine type, size, disk, how many and how many kept warm, Spot or on-demand](https://getinframan.online/assets/docs/builds-settings.webp)](https://getinframan.online/assets/docs/builds-settings.webp)Settings → Builds: the build servers' machine type, size, disk, how many and how many kept warm, Spot or on-demand

## Without a Dockerfile

A service with no `Dockerfile` can be built with Cloud Native Buildpacks, which detect the language from files such as `package.json`, `requirements.txt` or `go.mod`:


    services:
      api:
        port: 8080
        build:
          method: buildpack
          buildpack: google


The build runs Google's buildpacks builder. Buildpacks need **builder machines** : an infrastructure that builds in its cluster refuses the release and says why.

## Builds that don't need to happen

Inframan skips work that wouldn't change anything:

  * **Already built:** if this commit was already built for the service, its image is reused.
  * **Nothing changed:** if none of the service's `watch_paths`, or nothing in its build context, changed since its last image, the image is reused. In a monorepo this means a push that touches one service rebuilds only that service.
  * **Shared builds:** services with an identical build, the same context, Dockerfile and build arguments, are built once and share the image.



When a build does run, Docker's layer cache is kept in your registry, so unchanged layers aren't rebuilt.


    services:
      api:
        port: 8080
        build:
          dockerfile: services/api/Dockerfile
          watch_paths: [services/api, packages/shared]


## Build arguments and secrets

  * Every plain variable from the service's `env` and its env groups is passed to the build as a `--build-arg`. Declare it with `ARG` in your `Dockerfile` to use it.
  * Secrets marked for builds are mounted with BuildKit's secret mount, so they never end up in an image layer. See [Secrets at build time](https://getinframan.online/docs/deploy/environment-variables/#secrets-at-build-time).

**Warning**

Because plain variables become build arguments, don't put anything sensitive in `env`. Build arguments can be read from an image's history. Use [secrets](https://getinframan.online/docs/deploy/environment-variables/#secrets).

## How your code is fetched

Inframan fetches the release's own commit, and nothing else of the repository's history, so a push that lands during a build never changes what it builds. Git submodules and Git LFS files aren't fetched, so vendor what the build needs or fetch it in your `Dockerfile`.

## Before the build

To run tests or linters before an image is built, add `pre_build` steps to a [pipeline](https://getinframan.online/docs/deploy/pipelines/). A failed step stops the release: its service isn't built, and nothing of the release is deployed.
