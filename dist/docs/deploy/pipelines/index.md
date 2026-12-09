# Pipelines

Decide which pushes and pull requests release an application, and run tests, migrations and checks around each release.

[Read on the web](https://getinframan.online/docs/deploy/pipelines/)

A **pipeline** decides when an application releases and what runs around the release. It has a trigger, a Git event and a branch pattern, up to three lists of steps: before the build, before the deploy and after the deploy, and release stages that run once the release is live.

Pipelines run on Inframan, on your infrastructure. There's no CI file to keep in your repository and no CI service to connect.

## Default pipelines

Each infrastructure gets a pipeline as soon as its CI/CD is ready:

Infrastructure tag| Pipeline| Trigger
---|---|---
Non-production| **Development Deploy**|  A push to any branch
Production| **Production Deploy**|  A push to `main`

When you [deploy a repository](https://getinframan.online/docs/deploy/create-application/), you choose which pipelines it uses. A pipeline does nothing for a deployment until it's linked to it. An images, chart or agent deployment needs none: each version of its manifest that's saved is released.

## Triggers

Event| Releases when| The branch pattern matches
---|---|---
`push`| Commits are pushed| The pushed branch
`pull_request`| A pull request is opened or updated| The pull request's head branch
`pull_request_merged`| A pull request is merged| The base branch it merged into

Branch patterns are globs: `main`, `release/*`, `feature-*`. A `*` doesn't match across a `/`, except that a pattern of just `*` matches every branch.

**Warning**

A `pull_request` pipeline releases the pull request's branch into the application itself. It doesn't create a separate preview environment. With the default traffic mode, that release takes all of the application's traffic.

## Steps

Stage| Where it runs| If it fails
---|---|---
`pre_build`| Before the image is built, in a container with your repository checked out as its working directory. Good for tests and linting.| The release stops
`pre_deploy`| As a Kubernetes Job in the application's namespace, with the service's environment, secrets and connections. Good for database migrations.| The release stops
`post_deploy`| As a Kubernetes Job after the service is deployed. Good for smoke tests.| The release continues

Each step has:

Field| Description
---|---
`name`| Shown on the release's page
`image`| The container image to run. Required for `pre_build`. For `pre_deploy` and `post_deploy` it defaults to the service's freshly built image.
`commands`| Shell commands, run in order with `sh -c` and joined with `&&`, so the first failure stops the step
`timeout`| Seconds before the step is stopped. Defaults to 600.

A step can instead tell people something: a [notify step](https://getinframan.online/docs/deploy/pipelines/#notify-people) runs no container and sends a message through the instance's notifications.

## Write a pipeline in YAML

The pipeline editor has a YAML view, and you can export any pipeline as YAML:


    name: Development Deploy
    description: Test, migrate and release every push
    trigger:
      event: push
      branch: "*"
    pre_build:
      - name: test
        image: node:22
        commands:
          - npm ci
          - npm test
    pre_deploy:
      - name: migrate
        commands:
          - "{{MIGRATE_CMD}}"
    post_deploy:
      - name: smoke test
        image: curlimages/curl:8.10.1
        commands:
          - curl -fsS "$SMOKE_TEST_URL"


Here `SMOKE_TEST_URL` is one of the service's own secrets, which every `pre_deploy` and `post_deploy` step can read.

Unknown keys are rejected, so a typo is caught when you save.

### Pipeline variables

`{{MIGRATE_CMD}}` above comes from `pipeline_variables` in the application's [`inframan.yaml`](https://getinframan.online/docs/deploy/inframan-yaml/):


    pipeline_variables:
      MIGRATE_CMD: "npm run migrate"


This lets one pipeline serve applications that migrate differently. Variables are substituted in the steps of every phase, `pre_build` included. A `{{NAME}}` with no matching variable is left as it is.

## Notify people

A **notify step** sends a message through the instance's [notifications](https://getinframan.online/docs/monitor/notifications/), to one of its alert groups or to channels by name, when its run reaches it. It runs no container, so it takes no image or commands. It can stand among any phase's steps, as `notify:`, or as a release stage of `type: notify`.

Field| Description
---|---
`group`| An alert group of the instance, by name. Its channels that are on get the message.
`channels`| Up to 10 of the instance's channels, by name, in place of a group
`when`| `success`, the default: the run got this far with nothing failed. `failure`: something before it in the run failed, or, as a release stage, the release did. `always`: whatever happened.
`message`| Optional. A Go template of at most 2000 characters. Empty sends what happened, with a link to the run.

Name exactly one of `group` and `channels`. A save refuses a group or a channel the instance doesn't have.

A notify step never fails a release. If it can't send, the run goes on and the step says why. A run that fails still sends its later `failure` and `always` notify steps, and a release that fails sends its `failure` and `always` notify stages. A release you stop sends nothing.

While a notify step names an alert group or a channel, that group or channel can't be deleted. **Settings** , **Notifications** says which pipelines name each.

### The message

A message reads these variables, each a plain string: `{{ .application }}`, `{{ .infrastructure }}`, `{{ .revision }}`, `{{ .commit }}`, `{{ .commit_message }}`, `{{ .branch }}`, `{{ .started_by }}`, `{{ .service }}`, `{{ .build }}`, `{{ .phase }}`, `{{ .step }}`, `{{ .status }}` (`success` or `failed`), `{{ .reason }}` (why the run failed) and `{{ .link }}`. A release stage also reads the stages before it, as `{{ .stages.<id>.status }}` and `{{ .stages.<id>.outputs }}`. Only Go's built-in template functions are available. A message that can't be rendered is sent as the default, with a note saying why.

### Announce a release

A release stage runs once the release is live:


    name: Production Deploy
    trigger:
      event: push
      branch: main
    release_stages:
      - id: announce
        name: Announce
        type: notify
        group: shop-oncall
        message: "{{ .application }} revision {{ .revision }} is live on {{ .infrastructure }}: {{ .commit_message }}"


### Before migrations

A notify step before a migration tells people a migration is about to run, whatever happens after it:


    name: Production Deploy
    trigger:
      event: push
      branch: main
    pre_deploy:
      - name: Before migrations
        notify:
          channels: ["#db-changes"]
          when: always
          message: "{{ .service }} is about to run its migrations on {{ .infrastructure }} ({{ .commit }})"
      - name: migrate
        commands:
          - npm run migrate


### When a release fails

A failed release is shown in the console, in the notification bell and on the deployment's **Activity** tab, but it's sent to no one by itself: a notify release stage with `when: failure` is how people hear of it, or `when: always` for every outcome.


    name: Production Deploy
    trigger:
      event: push
      branch: main
    release_stages:
      - id: release_failed
        name: Tell the release managers
        type: notify
        group: release-managers
        when: failure
        message: "{{ .application }} revision {{ .revision }} failed on {{ .infrastructure }}: {{ .reason }}"


**Note**

Failed releases reach people only through notify steps and stages. The alert group an application's `inframan.yaml` names with `notify:` is sent its services' alerts and nothing else, so name it here too if its people should hear of the release.

In GitHub Actions syntax a notify step is a job of one `uses: inframan/notify@v1` step, with its settings under `with:`. A notify release stage is the same, its job marked `inframan: {stage: true}`.

## Manage pipelines

  * **Create and edit:** open the infrastructure's **Pipelines** tab. Set the **Pipeline name** , the **Event** (**Push** , **Pull Request** or **PR Merged**) and the **Branch pattern** , then add steps around the fixed **Clone Repository** , **Build & Push Image** and **Deploy to Cluster** stages. Each phase's **Step** adds a container step and its **Notify** a notify step. Under **Release stages** , choose **Notify** to add a notify stage.
  * **See a deployment's pipelines:** open the deployment's **Settings** and select **Pipelines**. Click **Detach** to stop a pipeline releasing that deployment.

[![The infrastructure's Pipelines: each pipeline with its trigger and branch](https://getinframan.online/assets/docs/pipelines.webp)](https://getinframan.online/assets/docs/pipelines.webp)The infrastructure's Pipelines: each pipeline with its trigger and branch

A connected AI assistant can create, update and link pipelines, and export them as YAML. Deleting a pipeline is only possible in the console.

## Skip a release

Put `[skip inframan]`, `[inframan skip]`, `[skip ci]` or `[ci skip]` in a commit message, and that push doesn't release.

## Watch a release

Every release has a page with each stage and step, its status, duration and logs. It updates live while the release runs. Open it from the deployment's **Releases** tab, under **Runs** , from the infrastructure's **Pipelines** tab, under **Runs** , or from the `inframan/<service>` status check on the commit in GitHub.

[![A release's run for one service: generate the pipeline, start a build server, clone, build, scan \(the image's and the repository's findings\), sign, deploy and wait for ready, each with its duration](https://getinframan.online/assets/docs/release-run.webp)](https://getinframan.online/assets/docs/release-run.webp)A release's run for one service: generate the pipeline, start a build server, clone, build, scan (the image's and the repository's findings), sign, deploy and wait for ready, each with its duration
