# Deploy a repository

Deploy a GitHub repository. Inframan detects its services and opens a pull request with its inframan.yaml, and merging it is the first release.

[Read on the web](https://getinframan.online/docs/deploy/create-application/)

A **repository deployment** is a GitHub repository and branch, deployed to one or more infrastructures. Each deployable part of it, such as an API or a worker, is a **service**. In `inframan.yaml` and the API it's an **application**. To deploy published images, a Helm chart or an agent with no repository, see [Deployments](https://getinframan.online/docs/deploy/deployments/).

Creating the deployment doesn't release anything by itself. Inframan detects your services, then opens a pull request that adds an `inframan.yaml` to the repository. Merging that pull request is your first release.

## Before you begin

  * A **Ready** infrastructure with at least one application node pool. See [Create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/).
  * [GitHub connected](https://getinframan.online/docs/deploy/connect-github/), with the app installed on the repository.
  * A `Dockerfile` for each service.
  * Optionally, an active [custom domain](https://getinframan.online/docs/deploy/domains/) for each service that should be public. You can add one later.



## Deploy it in the console

**Start**

Go to **Deployments** and click **Deploy**. On **New deployment** , choose **Repository**. Until GitHub is connected it says **Connect GitHub first** , with **Open GitHub settings**.

**Pick the code**

Choose the **GitHub account** , the **GitHub repository** and the **Branch** , which becomes the deployment's default branch. Inframan reads the repository while it shows **Detecting project structure...**.

If the repository's `inframan.yaml` declares several applications, choose one in **Application**.

[![The repository form with GitHub account, GitHub repository and Branch boxed](https://getinframan.online/assets/docs/steps/deploy-create-application-2.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-2.webp)The repository form with GitHub account, GitHub repository and Branch boxed

**Name it**

Enter the deployment's **name** and the **Namespace** , which defaults to the name. Both are permanent: Inframan uses them to find the deployment's workloads, so they can't change after creation.

[![Application name and Namespace, both filled in as payments, boxed](https://getinframan.online/assets/docs/steps/deploy-create-application-3.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-3.webp)Application name and Namespace, both filled in as payments, boxed

**Choose where it runs**

Under **Pipelines** , every pipeline is selected, each tagged with its infrastructure's tag. The pipelines you leave selected decide which infrastructures the deployment is created on and which pushes release it. See [Pipelines](https://getinframan.online/docs/deploy/pipelines/).

[![The Pipelines list, every pipeline selected and tagged with its infrastructure's tag, boxed](https://getinframan.online/assets/docs/steps/deploy-create-application-4.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-4.webp)The Pipelines list, every pipeline selected and tagged with its infrastructure's tag, boxed

**Review the services**

**Services** shows a card for each service Inframan detected, with its **Port** , **Path** , start command, **Domains** and **Automatic HTTPS address**. A web service with neither a domain nor an automatic address is reachable only inside the cluster. Click **Configure** on a card for its **Environment** , **Scaling** and **Network** settings.

**Tip**

Open **Scaling** and choose the **Autoscaling mode**. **Request-based (KPA)** needs [Knative](https://getinframan.online/docs/provision/add-ons/knative/) on the infrastructure. If Knative isn't installed, choose **Resource-based (HPA)** or **Fixed**.

Secrets can't be set here. Add them after creation. See [Environment variables and secrets](https://getinframan.online/docs/deploy/environment-variables/).

[![A detected service's card with its Port, Path and Domains, and its Configure button boxed](https://getinframan.online/assets/docs/steps/deploy-create-application-5.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-5.webp)A detected service's card with its Port, Path and Domains, and its Configure button boxed[![The Configure panel with the Scaling tab and Autoscaling mode boxed](https://getinframan.online/assets/docs/steps/deploy-create-application-5b.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-5b.webp)The Configure panel with the Scaling tab and Autoscaling mode boxed

**Open the pull request**

Click **Open PR for N services** , choose the **Base branch** the pull request should target, and create it. See [Branches](https://getinframan.online/docs/deploy/branches/).

Inframan opens a pull request titled **Inframan: register <application>** that adds `inframan.yaml` to the root of the repository.

[![Open PR for 3 services boxed under the service cards](https://getinframan.online/assets/docs/steps/deploy-create-application-6.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-6.webp)Open PR for 3 services boxed under the service cards[![The Create config PR dialog with the base branch choice and Create PR boxed](https://getinframan.online/assets/docs/steps/deploy-create-application-6b.webp)](https://getinframan.online/assets/docs/steps/deploy-create-application-6b.webp)The Create config PR dialog with the base branch choice and Create PR boxed

**Merge to release**

Review the file and merge. The merge is a push to the base branch, so it releases on every selected pipeline whose branch pattern matches it. Watch it on the deployment's **Releases** tab, or in the commit's status checks on GitHub.

**Warning**

If the repository already has an `inframan.yaml`, the pull request replaces it with one written from the form. Check the diff before you merge, and keep anything the form doesn't cover, such as other applications' sections, workers and comments.

## How services are detected

  * **With an`inframan.yaml`:** its `services:` are the deployment's services, exactly, and its `appstore:` the PostgreSQL and Redis it declares. An invalid file is refused with the reason, so fix it and push before creating the deployment.
  * **Without one:** Inframan looks for a `Dockerfile` and for language files such as `package.json`, `go.mod`, `requirements.txt`, `Gemfile`, `pom.xml` and `Cargo.toml`, at the root and one directory down. Two or more directories with these files make a monorepo with one service per directory.



The console creates web services. To add a worker or a job, declare it in `inframan.yaml`. See [Services and runtimes](https://getinframan.online/docs/deploy/services/). To add a PostgreSQL or a Redis the deployment owns, declare it under `appstore:`. See [App store items in inframan.yaml](https://getinframan.online/docs/deploy/app-store-items/).

## Names

The deployment's name must be lowercase, unique in the instance, and match `application:` in `inframan.yaml`. Inframan doesn't rewrite a name you give it.

## Deploy it with an AI assistant

A connected assistant reads the repository with `detect_repository`, then creates the deployment with `create_application` from the repository's `inframan.yaml`. It refuses a file that's invalid, or one that leaves out `node_pool` when the infrastructure has several application pools. See [Connect an AI assistant](https://getinframan.online/docs/get-started/ai-assistants/).
