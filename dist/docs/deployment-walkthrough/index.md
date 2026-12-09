# Deployment walkthrough

Interactive release health and traffic examples.

[Read on the web](https://getinframan.online/docs/deployment-walkthrough/)

On this page

[The cloud boundary](https://getinframan.online/docs/deployment-walkthrough/#cloud-boundary) [From push to revision](https://getinframan.online/docs/deployment-walkthrough/#push-to-revision) [How traffic moves](https://getinframan.online/docs/deployment-walkthrough/#traffic-routing) [When a release fails](https://getinframan.online/docs/deployment-walkthrough/#failed-release) [Product reference](https://getinframan.online/docs/)

Inframan documentation

# How Inframan _works._

Follow a change from GitHub to a running service in your AWS account or Google Cloud project. See where Inframan acts, when users reach a new version, and what to check if it stops along the way.

## What runs in your cloud?

The Inframan control plane takes requests and coordinates work. Your cloud account holds the Kubernetes cluster, registry and monitoring stack. Cloud workers cross that boundary using an identity you create in your account.

**Where work happens**

A deploy goes in An alert comes out

Inframan control plane

**Console, CLI, GitHub** Request a change

**API and workers** Check access and run workflows

Scoped accessAlert __

Your AWS or Google Cloud

**Kubernetes and registry** Build, store and run your app

**Monitoring stack** Store logs, metrics and traces

**Into your cloud.** A worker uses scoped access to deploy to the cluster in your account. **Back to Inframan.** Cluster monitoring sends an alert to the control plane. The monitoring data is stored in your cloud.

On AWS, the worker assumes an IAM role in your account. On Google Cloud, it impersonates a service account in your project. An alert can travel back to the control plane while the logs and metrics it describes stay in the cluster’s monitoring stack.

[See the full architecture](https://getinframan.online/architecture/) · [Review cloud access and permissions](https://getinframan.online/security/)

## What does a Git push create?

Say you merge a change to the checkout API. GitHub notifies Inframan, which finds the pipeline for that repository and branch. The build runs inside your infrastructure and pushes the image for the changed service to your registry.

**Follow a change through the pipeline**

  1. **Git push** Match a pipeline
  2. **Image build** Push to your registry
  3. **Pre-deploy steps** Run in the cluster
  4. **New revision** Pin service versions



Git push Image build Pre-deploy Revision

**The event.** GitHub sends a webhook. Inframan matches the repository and branch to the application’s pipeline. **The artifact.** Build the changed service from its Dockerfile in your infrastructure, then push its image to your registry. **Before launch.** The configured pre-deploy steps run inside the cluster. **The release record.** A revision records the exact versions and images for every service in the app, including the ones that stayed the same.

After the pre-deploy steps, Inframan creates a revision, a numbered snapshot of the whole application. If checkout changed and the worker did not, the new revision still records both versions. That gives routing and rollback one consistent release to point to.

## When do users reach the new version?

That depends on the traffic mode. In **Latest** , the new revision takes all traffic only after every service is healthy. **Fixed** keeps traffic on a revision you choose. **Split** assigns percentages to the revisions you select.

**Change the routing decision**

Waiting for health 90/10 split Send to latest Roll back

**Incoming requests** Gateway

**Revision 41** 100%

__

Earlier revision

**Revision 42** 0%

__

New revision

**100% earlier · 0% new.** In Latest mode, the gateway keeps serving revision 41 while revision 42 becomes healthy. **90% earlier · 10% new.** After building the new revision while pinned to the old one, set this split in the console. The share stays at 10% until you change it. **0% earlier · 100% new.** With the new revision healthy, all requests go to revision 42. **100% earlier · 0% new.** Route all traffic to the last good revision. If its workloads have been retired, Inframan redeploys the stored revision.

For a canary, pin traffic to the existing revision before you push. Once the new revision is ready, move a small share to it and check how it behaves. Raise the share manually when you have enough evidence.

[Revisions and traffic reference](https://getinframan.online/docs/deploy/revisions/)

## Where do you look when a release stalls?

Start with the last stage that completed. If the image never reached the registry, read the build output. If the build passed and the revision is still waiting, inspect the service’s readiness and startup logs. The two cases need different fixes.

**Follow the failure signal**

Build stops Readiness fails

Build**Build failed****Image published**

Revision**Build must pass first****Service is unready**

Inspect first**Build logs****Startup logs and readiness**

**Find the first failing command.** The application never reached the new revision’s health check. **Find the service that cannot start or become ready.** In Latest mode, traffic stays on the previous revision when the new one fails its health gate.

Compare the failing service with the last healthy revision. Check what changed in its image, configuration or dependencies before trying another release.

[See logs and metrics in Inframan](https://getinframan.online/observability/)

## Deploy your first service

The quickstart walks through connecting your cloud and GitHub repository, then following the release in the console.

[Open the deployment quickstart](https://getinframan.online/how-to-connect/)
