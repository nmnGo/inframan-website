# Right-sizing

Match what your services reserve to what they use, so you don't pay for nodes that sit idle.

[Read on the web](https://getinframan.online/docs/optimize/right-sizing/)

Kubernetes places pods by what they **request** , not by what they use. A service that requests 1 CPU and uses 100m keeps 900m of a node reserved for nothing, and enough of those adds whole nodes to your bill.

## Find over-sized services

On Google Cloud, Inframan's optimizer watches what each service uses and recommends its requests for you. See [Recommendations for your services](https://getinframan.online/docs/optimize/right-sizing/#recommendations-for-your-services). To look for yourself:

  1. Open the infrastructure's **Observability** tab and select **Cluster**. CPU and memory are shown as **requested** , **used** and **allocatable**. A large gap between requested and used means reserved capacity nobody uses.

[![The infrastructure's Observability page with the Cluster tab boxed, its CPU and memory requested, used and allocatable](https://getinframan.online/assets/docs/steps/optimize-right-sizing-1.webp)](https://getinframan.online/assets/docs/steps/optimize-right-sizing-1.webp)The infrastructure's Observability page with the Cluster tab boxed, its CPU and memory requested, used and allocatable
  2. Select **Metrics** , and look at each service's **CPU Usage** and **Memory Usage** over a typical week.

[![An application's Metrics tab with the CPU Usage and Memory Usage charts boxed, one line per service](https://getinframan.online/assets/docs/steps/optimize-right-sizing-2.webp)](https://getinframan.online/assets/docs/steps/optimize-right-sizing-2.webp)An application's Metrics tab with the CPU Usage and Memory Usage charts boxed, one line per service
  3. Compare with the service's requests.

[![A service's Settings, Scaling section, with its Resource Requests card for CPU and memory boxed](https://getinframan.online/assets/docs/steps/optimize-right-sizing-3.webp)](https://getinframan.online/assets/docs/steps/optimize-right-sizing-3.webp)A service's Settings, Scaling section, with its Resource Requests card for CPU and memory boxed



## Set requests and limits

Set them per service in [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/#resources):


    services:
      api:
        port: 8080
        resources:
          cpu_request: 100m
          memory_request: 192Mi
          cpu_limit: 500m
          memory_limit: 384Mi


  * **Requests** are what the service reserves. Set them near its typical use.
  * **Limits** cap it. A replica that exceeds its memory limit is restarted, so give memory some headroom over the peak.
  * On non-production infrastructures the defaults are a `100m` / `128Mi` request and a `500m` / `256Mi` limit.



Different sizes for production and non-production go under [`environments`](https://getinframan.online/docs/deploy/inframan-yaml/#environment-overrides).

**Tip**

With `hpa` scaling, the CPU target is a percentage of the request. Lowering a request makes the autoscaler add replicas sooner, so adjust `cpu` with it.

## Recommendations for your services

On Google Cloud, the optimizer watches each service of an active application and recommends a CPU and a memory request close to what it uses. A recommendation appears once a service has been watched for about a day, and a new release doesn't start it over.

**Opening the pull request applies changes to running pods.**

Depending on the change, the service can restart before the pull request is merged. If your workflow requires approval before touching live workloads, edit `inframan.yaml` in Git and use your normal release process.

It never changes your service by itself. You choose what to apply:

  1. Open the application and, on its **Overview** , select **See the recommendations** ; or open the infrastructure's **Incidents & actions** tab, where each application with changes is one row.

[![An application's Overview with its Right-size requests card boxed](https://getinframan.online/assets/docs/steps/optimize-right-sizing-4.webp)](https://getinframan.online/assets/docs/steps/optimize-right-sizing-4.webp)An application's Overview with its Right-size requests card boxed
  2. Each service shows its CPU and memory change, and what applying it costs: whether its pods take it in place, or restart.

[![The Right-size requests card with the k8s-worker row boxed: memory request 40 MiB to 80 MiB, changed live with no restart](https://getinframan.online/assets/docs/steps/optimize-right-sizing-5.webp)](https://getinframan.online/assets/docs/steps/optimize-right-sizing-5.webp)The Right-size requests card with the k8s-worker row boxed: memory request 40 MiB to 80 MiB, changed live with no restart
  3. Choose the services, and click **Open one pull request for N services** , or **Open pull request** for one.

[![The Right-size requests card with the service's checkbox and Open pull request boxed](https://getinframan.online/assets/docs/steps/optimize-right-sizing-6.webp)](https://getinframan.online/assets/docs/steps/optimize-right-sizing-6.webp)The Right-size requests card with the service's checkbox and Open pull request boxed



Inframan opens one pull request for the application that writes the new requests into its `inframan.yaml`, under each service's `resources`, or under `environments.<tag>.service.resources` where the service has environments. Only the request lines change. A service already in an open pull request, or one whose file Inframan can't edit safely, is left out and named.

What happens next:

  * **As soon as the pull request opens,** the new requests are applied to the running pods: in place where the pods take it, otherwise by a new release of the application with nothing else changed.
  * **Merge it,** and the file asks for what's running. The release the merge starts finds nothing to change.
  * **Close it,** and the change is undone: the application is released again with what its file asks for.
  * **Change the requests yourself** in `inframan.yaml` meanwhile, and your values win.



A connected AI assistant can open the same pull request with `open_optimization_pr`.

## The platform's own components

Inframan sizes the ingress, Knative, the monitoring stack and its other components itself, in both directions:

  * **Down:** the optimizer lowers a component's requests toward what it uses, by itself. Where the pods take it in place, nothing restarts. Where they don't, the new request is saved for the component's next rollout, and nothing is restarted for it. It waits until it has watched most components for a day, never lowers below what a component used over the last fifteen minutes, and leaves alone what an autoscaler scales on.
  * **Up:** when a component runs short, [self-healing](https://getinframan.online/docs/monitor/self-healing/) raises it, sized from a measurement of what it used, never by a fixed step.



Every change, and why, is listed on the infrastructure's **Incidents & actions** tab, with a chart of requested against used memory and CPU.

[![A right-sizing finding opened from Incidents & actions: k8s-worker's memory request from 40 MiB to 80 MiB, applied live with no restart](https://getinframan.online/assets/docs/right-sizing-finding.webp)](https://getinframan.online/assets/docs/right-sizing-finding.webp)A right-sizing finding opened from Incidents & actions: k8s-worker's memory request from 40 MiB to 80 MiB, applied live with no restart

Redis and PostgreSQL keep the size of the tier you chose. On AWS, the optimizer isn't available yet.
