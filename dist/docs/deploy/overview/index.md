# Deploy

Push to GitHub and Inframan builds, releases and routes your application on your own infrastructure, as one versioned revision.

[Read on the web](https://getinframan.online/docs/deploy/overview/)

What you run on an infrastructure is a **deployment** : a repository, published images, a Helm chart or one agent. See [Deployments](https://getinframan.online/docs/deploy/deployments/) for the four kinds. This section is mostly about the first.

You describe a repository's deployment once, in an `inframan.yaml` at the root of the repository. From then on, a push to a matching branch is a release: Inframan builds each service that changed, runs your migrations, deploys everything as one new **revision** , and moves traffic to it only when every service is healthy.

The whole pipeline runs on your infrastructure. Builds happen in your cluster or your project, images go to your registry, and there's no third-party CI service in the path.

[![A repository deployment: its last release \(revision 198, 14 services\), a right-sizing hint, and every service with the commit it serves](https://getinframan.online/assets/docs/app-overview.webp)](https://getinframan.online/assets/docs/app-overview.webp)A repository deployment: its last release (revision 198, 14 services), a right-sizing hint, and every service with the commit it serves

A release adds whatever the file declares and the deployment lacks, a service, an agent, a PostgreSQL or a Redis, and never deletes anything: a file that drops one stops its release. Deleting is done in the console. See [Deleting resources and kept data](https://getinframan.online/docs/deploy/deleting-resources/).

## What a push does

Diagram notation


    flowchart LR
      A[git push] --> B[Match pipelines]
      B --> C[Build changed services]
      C --> D[Pre-deploy steps]
      D --> E[Deploy the new revision]
      E --> F[Post-deploy steps]
      F --> G{All services healthy?}
      G -- Yes --> H[Move traffic]
      G -- No --> I[Keep traffic on the last revision]


  1. GitHub tells Inframan about the push. Inframan finds the [pipelines](https://getinframan.online/docs/deploy/pipelines/) whose event and branch pattern match.

[![The infrastructure's Pipelines with a pipeline's name, event and branch, push on master, boxed](https://getinframan.online/assets/docs/steps/deploy-overview-1.webp)](https://getinframan.online/assets/docs/steps/deploy-overview-1.webp)The infrastructure's Pipelines with a pipeline's name, event and branch, push on master, boxed
  2. Each service's image is built from its `Dockerfile`. A service whose files didn't change reuses its last image. See [Builds](https://getinframan.online/docs/deploy/builds/).

[![A release's steps on a service's Deployments tab with Build image boxed](https://getinframan.online/assets/docs/steps/deploy-overview-2.webp)](https://getinframan.online/assets/docs/steps/deploy-overview-2.webp)A release's steps on a service's Deployments tab with Build image boxed
  3. **Pre-deploy steps** run as Kubernetes Jobs inside the cluster, with the service's own environment, so database migrations can reach the database.

[![The same release's steps with a pre-deploy step boxed](https://getinframan.online/assets/docs/steps/deploy-overview-3.webp)](https://getinframan.online/assets/docs/steps/deploy-overview-3.webp)The same release's steps with a pre-deploy step boxed
  4. Every service is deployed as part of a new, numbered revision, and Inframan waits for it to become ready.

[![An application's Deployments with revision 198, its 14 services and duration, boxed](https://getinframan.online/assets/docs/steps/deploy-overview-4.webp)](https://getinframan.online/assets/docs/steps/deploy-overview-4.webp)An application's Deployments with revision 198, its 14 services and duration, boxed
  5. **Post-deploy steps** run, for example to warm a cache or notify another system.

[![The pipeline editor with the post_deploy phase and its Add button boxed](https://getinframan.online/assets/docs/steps/deploy-overview-5.webp)](https://getinframan.online/assets/docs/steps/deploy-overview-5.webp)The pipeline editor with the post_deploy phase and its Add button boxed
  6. When every service is up, traffic moves to the new revision. If any service fails, traffic stays where it was and you're alerted.

[![An application's Revisions with Send all traffic to the latest revision and the active revision at 100% boxed](https://getinframan.online/assets/docs/steps/deploy-overview-6.webp)](https://getinframan.online/assets/docs/steps/deploy-overview-6.webp)An application's Revisions with Send all traffic to the latest revision and the active revision at 100% boxed



## Why it's built this way

**[Releases are revisions](https://getinframan.online/docs/deploy/revisions/)**

Every release is an immutable snapshot of all your services. Send traffic to the latest, pin an older one, or split traffic between them. Rollback is one change.

**[Services talk to their own release](https://getinframan.online/docs/deploy/connections/)**

A service that calls another reaches the version that shipped with it, even while you split traffic at the edge.

**[Config lives in your repo](https://getinframan.online/docs/deploy/inframan-yaml/)**

`inframan.yaml` is the source of truth. Changes you make in the console become a pull request, so nothing drifts from Git.

**[Free TLS for every domain](https://getinframan.online/docs/deploy/domains/)**

Attach a domain and it gets a Let's Encrypt certificate that renews itself, with HTTP redirected to HTTPS.

## What you need

  * A **Ready** infrastructure. See [Create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/).
  * **GitHub** connected to Inframan, for a repository. See [Connect GitHub](https://getinframan.online/docs/deploy/connect-github/).
  * A **Dockerfile** for each service Inframan builds. A published image and an [agent](https://getinframan.online/docs/agents/overview/) need none.
  * A **domain** , if the deployment should be reachable from the internet at a name of your own. Services have no public address until you give them a domain or an [automatic address](https://getinframan.online/docs/deploy/domains/#automatic-addresses). See [Custom domains](https://getinframan.online/docs/deploy/domains/).



## Start here

**[Deployments](https://getinframan.online/docs/deploy/deployments/)**

The four kinds you can deploy, and which to choose.

**[Deploy a repository](https://getinframan.online/docs/deploy/create-application/)**

Pick a repository and Inframan opens a pull request with your `inframan.yaml`.

**[inframan.yaml reference](https://getinframan.online/docs/deploy/inframan-yaml/)**

Every field, its default and how it's validated.

**[App store items](https://getinframan.online/docs/deploy/app-store-items/)**

Declare the PostgreSQL and Redis a deployment runs with, and its release installs them.
