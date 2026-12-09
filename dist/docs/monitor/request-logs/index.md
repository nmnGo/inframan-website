# Request logs

Every request the application load balancer answers: its host, path, status, latency, client, and whether Identity-Aware Proxy answered it.

[Read on the web](https://getinframan.online/docs/monitor/request-logs/)

The [application load balancer](https://getinframan.online/docs/deploy/load-balancers/) can log the requests it answers, for its L7 domains. Request logs are off until you turn them on, because your cloud bills what they keep.

Requests on the network load balancer (L4) aren't in them. For what your services themselves write, see [Logs](https://getinframan.online/docs/monitor/logs/).

## Turn them on

  1. Open the infrastructure's **Settings** and select **Load balancer**.

[![The infrastructure's Settings with Load balancer boxed](https://getinframan.online/assets/docs/steps/monitor-request-logs-1.webp)](https://getinframan.online/assets/docs/steps/monitor-request-logs-1.webp)The infrastructure's Settings with Load balancer boxed
  2. Under **Request logs** , turn on **Log the requests the application load balancer answers**.

[![Settings → Load balancer with Log the requests the application load balancer answers boxed, under Request logs](https://getinframan.online/assets/docs/steps/monitor-request-logs-2.webp)](https://getinframan.online/assets/docs/steps/monitor-request-logs-2.webp)Settings → Load balancer with Log the requests the application load balancer answers boxed, under Request logs
  3. On Google Cloud, set **Share of requests logged** , from 1 to 100 percent. Then click **Save request logs**.

[![Request logs with Share of requests logged set to 25 and Save request logs boxed](https://getinframan.online/assets/docs/steps/monitor-request-logs-3.webp)](https://getinframan.online/assets/docs/steps/monitor-request-logs-3.webp)Request logs with Share of requests logged set to 25 and Save request logs boxed



**Google Cloud**

Each of the load balancer's backends logs that share of its requests to **Cloud Logging** in your project, which bills what it keeps. Inframan reads them back as your cloud account, through a custom role that may read log entries and nothing else.

**AWS**

The load balancer writes **every** request to an S3 bucket of the infrastructure's own, `inframan-<infra8>-edge-logs`. The bucket is private, only Elastic Load Balancing may write to it, and it deletes each log after 30 days. AWS bills what it holds.

## Read them

The **Request logs** list is under **Load balancer** in the infrastructure's **Settings** , and on a domain's **Load balancer** panel for that domain alone. Each request shows:

  * Its time, host and path.
  * Its status and how long it took.
  * The client's address.
  * Whether Identity-Aware Proxy answered it, such as a sign-in redirect or a refusal, rather than your service.



Requests are listed newest first: the newest 100 of a window of up to seven days. Narrow them by domain, by path prefix, or by status class: `2xx`, `3xx`, `4xx` or `5xx`.

On AWS the load balancer writes its logs in files every five minutes, so a request can take that long to appear.

## With an AI assistant

A connected assistant can read the request logs with `get_edge_request_logs`, with the same filters, up to 200 at a time. Turning them on or off is done in the console.
