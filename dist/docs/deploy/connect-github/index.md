# Connect GitHub

Create Inframan's GitHub App in your own GitHub account or organization so pushes can deploy.

[Read on the web](https://getinframan.online/docs/deploy/connect-github/)

Inframan deploys from GitHub. Connecting creates a **private GitHub App** named Inframan, owned by your GitHub account or organization. Because the app is yours, you decide which repositories it can see, and you can remove it in GitHub at any time.

## Connect

**Open GitHub settings**

In the console, go to **Settings** → **GitHub**.

[![Settings with GitHub boxed in its menu, on the GitHub authentication page](https://getinframan.online/assets/docs/steps/deploy-connect-github-1.webp)](https://getinframan.online/assets/docs/steps/deploy-connect-github-1.webp)Settings with GitHub boxed in its menu, on the GitHub authentication page

**Choose who owns the app**

Click **Connect Personal Account** to create the app under your own GitHub user, or **Connect Organization** and enter the organization's name, such as `my-org`, to create it under an organization. Creating an app in an organization needs owner rights there.

[![Add Another GitHub App with Connect Personal Account and Connect Organization boxed](https://getinframan.online/assets/docs/steps/deploy-connect-github-2.webp)](https://getinframan.online/assets/docs/steps/deploy-connect-github-2.webp)Add Another GitHub App with Connect Personal Account and Connect Organization boxed[![The organization form with the slug my-org filled in and Connect Organization boxed](https://getinframan.online/assets/docs/steps/deploy-connect-github-2b.webp)](https://getinframan.online/assets/docs/steps/deploy-connect-github-2b.webp)The organization form with the slug my-org filled in and Connect Organization boxed

**Create the app on GitHub**

GitHub opens and asks you to create the app. Inframan has already filled in its name, permissions and webhook. Confirm it.

**Install it on your repositories**

GitHub takes you to the app's install page. Choose **All repositories** or pick the ones Inframan may deploy, and install.

You're returned to the console with the app listed under **GitHub Apps**. To connect another account or organization, use **Connect Personal Account** or **Connect Organization** under **Add Another GitHub App**.

**Note**

Connecting has to happen in a browser, because GitHub creates the app interactively. A connected AI assistant can't do this step for you.

## What the app can do

Permission| Access| Why
---|---|---
Contents| Read and write| Clone your code, and push the branches for configuration pull requests
Pull requests| Read and write| Open pull requests that add or change `inframan.yaml`
Commit statuses| Read and write| Show each service's release status on the commit
Deployments| Read and write| Record each release as a GitHub deployment
Administration| Read| Read repository settings
Metadata| Read| Required by GitHub for every app

The app receives the `push`, `pull_request`, `deployment` and `deployment_status` events.

## What you'll see in GitHub

Every release posts a commit status named `inframan/<service>` for each service, linked to the release's page in Inframan, and records a GitHub deployment.

## When Inframan needs a new permission

If a new Inframan feature needs a permission your app doesn't have yet, the app is flagged on the **GitHub authentication** page, with the permissions to change:

  1. **Step 1 of 2:** open your app's settings on GitHub, set each listed permission under **Permissions & events**, and save.
  2. **Step 2 of 2:** GitHub asks you to approve the change for your installation. Approve it.



## Limits

  * GitHub only. GitLab and Bitbucket aren't supported.
  * A pre-built image runs only from a public registry, as an [images deployment](https://getinframan.online/docs/deploy/deployments/#images-deployments) or a service's `image` in `inframan.yaml`. Images in a private registry aren't supported.
  * Clones are shallow and don't fetch Git submodules or Git LFS files.
