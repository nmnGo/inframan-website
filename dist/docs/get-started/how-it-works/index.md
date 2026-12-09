# How Inframan works

The control plane, your cloud account, and how Inframan acts in it without holding a key.

[Read on the web](https://getinframan.online/docs/get-started/how-it-works/)

Inframan has two halves: a **control plane** , which is the console, the API and the engine that runs every long-running operation, and **your infrastructures** , which live in your own cloud accounts.

Diagram notation


    flowchart TB
      subgraph cp [Inframan control plane]
        UI[Console, CLI and AI assistants] --> API[API with role checks]
        API --> WF[Durable workflows]
        WF --> W[Cloud workers]
      end
      subgraph acct [Your cloud account]
        ID[Identities you created]
        subgraph infra [Infrastructure]
          K8s[Kubernetes cluster]
          Reg[Registry]
          Mon[Monitoring stack]
        end
      end
      GH[GitHub] -- push webhook --> API
      W -- act as --> ID
      ID --> infra
      Mon -- alerts --> API


## The control plane

The control plane is where you work: the console, the CLI and the MCP server that AI assistants connect to all go through the same API, and the API checks your role on every request.

Everything that takes longer than a request, such as provisioning a cluster, building an image, deploying a revision or tearing an infrastructure down, runs as a **durable workflow**. A workflow survives restarts and picks up where it was, so a long provisioning run isn't lost if a server restarts halfway through.

The control plane runs in one of two places:

  * **Hosted by Inframan.** We run the console and API for you. Your infrastructures are still created in your own cloud accounts.
  * **In your own Google Cloud project.** The control plane runs on a virtual machine in your project, with its own console address, and its database is backed up continuously to a bucket in your project.



## How Inframan acts in your cloud

Inframan never stores a key to your cloud. When you [connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/), you run a script that creates an identity in your account and allows only your instance to use it:

  * On **Google Cloud** , your instance's controller may impersonate a service account in your project.
  * On **AWS** , a role in your account trusts only an identity token signed for your instance.



Only the cloud workers ever act as that identity. Everything they do is recorded in your own Cloud Audit Logs or CloudTrail. Delete the identity and Inframan's access ends. See the [permissions reference](https://getinframan.online/docs/provision/permissions/).

## Your infrastructures

An infrastructure is a Kubernetes cluster, GKE or EKS, with its network, registry and platform apps. It runs your applications and stores their metrics, logs and traces. See [What every infrastructure includes](https://getinframan.online/docs/provision/landing-zone/).

[![The Apps tab: the platform components every infrastructure has \(CI/CD, Gateway, Monitoring\) and the open-source apps installed beside them](https://getinframan.online/assets/docs/infra-apps.webp)](https://getinframan.online/assets/docs/infra-apps.webp)The Apps tab: the platform components every infrastructure has (CI/CD, Gateway, Monitoring) and the open-source apps installed beside them

Information flows in both directions:

  * **Into the cluster:** deploys, through the cluster's API, as the identity you created.
  * **Watching the cluster:** a watcher in Inframan's workers follows the platform's own components through the cluster's API, and Inframan decides whether to fix a failure or hand it to a person. See [Self-healing](https://getinframan.online/docs/monitor/self-healing/).
  * **Out of the cluster:** alerts, from the cluster's AlertManager to Inframan, which sends your services' own alerts to the [notification channels](https://getinframan.online/docs/monitor/notifications/) of the alert groups your `inframan.yaml` names.
  * **Reads on demand:** when you open a chart, Inframan reads the cluster's monitoring stack for you, over a private network or mutual TLS. See [Network security](https://getinframan.online/docs/secure/network/#how-inframan-reads-your-monitoring-data).



## From push to production

  1. You push to GitHub. GitHub notifies Inframan.
  2. Inframan matches the push to your application's [pipelines](https://getinframan.online/docs/deploy/pipelines/).
  3. Each changed service is built in your own cloud account, from its `Dockerfile`, and pushed to your registry. Its image is scanned for vulnerabilities.
  4. Pre-deploy steps run inside the cluster, then the services are deployed as one new [revision](https://getinframan.online/docs/deploy/revisions/).
  5. When every service is healthy, traffic moves to the new revision. If one isn't, traffic stays where it was.
