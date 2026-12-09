# Services and runtimes

Web services, workers, jobs and agents, and how Inframan decides whether a web service runs on Knative or as a Kubernetes Deployment.

[Read on the web](https://getinframan.online/docs/deploy/services/)

Each entry under `services:` in `inframan.yaml` is a service: one container image, built from one `Dockerfile` or with buildpacks, or a published image, deployed as one unit. Its `type` decides how it runs. An `agent` is the exception: unless it names an image of its own, it runs Inframan's own agent runtime, and nothing is built for it.

[![A service's Overview: its CPU and memory over the last hour and its recent deployments](https://getinframan.online/assets/docs/service-overview.webp)](https://getinframan.online/assets/docs/service-overview.webp)A service's Overview: its CPU and memory over the last hour and its recent deployments

## Service types

`type`| Use it for| Receives traffic| Scales
---|---|---|---
`web` (default)| HTTP APIs and websites| Yes, on `port`| By requests in flight, by CPU, by events, or fixed
`worker`| Queue consumers, schedulers, anything long-running without inbound HTTP; with a `port`, a TCP server such as a database or a queue| Only with a `port`: TCP from your other services| Fixed at `min_replicas`, or by events
`job`| Work that runs to completion once per release, such as a data backfill| No| Runs once
`agent`| An AI agent, with its model, instructions, knowledge and tools from the file. See [Agents](https://getinframan.online/docs/agents/overview/).| An always-on agent, at its address| Always on: one or two replicas. On demand: one pod per run


    services:
      web:
        port: 3000
      worker:
        type: worker
        start_command: node dist/worker.js
        scaling:
          type: "off"
          min_replicas: 2
      backfill:
        type: job
        start_command: node dist/backfill.js


**Note**

A `job` runs on each release and is retried up to three times if it fails. It has no schedule: Inframan doesn't run cron jobs. For work that must happen before a release, such as a database migration, use a [pre-deploy step](https://getinframan.online/docs/deploy/pipelines/) instead. An on-demand [agent](https://getinframan.online/docs/agents/runs-and-triggers/#schedule) can run on a schedule.

## How a web service runs

A web service runs on one of two runtimes. Its `scaling.type` decides which:

`scaling.type`| Runtime| What you get
---|---|---
`concurrency`| Knative| Scales on concurrent requests per replica, and to zero on non-production infrastructures. Needs the [Knative](https://getinframan.online/docs/provision/add-ons/knative/) add-on.
`hpa`| Kubernetes Deployment| A Horizontal Pod Autoscaler on CPU, and optionally memory, utilization. Never scales below one replica.
`event`| Kubernetes Deployment| KEDA scales it on a queue, a stream, a cron window or a Prometheus query. Needs KEDA, added from the infrastructure's [Apps](https://getinframan.online/docs/provision/add-ons/overview/) tab. A worker can scale this way too.
`"off"`| Kubernetes Deployment| A fixed number of replicas.
Not set| Knative if it's installed, otherwise a Deployment with `hpa`|

Both runtimes run the same pod: the same image, environment, probes and resources. You can switch a service between them by changing `scaling.type` and deploying.

If a service asks for `concurrency` on an infrastructure without Knative, or `event` without KEDA, its release fails with `SCALING_TYPE_UNSUPPORTED`. Install the app, or change the service to `hpa`.

See [Autoscaling](https://getinframan.online/docs/optimize/autoscaling/) for how each scaler behaves.

## One version per release

Every release runs each service as a new, separately named version, such as `api-v42`. With the default `blue-green` rollout, the previous version keeps running until traffic has moved to the new one, then it's removed. With `recreate`, it stops first. This is what makes [revisions, traffic splitting and rollback](https://getinframan.online/docs/deploy/revisions/) possible.

Each version has its own internal address, `http://api-v42-00001.<namespace>.svc.cluster.local`, on both runtimes. [Connections](https://getinframan.online/docs/deploy/connections/) between services use these addresses, so services always reach the version that shipped with them.

## Resources

Every replica gets requests and limits, whether you set them or not. On non-production infrastructures the defaults are:

| CPU| Memory
---|---|---
Request| `100m`| `128Mi`
Limit| `500m`| `256Mi`

Set your own under `resources` in [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/#resources). A replica that goes over its memory limit is restarted by Kubernetes.

## Adding and removing services

A release creates each service its file declares that the deployment doesn't have yet. It never deletes one: a file that stops declaring a service the deployment runs stops its release before anything is built, with `RELEASE_WOULD_DELETE`, and the service goes on running. To delete a service, use **Delete…** on the deployment, and choose whether to keep its disk. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).

## Shutting down

When a replica is stopped, it receives `SIGTERM` and has `termination_grace_seconds` to finish its work, 30 seconds by default, before it's killed. Give a worker that processes long jobs more time. On Knative the request timeout sets this instead.

[![A service's Settings → Network: its port, domains, path prefix and rewrite, automatic HTTPS address, request timeout and CORS](https://getinframan.online/assets/docs/service-network.webp)](https://getinframan.online/assets/docs/service-network.webp)A service's Settings → Network: its port, domains, path prefix and rewrite, automatic HTTPS address, request timeout and CORS
