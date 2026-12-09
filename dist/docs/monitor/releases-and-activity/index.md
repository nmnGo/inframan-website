# Releases and activity

Follow every release step by step, and see who changed what in a deployment.

[Read on the web](https://getinframan.online/docs/monitor/releases-and-activity/)

## A release, step by step

Every release has its own page. It lists each stage and step with its status, duration and output, and updates live while the release runs:

  1. **Clone** the commit.
  2. **Pre-build** steps from the pipeline, such as tests.
  3. **Build** the image, or reuse one if nothing changed.
  4. **Pre-deploy** jobs, such as migrations.
  5. **Apply** the new version to the cluster.
  6. **Post-deploy** jobs.

[![A release of the backend service with its pipeline open: every step with its status, output and duration, boxed](https://getinframan.online/assets/docs/steps/monitor-releases-and-activity-1.webp)](https://getinframan.online/assets/docs/steps/monitor-releases-and-activity-1.webp)A release of the backend service with its pipeline open: every step with its status, output and duration, boxed

When a step fails, the steps after it are marked as skipped, so you can see exactly where the release stopped and read the failing step's output. A [notify step](https://getinframan.online/docs/deploy/pipelines/#notify-people) after it whose `when` is `failure` or `always` still sends its message, and a notify step that sends nothing says why. Any line of a step's output, or of the release's **System Logs** , can be [investigated](https://getinframan.online/docs/monitor/investigations/#investigate-a-log-line): point at it and click **Start investigation** , or open the line's details.

Open a release from:

  * The deployment's **Releases** tab, whose **Runs** list every service's part of every release, with its status. A service's **Runs** tab lists its own.
  * The `inframan/<service>` status check on the commit in GitHub, which links straight to the release's page.



## Activity

A deployment's **Activity** tab is its history: every build, deploy, job, configuration change, traffic change and lifecycle change, with who or what made it, a person, CI or the platform itself. It also records a release stopped because its file no longer declares something the deployment runs, each [deletion](https://getinframan.online/docs/deploy/deleting-resources/) as it's opened, approved, cancelled and applied, and the PostgreSQL and Redis a release installs or uninstalls for its file's [`appstore:`](https://getinframan.online/docs/deploy/app-store-items/). It also records each [agent](https://getinframan.online/docs/agents/runs-and-triggers/) run as it ends, the pull requests agents open, and each approval asked of a person and its answer. Filter it by **Builds** , **Deploys** , **Jobs** , **Config** , **Traffic** , **Auto-remediation** or **Lifecycle**.

[![Activity: every application's builds, releases, investigations and changes, filterable by kind](https://getinframan.online/assets/docs/activity.webp)](https://getinframan.online/assets/docs/activity.webp)Activity: every application's builds, releases, investigations and changes, filterable by kind

## Release statuses

Status| Meaning
---|---
**PENDING**|  Waiting to start
**BUILDING**|  The image is being built
**QUEUED**|  Built, and waiting for its turn to deploy
**DEPLOYING**|  Pre-deploy jobs and the apply are running
**READY** , **DEPLOYED**|  The new version is running
**FAILED**|  A step failed. Traffic stays on the previous revision.
**SKIPPED**|  Not released, and its log says why: nothing changed, a newer release replaced it, a service it depends on didn't deploy, or another service of the release failed

## With an AI assistant

A connected assistant can list releases, open one with its per-step timings and output, read its build log while it's still running, and read a deployment's activity. It's a quick way to ask why a release failed.
