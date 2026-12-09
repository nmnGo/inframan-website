# Branches

Which branch a release builds, which branch a pull request targets, and the deployment's default branch. The branch of the last release is always offered first.

[Read on the web](https://getinframan.online/docs/deploy/branches/)

A repository deployment works with branches in three ways. Its **pipelines' trigger branches** decide which pushes release it. Its **default branch** is what it builds when no push names a branch. And every release records the branch it built, so that wherever Inframan opens a pull request for you, it offers the branch you're working on first.

## Which branch a release builds

A release started by| Builds
---|---
A push that one of its pipelines' triggers matches| The pushed branch
A pull request a `pull_request` pipeline listens for| The pull request's branch
A merge a `pull_request_merged` pipeline listens for| The branch it merged into
A replay, or a reactivation| The branch of the release it brings back
A release started by hand, or a configuration rollout after a secret or an env group changes| The default branch

Each release records the branch it built on its revision. Revisions released before Inframan recorded branches had theirs read once from how they were started, where that said.

## The branch of the last release

A deployment's **last release's branch** is the branch of its newest revision that recorded one. When you release from a branch other than the default, such as a release branch or a hotfix branch, that's the branch you're working on, so it's the one Inframan offers first.

## Choosing a branch for a pull request

Wherever the console opens a pull request for you, it asks which branch the pull request targets: a change from the bar of pending changes, a service added, resources deleted. Under **Merge into** , the choices come in this order:

  1. **Last release** : the branch the last release was built from, offered and chosen to begin with when it isn't the default branch.
  2. **Default branch** : chosen to begin with when the last release was built from it too, which it then says, or when there's been no release yet.
  3. **Other branch** : type a branch's name, and the repository's branches are suggested as you type.



On a wider screen the button names the branch the pull request goes into, such as **Open pull request into release/2.4**. A deletion asked for after a release stopped, of what that release's file no longer declares, may have nothing to merge: its step is **Approve the deletion** , with the same choices under **Branch**. See [Deleting resources](https://getinframan.online/docs/deploy/deleting-resources/#a-release-never-deletes).

A new deployment has no last release: its first pull request offers the branch you chose for it, and any other. **Run another version** , on a service of a repository deployment that runs a published image, opens its pull request into the default branch for now, with no branch to choose.

For example, a deployment whose default branch is `main` releases `release/2.4` through a pipeline whose trigger branch is `release/*`. A configuration change made after that release offers `release/2.4` first, so the change lands on the branch that's released, and merging it releases it.

## The default branch

A repository deployment's **Settings** → **General** → **Default branch** sets its default branch. Pick one of the repository's branches, searching by name, and click **Save**.

What it decides:

  * **What a release builds when no push names a branch:** a release started by hand, and a configuration rollout after a secret or an env group changes.
  * **Where Inframan's pull requests go when no other branch is chosen:** configuration pull requests, right-sizing pull requests, vulnerability fix pull requests and agents' pull requests. Under **Merge into** it's **Default branch** , after **Last release** , and it's chosen to begin with when the last release was built from it.
  * **What an on-demand agent's run clones** when its trigger names no commit, such as a schedule, a webhook or **Run now**.



What it doesn't decide:

  * **Which pushes release.** That's the deployment's pipelines' trigger branches: a push to any branch a pipeline's trigger matches releases the deployment, whatever its default branch is. See [Pipelines](https://getinframan.online/docs/deploy/pipelines/#triggers).
  * **What a replay or a reactivation builds.** Each builds the branch of the release it brings back.



Saving it changes the branch of the deployment and of each of its services, and releases nothing by itself.

An images, chart or agent deployment has no repository, and so no branch: it has no such setting, and `update_application` refuses a branch for one with `NO_REPOSITORY`.

## With an AI assistant

  * `get_application` and `list_applications` give each deployment's `last_release_branch`, empty until one of its releases recorded a branch.
  * `update_application`, with `branch`, changes the default branch.
  * `create_application_revision` releases the default branch by hand, and `create_application` releases a new deployment's default branch first unless it's given `branch_for_first_deploy`.
  * The tools that open a pull request take its `base_branch`: `create_config_pr` and `deploy_service_image`, which use the default branch where it's left out, and `delete_application_resources`, which needs it.
