# Network security

Private nodes, a locked-down Kubernetes API, zero-trust networking, encryption in transit, and how Inframan reaches your cluster.

[Read on the web](https://getinframan.online/docs/secure/network/)

## Each infrastructure is its own network

Every infrastructure gets its own VPC and its own cluster. Infrastructures don't share a network with each other or with other Inframan customers.

  * **Nodes are private.** They have no public IP addresses.
  * **Inbound traffic** reaches your services only through the infrastructure's Istio ingress gateway, and only for domains you've attached and automatic addresses you've asked for. It comes through the network load balancer, or, for an L7 domain, through the application load balancer. The gateway's port for the application load balancer admits only that load balancer's addresses. See [Load balancers](https://getinframan.online/docs/deploy/load-balancers/).
  * **Outbound traffic** leaves through a NAT gateway with a static IP address, so third parties can allow-list one address for all your services. A production infrastructure on AWS has one in each of its three zones, so three addresses. Web services receive the address, or the comma-separated list, as `INFRAMAN_EGRESS_IP`.
  * **AWS nodes** require IMDSv2 and use encrypted disks.



## The Kubernetes API

| How the cluster's API is reached
---|---
Google Cloud, hosted control plane| A public endpoint that accepts connections only from Inframan's own outbound addresses
Google Cloud, control plane in your project, with zero trust| A private endpoint, reachable only from your instance's network
Google Cloud, control plane in your project, without zero trust| A public endpoint that accepts connections only from your instance's own outbound address
AWS| A private endpoint, plus a public endpoint that accepts connections only from Inframan's outbound addresses

On Google Cloud, GKE's DNS-based endpoint is also enabled. It's protected by Google Cloud IAM, so only identities with access to your project can use it. On AWS, the cluster uses access entries and the identity that created it gets no administrator rights. Inframan's role is the only cluster administrator.

People reach the API with the [kubectl tunnel](https://getinframan.online/docs/provision/cluster-access/): TLS runs end to end from kubectl to the cluster, and kubectl's token lasts about an hour on Google Cloud and 15 minutes on AWS, and is never written to disk. Only Admins can open a tunnel.

## Zero-trust security

Zero-trust security is a choice you make when you [create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/). It's off by default.

When it's on:

  * With the control plane in your own Google Cloud project, the cluster's API has a private endpoint only, and your instance reads the monitoring stack over a private network. See [How Inframan reads your monitoring data](https://getinframan.online/docs/secure/network/#how-inframan-reads-your-monitoring-data).
  * Every application pod gets an Istio sidecar, and traffic between sidecars uses mutual TLS.
  * An authorization policy admits traffic from inside the cluster and from the ingress gateway.
  * PostgreSQL and Redis get a network policy that refuses every connection except from the services [connected](https://getinframan.online/docs/deploy/connections/) to them.
  * The cluster enforces Kubernetes network policies.



It costs roughly one extra system node, plus about 100m of CPU per pod for the sidecar.

**Warning**

Mutual TLS runs in **permissive** mode: a pod still accepts plain connections from a client without a sidecar. Strict mode, and turning zero trust on or off for an existing infrastructure, aren't available.

Without zero trust, PostgreSQL and Redis are reachable from any pod in the cluster, and are protected by their passwords.

## Sign-in in front of a service

On Google Cloud, a service, a domain or a whole infrastructure can be put behind **Identity-Aware Proxy** : only people and groups you name, signed in with Google, reach it. The gateway refuses a request to a protected path that IAP didn't let through, so a path is never open while its sign-in is being set up. See [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/).

## Encryption in transit

Connection| Protection
---|---
Visitors to your domains| TLS with a Let's Encrypt certificate, renewed automatically. HTTP is redirected to HTTPS. On an L7 domain TLS ends at the application load balancer, which forwards to the gateway over HTTP inside your cloud's network.
Your browser to the console| TLS
Services to PostgreSQL| TLS is required by the connection URL
kubectl to the cluster| TLS end to end, through the tunnel
Inframan to your monitoring data| Mutual TLS where it crosses a public network. See below.
Between services| Mutual TLS between sidecars, with zero-trust security on

## How Inframan reads your monitoring data

Prometheus, Loki and Tempo have no public address. When you open a chart, Inframan checks your permissions and reads the data for you.

Where your instance has a private network path to the cluster, Inframan reads over it. That's a Google Cloud infrastructure with zero trust, created by a control plane in your own project. Everywhere else, including every AWS infrastructure and every infrastructure without zero trust, it reads through the infrastructure's own load balancer:

  * On a dedicated hostname that never resolves in public DNS.
  * Only with **mutual TLS**. Each infrastructure has its own certificate authority, created in and kept in your cloud account's secret manager. Inframan's client certificates last one hour.
  * Only `GET` requests to the read endpoints the console uses. Everything else is refused at the gateway.



Alerts flow the other way: the cluster's AlertManager sends them out to Inframan. To keep the platform's components healthy, Inframan's watcher reads their state through the cluster's API, the same way Inframan deploys. See [Self-healing](https://getinframan.online/docs/monitor/self-healing/).
