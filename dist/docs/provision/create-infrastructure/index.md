# Create an infrastructure

Every field on the create form, its default on each cloud, and what happens between clicking provision and deploying your first app.

[Read on the web](https://getinframan.online/docs/provision/create-infrastructure/)

Creating an infrastructure provisions a Kubernetes cluster and its network in a [connected cloud account](https://getinframan.online/docs/provision/cloud-accounts/), then installs the platform on it: ingress, certificates, builds and monitoring. It usually takes 10 to 15 minutes, plus the minute or two you spend running one setup script.

## Before you begin

  * A cloud account with the status **verified**.
  * The **Admin** role on your Inframan instance.



## Create it

**Open the form**

Go to **Infrastructures** and click **New Infrastructure**. If you have none yet, click **Provision Infrastructure**. The form is titled **Configure Your Infrastructure**.

[![The Infrastructure page with New Infrastructure boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-1.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-1.webp)The Infrastructure page with New Infrastructure boxed

**Choose the account and tag**

Pick a **Cloud account**. Only verified accounts are listed, and the cloud is taken from the account.

Choose the **tag**. It decides what kind of infrastructure you get:

  * **non-prod** : the cluster runs in one zone, and the platform's nodes are Spot. Web services on Knative can scale to zero, and everything of the platform's but builds runs on the system pool. The PostgreSQL and Redis add-ons are for this kind.
  * **prod** : the cluster runs across three zones, and the platform's nodes are on-demand. Web services keep two replicas by default and don't scale to zero. On Google Cloud the system pool is larger, and the monitoring stack gets a node pool of its own.



See [Node pools](https://getinframan.online/docs/provision/node-pools/) for the pools each kind gets.

[![The top of the Configure Your Infrastructure form with the Cloud account selector and the non-prod tag boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-2.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-2.webp)The top of the Configure Your Infrastructure form with the Cloud account selector and the non-prod tag boxed

**Decide on zero-trust security**

The **Zero-trust security** switch is off by default. Turn it on to get Kubernetes Network Policy on the cluster and an Istio sidecar in every application pod.

**Warning**

You can't change this after the infrastructure exists. Read [Network security](https://getinframan.online/docs/secure/network/) before you decide.

[![The Configure Your Infrastructure form with the Zero-trust security switch boxed, off](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-3.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-3.webp)The Configure Your Infrastructure form with the Zero-trust security switch boxed, off

**Choose where images are built**

  * **In this infrastructure** (the default) runs each build as a Job on the infrastructure's own build node pool, kept apart from the pools that serve traffic.
  * **Builder machines** runs builds on short-lived build machines that exist only for the build. Available on Google Cloud, when your control plane runs in your own project. On Inframan's hosting the form doesn't ask: every infrastructure builds in its cluster.



Both build from your `Dockerfile`. Builder machines can also build with buildpacks. See [Builds](https://getinframan.online/docs/deploy/builds/).

[![The Builds choice on the form with In this infrastructure and Builder machines boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-4.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-4.webp)The Builds choice on the form with In this infrastructure and Builder machines boxed

**Name it and pick a region**

Enter an **Infrastructure name** , unique within the cloud account, and choose a **Region**.

[![The form with Infrastructure name filled in as staging and the Region selector boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-5.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-5.webp)The form with Infrastructure name filled in as staging and the Region selector boxed

**Set up node pools**

Node pools hold your applications. The platform's own pools are added for you. Click **Add pool** for more than one.

**Google Cloud**

On a non-production infrastructure, each pool is a class, as a Karpenter node pool is on AWS: Inframan places its services on the cheapest machine of the series you choose that fits them, of any size, and makes and removes the GKE node pools it needs within the pool's limit. On a production infrastructure, each pool is one GKE node pool of `e2-standard-2` or `n2d-standard-2` machines, up to as many nodes as its limit holds, a third of them in each of the cluster's three zones, and it keeps that machine type.

Field| Default| Choices
---|---|---
Spot| Spot| Spot or On-demand. Spot nodes cost much less and can be reclaimed by Google at short notice.
Machine series| Cost-optimized `e2`| Cost-optimized `e2` or AMD `n2d`
Pool limit| 16 vCPU| The vCPU the pool may run in total: a multiple of 2, at most 1,000
Disk size| 50 GB| Each node's disk, 20 to 500 GB

No node runs until a service needs one. Nodes repair and upgrade themselves automatically.

**AWS**

Each pool is a Karpenter node pool. Karpenter picks the instance that fits the pods waiting to run, from the sizes and families you allow.

Field| Default| Choices
---|---|---
Spot| Spot| Spot or On-demand
Instance sizes| 2, 4 and 8 vCPU| 2, 4, 8 and 16 vCPU
Instance families| c, m and t| c, m, r and t
Pool limit| 32 vCPU| At least the largest size you allow, at most 1,000
Disk size| 50 GiB| 20 to 500 GiB

See [Node pools](https://getinframan.online/docs/provision/node-pools/) for how services choose a pool.

[![The node pools section of the form with the application-pool card and Add pool boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-6.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-6.webp)The node pools section of the form with the application-pool card and Add pool boxed

**Check the network ranges (Google Cloud)**

On Google Cloud the form fills in three ranges that don't overlap your other infrastructures: **Primary subnet** , **Pod CIDR** and **Service CIDR** , each a `/20`. The pod range limits how many pods each node can run, so keep it at least this large. On AWS the network is created for you as `10.0.0.0/16`.

[![The network section of the form with the Primary subnet, Pod CIDR and Service CIDR fields boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-7.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-7.webp)The network section of the form with the Primary subnet, Pod CIDR and Service CIDR fields boxed

**Provision**

Click **Provision cluster**.

[![The bottom of the form with Provision cluster boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-8.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-8.webp)The bottom of the form with Provision cluster boxed

## Watch it come up

The infrastructure page shows each step as it runs:

  1. **State bucket.** Where Inframan keeps the Terraform state for this infrastructure, in your account.
  2. **Network.** The VPC, subnets and NAT gateway.
  3. **Cluster.** The longest step.
  4. **One-time setup.** Provisioning pauses here. See the next section. On AWS, Karpenter and the EKS add-ons are installed after it.
  5. **Namespaces and priority classes.**
  6. **Platform apps.** CI/CD, the gateway and monitoring. See [What every infrastructure includes](https://getinframan.online/docs/provision/landing-zone/).



### The one-time setup

Once the cluster exists, a banner says **Provisioning is paused for one setup**. Some identities can only be created after the cluster exists, such as the identity your builds push images with. Copy the script, run it in Cloud Shell or AWS CloudShell, and click **Verify**. Provisioning continues by itself.

The [permissions reference](https://getinframan.online/docs/provision/permissions/) lists exactly what this script creates on each cloud.

### When it's ready

The infrastructure becomes **Ready** as soon as CI/CD is installed, so you can start creating applications. The gateway and monitoring may still be finishing. A deploy that needs the gateway waits for it, for up to 40 minutes.

## Statuses

Status| Meaning
---|---
**Provisioning**|  Steps are running.
**Needs setup**|  Waiting for you to run the one-time setup script.
**Ready**|  You can deploy.
**Partially ready**|  The cluster works, but a platform app didn't install. Click **Retry**.
**Failed**|  A step failed. The step shows the error. Click **Retry** to run it again with the same settings.
**Destroying**|  Teardown is running.
**Deletion failed**|  Teardown stopped. Click **Resume deletion**.
**Action required**|  Teardown finished, but left identities you need to delete. See [Destroy an infrastructure](https://getinframan.online/docs/provision/destroy-infrastructure/).

**Note**

**Google Cloud: pod range too small.** Before it creates the cluster, Inframan checks that the pod range can hold the system pool and your pools at their maximum size, and fails the cluster step with a clear error if it can't. Retrying won't help, because the range is part of the network. Destroy the infrastructure and create it again with a larger **Pod CIDR** or smaller maximums.

## With an AI assistant

A connected assistant can create an infrastructure with the `provision_infrastructure` tool, using the same fields. It creates billable resources in your account as soon as it runs. You still run the one-time setup script yourself. See [Connect an AI assistant](https://getinframan.online/docs/get-started/ai-assistants/).

## Limits

  * With the control plane in your own Google Cloud project, an instance can have **one infrastructure** , on Google Cloud. On Inframan's hosting there's no limit, and AWS is available.
  * **Zero-trust security** can't be changed after creation.
  * **Application pools** can be changed later under the infrastructure's **Settings** → **Node pools** , on AWS and on a non-production Google Cloud infrastructure. A production Google Cloud infrastructure keeps the pools it was created with. See [Node pools](https://getinframan.online/docs/provision/node-pools/#change-pools-after-creation).
