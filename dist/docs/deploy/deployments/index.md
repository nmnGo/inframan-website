# Deployments

What you run on an infrastructure: a repository, published images, a Helm chart or one agent. Each kind is a deployment of its own, and opens onto what it is.

[Read on the web](https://getinframan.online/docs/deploy/deployments/)

A **deployment** is something you run on an infrastructure. There are four kinds, and each one opens onto what it is: a chart deployment onto its chart, an agent deployment onto its agent.

Kind| What it holds| Described by| A change is
---|---|---|---
**Repository**|  Services built from your code, agents, published images, and the PostgreSQL and Redis it declares| `inframan.yaml` in a GitHub repository| A push, or a pull request Inframan opens for you
**Images**|  One or more published images working together, agents, and the PostgreSQL and Redis it declares| A manifest Inframan keeps, as numbered versions| A new version of the manifest, released when it's saved
**Helm chart**|  One chart from a public chart repository, at an exact version, with its values| A manifest with a `chart:` section| A new version of the manifest, installed as an upgrade
**Agent**|  One agent, and nothing else| A manifest that holds the agent| A new version of the manifest, released when it's saved

PostgreSQL and Redis aren't a kind of their own. Install one from the infrastructure's app store, and any deployment on the infrastructure can connect to it. Or declare one in a deployment's `appstore:` section, and it belongs to that deployment. See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/).

**Note**

The console says deployment. `inframan.yaml` and the API say **application** : `application:` names it, every tool takes an `application_id`, and each read says its `kind`. A release builds and deploys each of its services in a **run** , which the console lists as **Runs** and the API calls a deployment.

## Which kind

  * **Your own code, in GitHub:** a repository deployment. A push that one of its pipelines matches is a release. See [Deploy a repository](https://getinframan.online/docs/deploy/create-application/).
  * **Software someone publishes as an image** , such as Metabase or Kafka: an images deployment, with no repository and no build. To run one beside your own code, add it to your repository's `inframan.yaml` as a service with an `image:` instead.
  * **Server software published as a Helm chart** , such as NATS, Qdrant or an operator: a chart deployment.
  * **An agent that needs no repository** , such as an assistant that answers from what you give it or a report on a schedule: an agent deployment. An agent that reads or changes your code is a service of your repository's file instead. See [Agents](https://getinframan.online/docs/agents/overview/).



## Deploy one

**Choose the kind**

Go to **Deployments** and click **Deploy**. The **New deployment** page asks what you're deploying: **Repository** , **Images** , **Helm chart** or **Agent**. The kind you chose is in the page's address as `?kind=`, so a link can open one form directly.

**Fill in its form**

  * **Repository:** the GitHub account, repository and branch, a name, and the pipelines that release it. Inframan opens a pull request that adds `inframan.yaml` to the repository, and merging it is the first release. See [Deploy a repository](https://getinframan.online/docs/deploy/create-application/).
  * **Images:** its **Name** , **Namespace** and **Infrastructure** , then under **Services** each service's name, type, image, tag and port, or under **Manifest** the whole manifest. It needs no pipeline: one can be linked later from its **Settings**. **Create and release** keeps the manifest's first version and releases it.
  * **Helm chart:** a name, the infrastructure, the chart's repository, name and exact version, its values, what it offers other services, and the secrets it reads. **Check** renders it against the cluster and lists what it would make, and what Inframan refuses, before you create it.
  * **Agent:** its **Name** , **Namespace** and **Infrastructure** ; **Start from** , a **Blank agent** or a template; its **Instructions** and **Model** ; **How it runs** , **Always on** or **On demand** ; for an always-on agent, **A public address** , on unless you turn it off; and its budget, **Per conversation** or **Per run** , **Per day** and **Per month**. **Create and release** creates it, releases the agent and opens its page. It's held, saying why, until the form is complete, and on an infrastructure that can't run agents yet, with **Open the Agents app**.



GitHub needs to be connected for a repository deployment only: without it, **Repository** says **Connect GitHub first** , with **Open GitHub settings**. Images, charts and agents deploy without it.

## What each one opens onto

Kind| Its page
---|---
Repository, Images| **Overview** , with its last release, its services and the PostgreSQL and Redis it declares, then **Releases** , **Logs** , **Metrics** , **Variables** , **Activity** and **Settings**. An images deployment's **Settings** has its **Manifest**.
Helm chart| **Overview** , with what the chart runs now, then **Settings** , where its manifest is checked and saved, **Versions** , **Logs** and **Activity**.
Agent| The agent's own page: **Overview** , **Conversations** or **Runs** , **Releases** , **Logs** , and **Settings** , where its manifest is edited and its **Deactivate** and **Delete forever** are. Until its first release has made the agent, it says the agent is being released.

In the header, an agent deployment is one level, the deployment itself, rather than a deployment with an agent under it.

## The list

**Deployments** lists every deployment of the instance, every kind side by side, each with its kind. A file released to several infrastructures is one card that names each of them. Each card says what matters for its kind:

Kind| Its card shows
---|---
Repository| Its repository and branch, and its last run
Images| How many images it runs and which, and its agents
Helm chart| Its chart and version, and how its install stands
Agent| Whether it's always on or on demand, its model, its status and what it spent this month

Filter the list by kind: **All** , **Repository** , **Images** , **Helm chart** or **Agent** , each with how many there are. The filter is kept in the address as `?kind=`, so a filtered list can be shared, and **Deploy** opens the form of the kind it keeps. Search by name, repository, branch, chart or image.

The list is at `/deployments`, a deployment at `/deployments/<id>`, one of its services at `/deployments/<id>/services/<id>`, and the form at `/deployments/new?kind=`. An agent deployment opens on its agent's page, at `/agents/<id>`. An address under `/applications`, from before, opens the same page under `/deployments`.

## Images deployments

An images deployment runs published container images as they are: nothing is cloned and nothing is built. Its manifest is written in `inframan.yaml`'s schema, every service with an `image:`, and everything else works as it does in a repository's file: scaling, domains, connections, variables, secrets, alerts and the `appstore:` section.


    version: v1
    application: orders
    services:
      api:
        type: web
        port: 8080
        image:
          repository: ghcr.io/acme/orders-api
          tag: "1.4.2"
        auto_domain: true
        connections:
          DATABASE_URL: postgres/orders
      worker:
        type: worker
        image:
          repository: ghcr.io/acme/orders-worker
          tag: "1.4.2"
        connections:
          DATABASE_URL: postgres/orders


  * Images are pulled from public registries, and each tag is resolved to its digest when it's released, so a tag pushed again changes nothing until the manifest does.
  * Every change keeps the manifest's next version and releases it: a new tag (**Run another version** on the service's page), a service added, a change staged on a service's page, or an edit of the manifest under **Settings** → **Manifest**. A revision says which version it ran.
  * A version that no longer declares a service, an agent or an app store item the deployment runs is refused when it's saved. Delete it with **Delete…** instead, which keeps the next version and releases it. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).



## Chart deployments

A chart deployment installs one Helm chart from a public repository, at an exact version, with its values. It has no services, revisions or traffic: the chart is what it runs.


    version: v1
    application: nats
    chart:
      repository: https://nats-io.github.io/k8s/helm/charts
      name: nats
      version: 1.3.7
      values:
        config:
          jetstream:
            enabled: true
      exposes:
        NATS_URL:
          service: nats
          port: 4222
          url: "nats://{host}:{port}"


  * **Check** renders a version against the cluster before you save it, and lists what it would make and what's refused: anything that reaches past the deployment's namespace or onto a node. A chart that asks for powers across the cluster, such as an operator, waits for an Admin to approve them.
  * Each saved version is installed as an upgrade, and rolled back to the last good version when it fails.
  * What the chart offers, under `exposes`, any service of the infrastructure connects to in one line: `NATS_URL: chart/nats/NATS_URL`.
  * A deployment runs one chart. Charts that work together are deployments of their own, connected through what each one offers. A `chart:` section in a repository's `inframan.yaml` is refused.



## Agent deployments

An agent deployment holds one agent, named after the deployment, and nothing else. Inframan keeps its manifest as numbered versions, as it keeps an images deployment's, so it has no repository: its instructions are written in it as `prompt:`, and its knowledge as files given inline.


    version: v1
    application: support
    services:
      support:
        type: agent
        agent:
          run: always
          prompt: |
            You answer developers' questions about Acme's API.
            Answer only from your knowledge, and link the page you used.
          knowledge:
            - path: api/authentication.md
              url: https://docs.acme.example/api/authentication
              content: |
                Every request carries an API key in the Authorization header.
          budget: {conversation: "$0.40", day: "$10", month: "$150"}
        auto_domain: true


  * **Deploy** → **Agent** writes it from a blank agent or a template. Of the templates, **Docs Q &A** is offered there, with the text it answers from given in the form. The **Incident analyser** and **Issue to pull request** work in a repository, so they're services of a repository's file instead.
  * An always-on agent with **A public address** on is served at its automatic address, under the infrastructure's domain. With it off, it's reached inside the cluster alone.
  * Its page is the agent's. **Settings** edits its manifest, and each version you save is released.
  * With no repository, its file can't have a `push` or `pull_request_merged` trigger, `repository: true`, or `open_pull_request` under `approve`: each is refused when the manifest is saved. An on-demand agent's runs start with an empty workspace.
  * **Deactivate** stops it and keeps its record and history, so reactivating it releases it again. **Delete forever** removes it for good.



## With an AI assistant

Every read says a deployment's `kind`, `repository`, `images`, `chart` or `agent`, and `list_applications` takes `kind` to list one kind or several. An agent deployment's read also names its agent, `agent_service_id`, and an images deployment's says its `image_count`. An assistant creates each kind with its own tool:

Kind| Tool
---|---
Repository| `create_application`, from the repository's `inframan.yaml`
Images| `create_image_application`, given the infrastructure and the manifest
Helm chart| `create_chart_application`, after `preview_chart_application` has checked the manifest
Agent| `create_agent_deployment`, given an `agent:` block or a template, and for an always-on agent `auto_domain`

## Read next

**[App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/)**

Declare the PostgreSQL and Redis a deployment runs with, and its release installs them.

**[Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/)**

A file adds, never removes. Delete in the console, and keep the data you choose.

**[Branches](https://getinframan.online/docs/deploy/branches/)**

The branch a release builds, and the branch a pull request offers first.

**[inframan.yaml reference](https://getinframan.online/docs/deploy/inframan-yaml/)**

Every field of the file, with its default and how it's validated.
