# Knative (serverless)

Add Knative to an infrastructure for request-based autoscaling and scale to zero.

[Read on the web](https://getinframan.online/docs/provision/add-ons/knative/)

**Knative** turns on serverless scaling for web services: they scale on the number of requests in flight, and on non-production infrastructures they can scale all the way to zero when nobody is using them. It's an add-on because its own components need CPU and memory, and an infrastructure that doesn't use it shouldn't pay for them.

## What it changes

A web service's `scaling.type` decides how it runs:

`scaling.type`| Runs as| Needs Knative
---|---|---
`concurrency`| A Knative service that scales on requests in flight, and on non-production to zero when `min_replicas` is `0` or not set| Yes
`hpa`| A Kubernetes Deployment that scales on CPU, and optionally memory| No
`event`| A Kubernetes Deployment that KEDA scales on its triggers| No
`"off"`| A Deployment with a fixed number of replicas| No
Not set| `concurrency` if Knative is installed, otherwise `hpa`|

A release with `scaling.type: concurrency` on an infrastructure without Knative fails with `SCALING_TYPE_UNSUPPORTED`, and the error tells you to install Knative or use `hpa`. See [Autoscaling](https://getinframan.online/docs/optimize/autoscaling/) and [Scale to zero](https://getinframan.online/docs/optimize/scale-to-zero/).

## Install

On the infrastructure's **Apps** tab, select **Add app** , open **Knative** and install it. An infrastructure has at most one Knative, and it needs the gateway, which every infrastructure has.

Only an Admin can install Knative, from the console. A connected AI assistant can't.

## What you get

  * Request-based autoscaling with a `target` number of concurrent requests per pod.
  * Scale to zero on non-production infrastructures. While a service is at zero, Knative's activator holds an incoming request until a pod is ready.
  * **Actual Concurrency** and **Cold Start Latency** charts in [Observability](https://getinframan.online/docs/monitor/metrics/).



Knative's components run on the system pool and are watched by Inframan's [self-healing](https://getinframan.online/docs/monitor/self-healing/), which raises their memory or CPU when they run short.

## Uninstall

Uninstalling is refused while any service on the infrastructure uses `scaling.type: concurrency`. Change those services to `hpa` or `"off"` and deploy them first.
