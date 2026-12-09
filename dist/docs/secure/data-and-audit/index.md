# Data and audit

What lives in your cloud account, what Inframan keeps, and how to see who did what.

[Read on the web](https://getinframan.online/docs/secure/data-and-audit/)

## What stays in your cloud account

  * Your clusters and everything running on them.
  * Add-on databases, caches and buckets, and PostgreSQL backups.
  * Your container images, in your registry.
  * Secrets, in your secret manager.
  * Metrics, logs and traces, in the infrastructure's monitoring stack.
  * The Terraform state for each infrastructure, in a bucket in your account.
  * Each infrastructure's monitoring certificate authority, where it has one, in your secret manager.



## What Inframan keeps

Inframan's control plane stores what it needs to run the platform for you:

  * Your applications, services, pipelines and their settings.
  * Build and release logs, and each application's activity.
  * Your agents' conversations, for 30 days, and their runs, for 90. See [What's stored](https://getinframan.online/docs/agents/security-and-budgets/#whats-stored).
  * Plain environment variables and env group values, encrypted with AES-256-GCM.
  * The credentials of your GitHub App.



With a hosted control plane, this lives in Inframan's infrastructure. If your control plane runs in your own Google Cloud project, it lives on a virtual machine there, and its database is backed up continuously to a bucket in your project: changes are archived at least every 60 seconds, with daily base backups kept for 7 days.

### In Inframan

Each deployment's **Activity** tab records builds, deploys, pre- and post-deploy jobs, configuration changes, traffic changes, domains, incidents and lifecycle changes such as deactivation. Each entry names who made it: a person, by email, CI, the platform, or an agent.

The instance's **Activity** tab shows every application's entries together, with each infrastructure's own, such as domains, an export or import of its environment, and the changes Karpenter and the optimizer made. Sign-ins, member and role changes, cloud account changes, edits to infrastructure secrets and env groups, and kubectl sessions aren't recorded.

### In your cloud

Every action Inframan takes in your cloud runs as an identity in your account, so it appears in your own **Cloud Audit Logs** or **CloudTrail** , with nothing to configure. On AWS, each session is named `inframan-<inst8>-<purpose>`, so you can filter for Inframan's activity and see what it did and why.

### In GitHub

Configuration changes from the console arrive as pull requests, and every release is recorded as a commit status and a GitHub deployment. Your repository's history shows what changed in `inframan.yaml` and who merged it.
