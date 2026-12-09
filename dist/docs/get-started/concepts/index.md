# Core concepts

The words used throughout Inframan and these docs, and how they relate.

[Read on the web](https://getinframan.online/docs/get-started/concepts/)

Diagram notation


    flowchart LR
      O[Organization] --> In[Instance]
      In --> CA[Cloud account]
      CA --> Inf[Infrastructure]
      Inf --> NP[Node pools]
      Inf --> AO[Add-ons]
      Inf --> App[Deployment]
      App --> S[Services]
      App --> R[Revisions]


Organization

Your company's account with Inframan. People belong to an organization, and have a role in it.

Instance

One Inframan control plane: a console, an API and everything they manage. Most organizations have one. Roles, cloud accounts and infrastructures belong to an instance.

Cloud account

A Google Cloud project or an AWS account that the instance may provision into. You connect it by running a script that creates the identity Inframan acts through. See [Connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/).

Infrastructure

A Kubernetes cluster, GKE or EKS, with its network, registry and platform apps, in one cloud account. Tagged production or non-production, which sets its defaults. See [Provision](https://getinframan.online/docs/provision/overview/).

Node pool

A group of nodes in an infrastructure. The platform keeps its own pools; you define application pools, and each service runs on one. See [Node pools](https://getinframan.online/docs/provision/node-pools/).

Platform apps and add-ons

**Platform apps** are what every infrastructure has: the gateway, CI/CD and monitoring. **Add-ons** are what you install from an infrastructure's **Apps** tab, under **Add app** : Knative, KEDA, PostgreSQL, Redis, Storage, Grafana, LikeC4, DbGate and Agents. See [Add-ons](https://getinframan.online/docs/provision/add-ons/overview/).

Deployment

What you run on an infrastructure, of one of four kinds: a **repository** , described by `inframan.yaml` at the root of a GitHub repository; **images** , published container images working together; a **Helm chart** ; or one **agent**. Each opens onto what it is. PostgreSQL and Redis aren't a kind: they're add-ons, installed from the app store or declared in a deployment's `appstore:`. See [Deployments](https://getinframan.online/docs/deploy/deployments/).

Application

What `inframan.yaml` and the API call a deployment: `application:` names it in the file, and every tool says application. See [Deployments](https://getinframan.online/docs/deploy/deployments/).

Service

One deployable part of a deployment, such as an API or a worker, built from one `Dockerfile` or run from a published image. Each entry under `services:` in `inframan.yaml` is a service. A release adds the services a file declares, and never deletes one: you delete it in the console. See [Deleting resources](https://getinframan.online/docs/deploy/deleting-resources/). Services are `web`, `worker`, `job` or `agent`. See [Services and runtimes](https://getinframan.online/docs/deploy/services/).

Agent

A model with instructions, knowledge and tools, run in your cluster: a service of `type: agent` in a deployment's file, or an agent deployment of its own. It's always on, answering at an address, or on demand, started by a person, a schedule, a webhook or an event. See [Agents](https://getinframan.online/docs/agents/overview/).

inframan.yaml

The file that describes a repository's deployment: its services, how they're built, scaled and connected, the PostgreSQL and Redis it declares, and how that differs between environments. It's the source of truth, and console changes to it arrive as pull requests. See the [reference](https://getinframan.online/docs/deploy/inframan-yaml/).

Pipeline

A trigger, a Git event and a branch pattern, plus steps that run before the build, before the deploy and after it. Pipelines decide which pushes release a deployment. See [Pipelines](https://getinframan.online/docs/deploy/pipelines/) and [Branches](https://getinframan.online/docs/deploy/branches/).

Run

One service's part of a release: clone, build, deploy. Its status moves from **PENDING** through **BUILDING** and **DEPLOYING** to **DEPLOYED** or **FAILED**. The console lists them as **Runs** ; the API calls each one a deployment. See [Releases and activity](https://getinframan.online/docs/monitor/releases-and-activity/).

Revision

An immutable, numbered snapshot of every service in a deployment, created by each release. Traffic goes to revisions: the latest, a fixed one, or a split. See [Revisions and traffic](https://getinframan.online/docs/deploy/revisions/).

Connection

A declared dependency from a service to another service or an add-on. Inframan fills in the address and orders deploys by it. See [Connections](https://getinframan.online/docs/deploy/connections/).

Env group

A named set of environment variables, plain or secret, that several services share. Env groups belong to an infrastructure. See [Environment variables and secrets](https://getinframan.online/docs/deploy/environment-variables/).

Domain

A hostname you attach to an infrastructure. It gets its own TLS certificate, and services use it to take public traffic. See [Custom domains](https://getinframan.online/docs/deploy/domains/).

## Finding your way in the console

The console follows the same hierarchy: **Instance** → **Infrastructure** → **Deployment** → **Service**. The header shows where you are, one name per level, and each name opens a menu of its siblings with their status, so you can move to another infrastructure, deployment or service without going back. Switching keeps the tab you're on where the other one has it. On a phone the levels fold into one button that opens them all. A chart deployment and an agent deployment are one level each: a chart deployment opens onto its chart, and an agent deployment onto its agent.

Under the header, each level has its own row of tabs, and the last is always **Settings** :

Level| Tabs
---|---
Instance| **Overview** , **Deployments** , **Infrastructures** , **Agents** , **Investigations** , **Activity** , **Settings**
Infrastructure| **Overview** , **Live view** , **Observability** , **Incidents & actions**, **Vulnerabilities** , **Pipelines** , **Apps** , **Settings**
Deployment| **Overview** , **Releases** , **Logs** , **Metrics** , **Variables** , **Activity** , **Settings**
Service| **Overview** , **Runs** , **Logs** , **Monitoring** , **Alerts** , **Vulnerabilities** , **Variables** , **Settings**

A chart deployment's tabs are **Overview** , **Settings** , **Versions** , **Logs** and **Activity**. An agent deployment's page is its agent's. See [Deployments](https://getinframan.online/docs/deploy/deployments/#what-each-one-opens-onto).

A level's **Settings** lists its sections on the left: an infrastructure's are **General** , **Node pools** , **Domains** , **Secrets** , **Env groups** , **Load balancer** , **Builds** and **Danger zone**.

**Search** in the header, or ⌘K (Ctrl K, or `/`), finds any infrastructure, deployment, service or agent by name, and any page by name, such as **Notifications** or **Vulnerabilities of prod**.
