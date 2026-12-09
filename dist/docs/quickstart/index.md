# Quickstart

Deploy a staging application with builds, TLS and monitoring. Use its automatic HTTPS address or connect a domain you own.

[Read on the web](https://getinframan.online/docs/quickstart/)

Deploy a staging service to your AWS or Google Cloud account and open it over HTTPS. Use an automatic HTTPS address or attach a domain you manage.

## Before you begin

You need:

  * An Inframan console you can sign in to, with the **Admin** role. If your team uses a hosted console, an Admin invites you by email.
  * A Google Cloud project with billing enabled, or an AWS account, where you can create IAM roles.
  * A GitHub repository with a `Dockerfile` that starts a web server. No app handy? See [A sample app](https://getinframan.online/docs/quickstart/#a-sample-app).
  * For the custom-domain steps in this guide, a domain or subdomain whose DNS you control, such as `hello.example.com`.



## 1\. Connect your cloud account

  1. Go to **Settings** → **Cloud accounts** and click **Add cloud account**.

[![The Cloud accounts settings page with Add cloud account boxed](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-1.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-1.webp)The Cloud accounts settings page with Add cloud account boxed
  2. Enter a name, choose the cloud, and enter the project ID or AWS account ID. Click **Continue**.

[![The Add a cloud account dialog with the name production and the project ID acme-prod-4821 filled in, and Continue boxed](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-2.webp)](https://getinframan.online/assets/docs/steps/provision-cloud-accounts-2.webp)The Add a cloud account dialog with the name production and the project ID acme-prod-4821 filled in, and Continue boxed
  3. Copy the script, run it in Cloud Shell or AWS CloudShell, then click **Verify**.

[![The account's setup dialog with Copy script and Verify boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-3.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-3.webp)The account's setup dialog with Copy script and Verify boxed



The account turns **verified**. Details: [Connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/).

## 2\. Create an infrastructure

  1. Go to **Infrastructures** and click **New Infrastructure**.

[![The Infrastructure page with New Infrastructure boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-1.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-1.webp)The Infrastructure page with New Infrastructure boxed
  2. Choose the cloud account, name the infrastructure, pick a region, and select the **non-prod** tag for this walkthrough.

[![The Configure Your Infrastructure form with Infrastructure name filled in as staging and the Region selector boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-5.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-5.webp)The Configure Your Infrastructure form with Infrastructure name filled in as staging and the Region selector boxed
  3. Click **Provision cluster**.

[![The bottom of the form with Provision cluster boxed](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-8.webp)](https://getinframan.online/assets/docs/steps/provision-create-infrastructure-8.webp)The bottom of the form with Provision cluster boxed
  4. When the page says **Provisioning is paused for one setup** , run the script it shows and click **Verify**.




Provisioning usually takes 10 to 15 minutes. Carry on with the next two steps while it runs. Details: [Create an infrastructure](https://getinframan.online/docs/provision/create-infrastructure/).

## 3\. Connect GitHub

  1. Go to **Settings** → **GitHub**.

[![The settings sidebar with GitHub boxed, opening the GitHub authentication page](https://getinframan.online/assets/docs/steps/provision-quickstart-7.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-7.webp)The settings sidebar with GitHub boxed, opening the GitHub authentication page
  2. Click **Connect Personal Account** , or **Connect Organization** for a GitHub organization.

[![The GitHub authentication page with Connect Personal Account and Connect Organization boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-8.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-8.webp)The GitHub authentication page with Connect Personal Account and Connect Organization boxed
  3. Create the app on GitHub, then install it on your repository.




Details: [Connect GitHub](https://getinframan.online/docs/deploy/connect-github/).

## 4\. Choose the service’s HTTPS address

For an eligible public staging service, set `auto_domain: true` under that service in `inframan.yaml` to request an [automatic HTTPS address](https://getinframan.online/docs/deploy/domains/#automatic-addresses). Then skip to [deploying the repository](https://getinframan.online/docs/quickstart/#5-deploy-the-repository). Follow the steps below for a custom hostname.

Once the infrastructure is **Ready** :

  1. Open it, then **Settings** → **Domains**. Copy the load balancer's IP address.

[![The infrastructure's Domains settings with Domains and the network load balancer's IP address boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-9.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-9.webp)The infrastructure's Domains settings with Domains and the network load balancer's IP address boxed
  2. At your DNS provider, create an **A record** for your domain pointing at that IP. On AWS there's an IP per zone: create a record for each.

  3. Back on **Domains** , enter your domain and add it.

[![The add-domain form with hello.example.com in the Domain field and Add domain boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-10.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-10.webp)The add-domain form with hello.example.com in the Domain field and Add domain boxed
  4. Wait for it to turn **active**. That's your Let's Encrypt certificate being issued.

[![A domain on the Domains list with its active status boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-11.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-11.webp)A domain on the Domains list with its active status boxed



Details: [Custom domains](https://getinframan.online/docs/deploy/domains/).

## 5\. Deploy the repository

  1. Go to **Deployments** , click **Deploy** , and on **New deployment** choose **Repository**.

  2. Pick your GitHub account, repository and branch.

[![The repository form with the GitHub account, repository and branch fields boxed, a repository picked](https://getinframan.online/assets/docs/steps/provision-quickstart-13.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-13.webp)The repository form with the GitHub account, repository and branch fields boxed, a repository picked
  3. Check the deployment's name. Leave the pipelines selected.

[![The repository form with the application name and the selected pipelines boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-14.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-14.webp)The repository form with the application name and the selected pipelines boxed
  4. On the service’s card, check the **Port** your server listens on. Enable **Automatic HTTPS address** for the platform-provided address, or select your custom hostname under **Domain**.

[![A service card with a domain chosen and the Port field boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-15.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-15.webp)A service card with a domain chosen and the Port field boxed
  5. Click **Configure** , open **Scaling** , and choose **Resource-based (HPA)**.

[![The service's configure panel with the Scaling tab and Resource-based \(HPA\) boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-16.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-16.webp)The service's configure panel with the Scaling tab and Resource-based (HPA) boxed
  6. Click **Open PR** , choose the base branch, and create the pull request.

[![The bottom of the repository form with Open PR boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-17.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-17.webp)The bottom of the repository form with Open PR boxed [![The Create config PR dialog with the default base branch and Create PR boxed](https://getinframan.online/assets/docs/steps/provision-quickstart-18.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-18.webp)The Create config PR dialog with the default base branch and Create PR boxed



Inframan opens a pull request that adds `inframan.yaml` to your repository. If you use the automatic address, confirm that the service includes `auto_domain: true`. Details: [Deploy a repository](https://getinframan.online/docs/deploy/create-application/).

**Check memory before you merge**

A non-production service defaults to a `128Mi` memory request and a `256Mi` limit per replica. Kubernetes can terminate and restart a container that exceeds its memory limit. Set appropriate [resource requests and limits](https://getinframan.online/docs/deploy/services/#resources) for your app.

## 6\. Merge, and watch it ship

Merge the pull request. The merge is a push, so it starts your first release.

Open the deployment’s **Releases** tab to follow the clone, build, and deploy stages. When the release finishes, open the automatic address next to the service in the deployment, or visit your custom HTTPS hostname.

[![An application's Releases tab with its Deployments view boxed, each release with its status](https://getinframan.online/assets/docs/steps/provision-quickstart-19.webp)](https://getinframan.online/assets/docs/steps/provision-quickstart-19.webp)An application's Releases tab with its Deployments view boxed, each release with its status [![An application: its last release \(revision 198, 14 services\), a right-sizing hint, and every service with the commit it serves](https://getinframan.online/assets/docs/app-overview.webp)](https://getinframan.online/assets/docs/app-overview.webp)An application: its last release (revision 198, 14 services), a right-sizing hint, and every service with the commit it serves

## What you have now

  * A Kubernetes cluster in your account, with an ingress, automatic TLS, a registry and a monitoring stack.
  * A deployment that releases on every push, as numbered [revisions](https://getinframan.online/docs/deploy/revisions/) you can roll back.
  * Metrics, logs and alerts for it, under **Observability**. See [Monitor](https://getinframan.online/docs/monitor/overview/).



## Next steps

**[Add a database](https://getinframan.online/docs/provision/add-ons/postgresql/)**

Install PostgreSQL and connect it to your service in one line.

**[Connect an AI assistant](https://getinframan.online/docs/get-started/ai-assistants/)**

Let Claude or Cursor deploy, debug and read your logs with your permissions.

**[Tune inframan.yaml](https://getinframan.online/docs/deploy/inframan-yaml/)**

Scaling, resources, health checks, secrets and per-environment settings.

**[Save money](https://getinframan.online/docs/optimize/overview/)**

Scale to zero, sleep at night, and right-size what you run.

## Clean up after the walkthrough

Cloud resources such as nodes, networking, and disks may still incur charges after you stop the app. If the infrastructure was created for this test, export any data you need, verify the target account and cluster, then follow the [infrastructure removal guide](https://getinframan.online/docs/provision/destroy-infrastructure/). Destroying the cluster also deletes its application volumes. Check for any resources listed for manual cleanup and confirm the result in your cloud account.

## A sample app

A minimal Node.js server and `Dockerfile`, if you need something to deploy:


    const http = require("http");
    const port = process.env.PORT || 8080;
    http
      .createServer((req, res) => res.end("Hello from Inframan\n"))
      .listen(port, () => console.log(`listening on ${port}`));



    FROM node:22-alpine
    WORKDIR /app
    COPY server.js .
    CMD ["node", "server.js"]


Set the service's **Port** to `8080`.
