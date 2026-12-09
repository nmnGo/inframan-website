# inframan.yaml reference

Every field of inframan.yaml: services, builds, routing, scaling, resources, health checks, environment, connections, app store items and per-environment overrides.

[Read on the web](https://getinframan.online/docs/deploy/inframan-yaml/)

`inframan.yaml` sits at the root of your repository and describes your deployment: its services, how each one is built, how it scales, what it's connected to, the PostgreSQL and Redis it declares, and how any of that differs between environments. It's the source of truth. Inframan reads it on every release, and settings you change in the console are written back to it through a pull request. An images, chart or agent deployment's manifest is written in the same schema. See [Deployments](https://getinframan.online/docs/deploy/deployments/).

A release adds what the file declares and never deletes what it no longer declares: a file that drops a service, an agent or an app store item stops its release. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).

[![A service's Settings → inframan.yaml: the file as the platform reads it, ready to copy into the repository](https://getinframan.online/assets/docs/inframan-yaml.webp)](https://getinframan.online/assets/docs/inframan-yaml.webp)A service's Settings → inframan.yaml: the file as the platform reads it, ready to copy into the repository

## A minimal file


    version: v1
    application: my-app
    services:
      web:
        port: 8080


This declares one web service, built from `./Dockerfile` and listening on port 8080.

## A complete example


    version: v1
    application: shop
    namespace: shop

    pipeline_variables:
      MIGRATE_CMD: "npm run migrate"

    services:
      api:
        type: web
        port: 8080
        node_pool: app-pool
        domain: api.example.com
        path_prefix: /
        scaling:
          type: hpa
          min_replicas: 2
          max_replicas: 6
          cpu: 70
        resources:
          cpu_request: 250m
          memory_request: 256Mi
          cpu_limit: "1"
          memory_limit: 512Mi
        network:
          readiness_probe:
            path: /healthz
            timeout_seconds: 3
            period_seconds: 10
            initial_delay_seconds: 0
            failure_threshold: 3
        build:
          dockerfile: services/api/Dockerfile
          watch_paths: [services/api, packages/shared]
        env:
          LOG_LEVEL: info
        envGroups: [shared-config]
        secrets:
          STRIPE_KEY: stripe-key
        connections:
          DATABASE_URL: postgres/main
          CACHE_URL: redis/cache
        environments:
          nonprod:
            service:
              scaling:
                min_replicas: 1
                max_replicas: 2
            env:
              LOG_LEVEL: debug

      worker:
        type: worker
        node_pool: app-pool
        start_command: node dist/worker.js
        termination_grace_seconds: 120
        scaling:
          type: "off"
          min_replicas: 2
        build:
          dockerfile: services/api/Dockerfile
        connections:
          API_URL: service/shop/api
          DATABASE_URL: postgres/main


This example assumes the infrastructure has a node pool named `app-pool`, an active domain `api.example.com`, PostgreSQL and Redis add-ons named `main` and `cache`, an infrastructure secret `stripe-key` and an env group `shared-config`.

## Top-level fields

**version · string**

Always `v1`.

**application · string**

The deployment's name. It must match the name the deployment was created with, and it can't change afterwards.

**namespace · string**

The Kubernetes namespace the deployment's services run in. Defaults to the application name. It can't change afterwards.

**services · map**

The deployment's services, keyed by service name. At least one is required. See [Service fields](https://getinframan.online/docs/deploy/inframan-yaml/#service-fields).

**appstore · map**

The PostgreSQL and Redis the deployment runs with, keyed by name, the name its services' connections use. Its release installs each one the infrastructure doesn't have yet, and waits for it to be ready before deploying the services that connect to it. They belong to the deployment. Each entry names its `app`, `postgres` or `redis`, and how it's made:


    appstore:
      main:
        app: postgres
        version: "17"
        storage_gi: 20
      cache:
        app: redis
        memory: 1gb


See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/) for every field, who owns an item, and why a release can stop for one.

**pipeline_variables · map of strings**

Values substituted for `{{NAME}}` in your pipelines' steps, in every phase: pre-build, pre-deploy and post-deploy. Top level only: they can't be set per environment. See [Pipelines](https://getinframan.online/docs/deploy/pipelines/).

**rollout · object**

The default rollout for every service. See `rollout` under [Release](https://getinframan.online/docs/deploy/inframan-yaml/#release).

**notify · string**

The application's [alert group](https://getinframan.online/docs/monitor/notifications/#alert-groups): the default group of its services' [alerts](https://getinframan.online/docs/deploy/inframan-yaml/#alerts), sent each of them that names no group of its own, and nothing else. A group of the instance's, made by an admin under **Settings** → **Notifications** ; a group the instance doesn't have refuses the release. Unset, its alerts that name no group notify no one; `none` is an alert's alone. An application of published images writes it in its manifest; a chart application, which has no alerts, can't. To hear of a release, its success or its failure, add a [notify step](https://getinframan.online/docs/deploy/pipelines/#notify-people) to its pipeline.

**Warning**

`application` and `namespace` are permanent. If a push changes either one, that release fails and Inframan opens a pull request titled **auto-fix: immutable inframan.yaml fields drifted** that puts them back.

## Service fields

### Basics

**type · string**

  * `web`: an HTTP service that receives traffic on `port`.
  * `worker`: a long-running process with no inbound HTTP, such as a queue consumer. With a `port`, it's a TCP server, such as a database or a queue run from its image.
  * `job`: runs to completion once per release.
  * `agent`: an AI agent, on the model and with the instructions, knowledge and tools of its `agent` block. Unless it names an image of its own, it runs Inframan's agent runtime and nothing is built for it.



See [Services and runtimes](https://getinframan.online/docs/deploy/services/).

**port · integer**

The port a web service listens on. Required for `web`. On a `worker` it makes a TCP server: health-checked on its port and reachable at a fixed address, `<service>.<namespace>.svc.cluster.local:<port>`; port 80 or 8080 also needs `network.protocol: tcp`. An agent sets none. On a web service Inframan sets the `PORT` environment variable to it, so don't set `PORT` yourself. These ports are reserved by the platform: 8012, 8022, 8112, 9090, 9091, 15020, 15021 and 15090, and a worker's can't be in 15000–15090.

**node_pool · string**

The application node pool the service runs on. Required when the infrastructure has more than one application pool, and filled in for you when it has exactly one. See [Node pools](https://getinframan.online/docs/provision/node-pools/).

**start_command · string**

Overrides the image's command. It runs as `/bin/sh -c "<start_command>"`, so the image needs `/bin/sh`.

**agent · object**

What a service of `type: agent` is: its instructions, model, tools, knowledge, triggers and budgets. Only a service of that type has it. See [Agents in inframan.yaml](https://getinframan.online/docs/agents/inframan-yaml/).

### Build

**path · string**

The build context, relative to the repository root. Empty means the repository root. In a monorepo, set it to the service's directory, or leave it empty if the `Dockerfile` needs files from sibling directories.

**build · object** properties

**method · string**

How the image is built: `docker`, from a Dockerfile, or `buildpack`, with Cloud Native Buildpacks for a service that has no Dockerfile. Buildpacks need builder machines. See [Builds](https://getinframan.online/docs/deploy/builds/#without-a-dockerfile).

**buildpack · string**

Required with `method: buildpack`, for example `google`. The build runs Google's buildpacks builder.

**dockerfile · string**

The Dockerfile, relative to `path`.

**watch_paths · list of strings**

Directories whose changes should rebuild this service. When none of them changed, the release reuses the service's last image. Paths are relative to the repository root, can't use globs, and must stay inside the repository. See [Builds](https://getinframan.online/docs/deploy/builds/).

### Routing

**domain · string**

The public hostname for a web service, such as `api.example.com`. The domain must already be active on the same infrastructure. A web service with no domain and no automatic address is only reachable from inside the cluster. See [Custom domains](https://getinframan.online/docs/deploy/domains/).

**domains · list**

Every domain the service is served at, in place of `domain`. An entry is a domain name, which takes the service's `path_prefix` and `path_rewrite`, or `{domain, path_prefix, path_rewrite}` with a path of its own. A service sets `domain` or `domains`, not both. See [Several domains for one service](https://getinframan.online/docs/deploy/domains/#several-domains-for-one-service).

**path_prefix · string**

The path under the service's domains that routes to it, such as `/api`. Several services can share one domain on different prefixes, and the longest prefix that matches wins.

**path_rewrite · string**

What `path_prefix` is rewritten to before the request reaches the service, such as `/`.

**auto_domain · boolean**

Gives a web service an automatic HTTPS address, `https://<service>-<application>.<infrastructure>-<id>.<domain>`, with no DNS record or certificate to set up. See [Automatic addresses](https://getinframan.online/docs/deploy/domains/#automatic-addresses).

### Scaling

**scaling · object** properties

**type · string**

  * `concurrency`: scale on requests in flight, down to zero on a non-production infrastructure. Needs [Knative](https://getinframan.online/docs/provision/add-ons/knative/).
  * `hpa`: scale on CPU, and optionally memory, utilization.
  * `event`: scale on KEDA triggers, such as a queue's length or a consumer's lag. Needs KEDA, added from the infrastructure's Apps tab. Web and worker services.
  * `"off"`: a fixed number of replicas. Quote it, because a bare `off` is a boolean in YAML.



When it isn't set, a web service uses `concurrency` if Knative is installed and `hpa` if not. Each type accepts only its own fields.

**min_replicas · integer**

The fewest replicas. `0` lets a `concurrency` service on a non-production infrastructure, or a worker under `event`, scale to zero. Under `hpa`, `0` runs as one replica.

**max_replicas · integer**

The most replicas. At least 1, and no lower than `min_replicas`.

**target · integer**

`concurrency` only. Concurrent requests per replica before Knative adds another.

**cpu · integer**

`hpa` only. Target CPU utilization, in percent of the request, from 1 to 100.

**memory · integer**

`hpa` only. Target memory utilization, in percent, from 1 to 100.

**triggers · list of objects**

`event` only. KEDA triggers, each written as KEDA writes it: `type` (the scaler, such as `kafka`, `rabbitmq`, `redis`, `postgresql`, `cron` or `prometheus`), `metadata` with the scaler's own threshold, and optionally `name`, `metric_type` and `auth.secrets`, which maps a KEDA parameter to one of the service's `secrets`. The cloud providers' scalers aren't available yet. See [Autoscaling](https://getinframan.online/docs/optimize/autoscaling/).

### Resources

**resources · object**

Kubernetes quantities such as `250m` or `512Mi`.

properties

**cpu_request · string**

CPU reserved for each replica.

**memory_request · string**

Memory reserved for each replica.

**cpu_limit · string**

The most CPU a replica may use. The default is for non-production infrastructures.

**memory_limit · string**

The most memory a replica may use before it's restarted. The default is for non-production infrastructures.

### Network and health checks

**network · object** properties

**timeout_seconds · integer**

Request timeout, from 1 to 600 seconds. On Knative (`concurrency` scaling), unset is 300. On a service that runs as a Deployment it's the timeout of the service's routes, and unset means none.

**readiness_probe · object**

An HTTP GET on the service's port, unless `type` is `grpc` or `tcp`. Traffic only reaches a replica once it passes. Fields: `type`, `path`, `timeout_seconds`, `period_seconds`, `initial_delay_seconds`, `failure_threshold`.

**liveness_probe · object**

The same kind of check, which restarts the replica when it keeps failing. Same fields.

**startup_probe · object**

The same kind of check, which holds off the other probes until the service has started. Same fields.

**vs_annotations · map of strings**

Annotations added to the service's Istio VirtualService.

**private · boolean**

`true` keeps the service inside the cluster: it never gets an automatic address, and a release that also gives it a domain is refused.

**protocol · string**

What the service speaks on its port: `http`, `http2` or `grpc`. With `http2` or `grpc` the gateway speaks HTTP/2 to the service, and with `grpc` probes may use gRPC health checks. Services that run as Kubernetes Deployments only, not on Knative. A worker with a `port` speaks `tcp`, its only protocol.

**retries · object**

How often the gateway tries a request again. `attempts` is the number of retries, `0` to turn them off for a service whose requests must not run twice. `per_try_timeout_seconds` bounds each try. `retry_on` lists Envoy's retry conditions or status codes, such as `[connect-failure, 5xx]`. Unset, Istio retries twice.

**headers · object**

Headers the gateway changes on the `request` on its way to the service and on the `response` on its way back. Each takes `set` (replace), `add` (append) and `remove`.

**cors · object**

CORS, answered by the gateway, so a preflight request never reaches the service: `allow_origins` (an origin, `*`, or `regex:<expression>`), `allow_methods`, `allow_headers`, `expose_headers`, `max_age_seconds` and `allow_credentials`.

**redirects · list**

Paths the gateway redirects itself: `from` a public path, `to` a path or a URL, `code` (301, the default, 302, 303, 307 or 308), and `prefix: true` to redirect everything under `from` too.

**iap · object**

Puts the service's routes on L7 domains behind Google sign-in: `members` who may reach it, and optionally `oauth_client_id` with `oauth_client_secret`, the name of an infrastructure secret. `enabled: false` turns it off where the domain or infrastructure has it on. Google Cloud only. See [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/).

Probes apply to web services and to TCP servers, workers with a `port`. Route settings and `iap` apply to web services only. Route settings apply on every route the service has: each domain, its automatic address, and the name other applications call it by.


    network:
      timeout_seconds: 30
      retries:
        attempts: 3
        per_try_timeout_seconds: 10
      headers:
        response:
          set: {Strict-Transport-Security: "max-age=63072000"}
          remove: [Server]
      cors:
        allow_origins: ["https://app.example.com"]
        allow_methods: [GET, POST]
      redirects:
        - {from: /old-docs, to: /docs, code: 301}


### Environment

**env · map of strings**

Plain environment variables. They're also passed to the build as build arguments.

**envGroups · list of strings**

[Env groups](https://getinframan.online/docs/deploy/environment-variables/#env-groups) to attach, by name. A group listed later wins over one listed earlier.

**secrets · map of strings**

Environment variable name to infrastructure secret name, for example `STRIPE_KEY: stripe-key`. The value is read from your cloud's secret manager at deploy time.

**connections · map of strings**

Environment variable name to the thing it connects to. Inframan fills in the value:

  * `postgres/<instance>`, `redis/<instance>`: the add-on's connection URL.
  * `storage/<instance>`: the bucket's name.
  * `service/<application>/<service>`: the internal URL of another web service, or a TCP server's `host:port`.



See [Connections](https://getinframan.online/docs/deploy/connections/).

How these combine, and which wins when two set the same name, is covered in [Environment variables and secrets](https://getinframan.online/docs/deploy/environment-variables/#precedence).

### Metrics

**metrics · object**

Have the infrastructure's Prometheus scrape the metrics your web or worker service exposes, every 30 seconds. Each sample carries `inframan_service` and `inframan_version`. `metrics: {}` takes both defaults. On a zero-trust infrastructure the mesh lets Prometheus reach port 9464 alone.

properties

**port · integer**

The port the metrics are served on.

**path · string**

The path they're served at.

### Traces

**traces · object**

Point the service's OpenTelemetry SDK at the infrastructure's collector. Each version gets the SDK's standard variables: `OTEL_SERVICE_NAME` (the service's name), the endpoint, the protocol, the sampler, and the namespace, version and environment as resource attributes. Only traces are exported. A variable of the same name that the service sets itself wins. `traces: {}` takes the defaults. Your code still has to be instrumented. See [Traces](https://getinframan.online/docs/monitor/traces/).

properties

**sample_ratio · number**

The share of traces kept, more than 0 and at most 1. Every trace on non-production, one in ten on production, when unset.

**protocol · string**

`http`, OTLP over HTTP on port 4318, or `grpc`, on port 4317.

### Alerts

**alerts · list of objects**

The service's own alerts: each names a metric of the platform's catalogue, a PromQL query, or a LogQL filter over the service's own log lines, and one threshold. They're applied once a release serves, and a push that changes only alerts changes nothing else. An environment's `alerts:` replaces the service's list whole; `alerts: []` turns them off there. See [Custom alerts](https://getinframan.online/docs/monitor/custom-alerts/).


    alerts:
      - name: high-error-rate
        metric: error_rate
        above: 5
        for: 5m
        severity: critical
      - name: panics
        logs: '|= "panic"'
        above: 0
        window: 5m
        notify: payments-oncall


properties

**name · string**

Lower-case letters, digits and hyphens, at most 40. Unique among the service's alerts.

**metric · string**

A metric of the [catalogue](https://getinframan.online/docs/monitor/custom-alerts/#metrics). Set one of `metric`, `query` and `logs`.

**query · string**

PromQL answering a number for each series, held to the application's namespace, at most 2 KiB.

**logs · string**

A LogQL filter over the service's own lines — line filters, then optionally `| json`, `| logfmt` or `| regexp "…"` and label filters — at most 2 KiB. The alert counts the lines that pass it. See [Log alerts](https://getinframan.online/docs/monitor/custom-alerts/#log-alerts).

**window · duration**

A log alert's: how far back its lines are counted, from `1m` to `1h`.

**above · number**

Fires while the value is above this, in the metric's unit; a log alert's is a count of lines. Set `above` or `below`.

**below · number**

Fires while the value is below this.

**for · duration**

How long the condition holds before the alert fires, from `1m` to `24h`; a log alert's from `0` to `24h`.

**severity · string**

`critical`, `warning` or `info`.

**summary · string**

What a person reads first, at most 300 characters.

**notify · string**

The [alert group](https://getinframan.online/docs/monitor/notifications/#alert-groups) it's sent to, or `none` for no one. Unset, the application's `notify`.

### Security

**security · object**

What the service's release refuses, from what its image scan finds: `fail_on` (`none`, `critical`, `high`, `medium` or `low`), `only_fixable`, `secrets` (`report` or `block`), `require_scan`, `repository` (`report` or `enforce`) and `ignore`, a list of findings accepted until a date, each with a reason. Every release is scanned whatever it says; without it, a scan only reports. See [Vulnerability scanning](https://getinframan.online/docs/secure/vulnerabilities/#refuse-a-release).

### Release

**rollout · object** properties

**strategy · string**

  * `blue-green`: the new version starts next to the old one, and the old one stops once traffic has moved.
  * `recreate`: the old version stops before the new one starts, at the cost of a short gap. Use it for a worker that must never run twice at once, or when the node pool has no room for a second copy.



A service's `rollout` overrides the application's. For a gradual move of traffic, split it between revisions instead. See [Revisions and traffic](https://getinframan.online/docs/deploy/revisions/).

**termination_grace_seconds · integer**

How long a replica gets to finish its work after it's asked to stop, from 1 to 3600 seconds. On Knative (`concurrency` scaling) it has no effect: Knative sets it from the request timeout.

## Environment overrides

A service can change its settings per environment under `environments.prod` or `environments.nonprod`. The infrastructure's tag decides which one applies.


    services:
      api:
        port: 8080
        scaling:
          type: hpa
          min_replicas: 3
        environments:
          nonprod:
            service:
              domain: api.staging.example.com
              scaling:
                min_replicas: 1
            env:
              LOG_LEVEL: debug


Field| How the override combines
---|---
`service`| Merged field by field. Runtime settings such as `scaling`, `resources`, `domain` and `network` must be inside `service:`.
`env`| Merged. The override wins for keys in both.
`envGroups`| Replaces the list. An empty list, `[]`, removes every group.
`connections`| Replaces the map.
`secrets`| Replaces the map.

Inside `service:`, an environment's `alerts:` replaces the service's list whole, and `alerts: []` turns them off there.

**Warning**

A runtime setting placed directly under the environment, such as `environments.nonprod.scaling`, is silently ignored. Put it under `environments.nonprod.service`. An override that sets `cpu` or `memory` must also repeat `type: hpa`.

## Several applications in one file

A repository can hold more than one deployment. Instead of `application:` and `services:`, list each one under `applications:`, keyed by its name:


    version: v1
    applications:
      storefront:
        services:
          web:
            port: 3000
      admin:
        namespace: admin
        services:
          web:
            port: 3000
            path: admin


Each section is created as its own deployment, under its own name, with its own `services:`, `appstore:` and the rest. A file can't use both forms, and two sections can't share a namespace.

## Validation

  * When you create a deployment, an invalid file is refused, with the reason.
  * When you push, an invalid file fails the release before anything is built, and the error is on the release's page.
  * If a branch you push has no `inframan.yaml`, the release fails and Inframan opens a pull request that adds one.
  * When you push a file that no longer declares a service, an agent or an app store item the deployment runs, the release stops before anything is built, with `RELEASE_WOULD_DELETE`. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).

**Note**

Unknown keys are ignored rather than rejected, so a misspelt field has no effect. If a setting doesn't seem to apply, check its spelling against this page.
