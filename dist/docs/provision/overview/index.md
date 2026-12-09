# Provision

Turn a Google Cloud project or AWS account into a ready-to-deploy Kubernetes platform: cluster, network, ingress, builds and monitoring in one step.

[Read on the web](https://getinframan.online/docs/provision/overview/)

An **infrastructure** is a Kubernetes cluster in your own cloud account, plus everything an application needs around it: a network, a load balancer with automatic TLS, a container registry, a build system, and a complete monitoring stack. You create one from a single form. Inframan provisions it, installs the platform on it, and keeps it reconciled for as long as it exists.

[![An infrastructure's overview: its cluster and network, its load balancer address and registry, and what needs a look now — alerts, incidents, vulnerabilities and investigations](https://getinframan.online/assets/docs/infra-overview.webp)](https://getinframan.online/assets/docs/infra-overview.webp)An infrastructure's overview: its cluster and network, its load balancer address and registry, and what needs a look now — alerts, incidents, vulnerabilities and investigations

Your cloud bill stays yours. Every node, disk, load balancer and bucket is created in your account and billed by your cloud provider.

**[No keys, ever](https://getinframan.online/docs/provision/permissions/)**

Inframan never stores a credential for your cloud. On Google Cloud it impersonates a service account you create. On AWS it assumes a role that trusts only your instance's own identity.

**[A complete landing zone](https://getinframan.online/docs/provision/landing-zone/)**

Every infrastructure comes with an Istio ingress, Let's Encrypt certificates, a registry, builds, and metrics, logs and traces.

**[Add-ons from an infrastructure's Apps tab](https://getinframan.online/docs/provision/add-ons/overview/)**

PostgreSQL with point-in-time restore and Redis on non-production infrastructures, plus object storage and serverless scaling.

**[A teardown that cleans up](https://getinframan.online/docs/provision/destroy-infrastructure/)**

Destroying an infrastructure removes the cluster, network, disks and volumes, and hands back anything it couldn't delete as a script.

## How provisioning works

Diagram notation


    flowchart LR
      A[Connect a cloud account] --> B[Create an infrastructure]
      B --> C[Network and cluster]
      C --> D[One-time setup script]
      D --> E[Platform apps]
      E --> F[Ready to deploy]


  1. **Connect a cloud account.** You run a short script that Inframan generates, and Inframan verifies it can act in your account before you provision anything. See [Connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/).

[![The Cloud accounts settings page with Add cloud account boxed](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-1.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-1.webp)The Cloud accounts settings page with Add cloud account boxed
  2. **Create an infrastructure.** Pick a region, node pools and a few options. See [Create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/).

[![The Configure Your Infrastructure form with Infrastructure name filled in as staging and the Region selector boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-5.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-5.webp)The Configure Your Infrastructure form with Infrastructure name filled in as staging and the Region selector boxed
  3. **Run one setup script.** Once the cluster exists, provisioning pauses once so you can create the identities that need the cluster to exist, such as the build identity. Run the script, click **Verify** , and provisioning carries on by itself.

  4. **Deploy.** The infrastructure is ready when its build system is installed. From there you [deploy applications](https://getinframan.online/docs/deploy/overview/) and install [add-ons](https://getinframan.online/docs/provision/add-ons/overview/).

[![An infrastructure overview with its Ready status boxed](https://getinframan.online/assets/docs/steps/provision-overview-4.webp)](https://getinframan.online/assets/docs/steps/provision-overview-4.webp)An infrastructure overview with its Ready status boxed



## Supported clouds

| Google Cloud| AWS
---|---|---
Kubernetes| GKE| EKS, with nodes from Karpenter
Application nodes| Pools limited by total vCPU: on non-production, on the cheapest machines of a series that fit, as Karpenter places them; on production, each pool keeps one machine type| Karpenter node pools limited by total vCPU
Public entry point| A reserved static IP| A Network Load Balancer with an Elastic IP per zone
Container registry| Artifact Registry| Amazon ECR
Builds| In the cluster, or on builder machines with the control plane in your own project| In the cluster
Monitoring stack| With the platform's other components on non-production, its own pool on production| The system node pool
Secrets| Secret Manager| AWS Secrets Manager

AWS is available on Inframan's hosting. An instance whose control plane runs in your own Google Cloud project provisions on Google Cloud.

## Production and non-production

Each infrastructure is created as one of two kinds:

  * **Non-production** runs in one zone, and the platform's nodes are Spot. Web services on [Knative](https://getinframan.online/docs/provision/add-ons/knative/) can scale to zero, and everything of the platform's but builds runs on the system pool, the monitoring stack included.
  * **Production** runs across three zones, and the platform's nodes are on-demand. Web services keep two replicas by default and don't scale to zero, and on Google Cloud the monitoring stack has a node pool of its own.



The [PostgreSQL](https://getinframan.online/docs/provision/add-ons/postgresql/) and [Redis](https://getinframan.online/docs/provision/add-ons/redis/) add-ons are for non-production infrastructures. See [Node pools](https://getinframan.online/docs/provision/node-pools/) for every pool each kind gets.

## Current limits

  * **One infrastructure, with your own control plane.** An instance whose control plane runs in your own Google Cloud project can have one infrastructure, on Google Cloud. On Inframan's hosting there's no limit, and every infrastructure builds in its own cluster.
  * **Zero trust is chosen at creation.** You can't switch it on or off later. See [Network security](https://getinframan.online/docs/secure/network/).
  * **Application pools can be changed after creation,** under the infrastructure's **Settings** → **Node pools** : on AWS, and on a non-production Google Cloud infrastructure. See [Node pools](https://getinframan.online/docs/provision/node-pools/#change-pools-after-creation).



## Next steps

**[Connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/)**

Run the setup script for your Google Cloud project or AWS account.

**[Create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/)**

Every field, its default, and what happens after you click provision.
