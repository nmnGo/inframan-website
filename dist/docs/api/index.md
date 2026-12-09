# REST API reference

Find Inframan operations by method, path, required permission, and parameters using the hosted capabilities catalog.

[Read on the web](https://getinframan.online/docs/api/)

Use the API for integrations that need to read or operate on an Inframan instance. Requests use the console origin for that instance. The entries below combine the catalog’s `base_path` with each operation’s path.

## Connect to an instance

  * Find the addresses for hosted and self-hosted instances in the [console and API endpoints](https://getinframan.online/docs/get-started/endpoints/) guide.
  * Use the [Go SDK](https://getinframan.online/docs/get-started/sdk/) for request authentication and typed errors. For unattended integrations, use the grant that matches your [service account](https://getinframan.online/docs/secure/service-accounts/).
  * Copy the instance’s MCP configuration from the console. The [AI assistant setup guide](https://getinframan.online/docs/get-started/ai-assistants/) covers authorization and the supported clients.



## REST operations

This reference is generated from a snapshot of the [public hosted catalog](https://central.inframan.cloud/api/v1/capabilities.json). Check your current instance’s catalog before integrating. Use the declared permission and read or write classification to distinguish operations, since some read operations use POST.

278 operations in catalog version 1. Snapshot retrieved on 2026-12-09.

Operation| Method and path| Permission| Purpose and parameters
---|---|---|---
`acknowledge_platform_alert`| `POST /api/v1/capabilities/alerts/:alert_id/acknowledge`| Write
`activity:manage`| Mark one platform alert record as seen, clearing it from the unacknowledged list.Surfaces: console, cli, agent

  * `alert_id` (string, path, required)


`add_console_domain`| `POST /api/v1/capabilities/settings/console-domains`| Write
`settings:update`| Serve this Inframan console on an additional hostname, via the control-plane VM's Caddy.Surfaces: console, cli

  * `domain` (string, body, required)


`add_domain`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/domains`| Write
`domain:create`| Attach a custom domain to an infrastructure and start its HTTPS certificate.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `domain` (string, body, required)
  * `type` (string, body, optional)


`apply_node_class_finding`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/node-class-findings`| Write
`infrastructure:provision`| Make one of the node class's findings now.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `key` (string, body, required)


`apply_node_class_findings`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/node-class-passes`| Write
`infrastructure:provision`| Make every finding of the node class now.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`apply_optimization`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/optimizations`| Write
`infrastructure:provision`| Apply one of the optimizer's findings now.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `workload_id` (string, body, required)
  * `resource` (string, body, required)


`apply_platform_update`| `POST /api/v1/capabilities/updates/:update_id/apply`| Write
`settings:update`| Roll this Inframan instance onto a pending platform release. Restarts the instance.Surfaces: console, cli

  * `update_id` (string, path, required)


`approve_chart_application`| `POST /api/v1/capabilities/applications/:application_id/chart-approvals`| Write
`infrastructure:provision`| Approve what an operator chart's waiting release asks for across the cluster, so it installs.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `release_id` (string, body, required)
  * `fingerprint` (string, body, required)


`cancel_config_pr`| `DELETE /api/v1/capabilities/applications/:application_id/config-pr`| Write
`application:update`| Close an application's open config pull request without merging it.Surfaces: console, cli

  * `application_id` (string, path, required)


`cancel_resource_deletion`| `POST /api/v1/capabilities/resource-deletions/:deletion_id/cancel`| Write
`service:delete`| Cancel a deletion that is pending or approved, and close its pull request: nothing it names is deleted.Surfaces: console, cli, agent

  * `deletion_id` (string, path, required)


`cancel_vercel_migration`| `POST /api/v1/capabilities/vercel/migrations/:migration_id/cancel`| Write
`application:create`| Stop a Vercel migration: its migrator and any release it runs; what it made stays.Surfaces: console, cli, agent

  * `migration_id` (string, path, required)


`check_github_app_permissions`| `GET /api/v1/capabilities/github/apps/:github_app_id/permissions`| Read
`settings:read`| Compare one connected GitHub App's live permissions and events against what the platform requires.Surfaces: console, cli, agent

  * `github_app_id` (string, path, required)


`continue_addon_install`| `POST /api/v1/capabilities/installed-apps/:installed_app_id/continue`| Write
`infrastructure:provision`| Start an install that was held waiting for its cloud identity.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)


`convert_pipeline`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/pipelines/convert`| Read
`deployment:read`| Convert a pipeline document between Inframan YAML, GitHub Actions YAML and the console's JSON, saving nothing.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `from` (string, query, required; values: inframan, github, json)
  * `to` (string, query, required; values: inframan, github, json)
  * `document` (string, query, required)


`copy_vercel_data`| `POST /api/v1/capabilities/vercel/migrations/:migration_id/data/copy`| Write
`application:create`| Copy a Vercel migration's Postgres into the add-on its deployment declares; the source is not changed.Surfaces: console, cli, agent

  * `migration_id` (string, path, required)


`count_unacknowledged_platform_alerts`| `GET /api/v1/capabilities/alerts/count`| Read
`activity:read`| Count the platform alert records still waiting on a human.Surfaces: console, cli, agentNone
`create_agent_deployment`| `POST /api/v1/capabilities/agent-deployments`| Write
`application:create`| Deploy one agent on its own — a deployment of its own, with no repository — and release it.Surfaces: console, cli, agent

  * `name` (string, body, required)
  * `infrastructure_id` (string, body, required)
  * `namespace` (string, body, optional)
  * `agent` (string, body, optional)
  * `template` (string, body, optional)
  * `options` (string, body, optional)
  * `auto_domain` (boolean, body, optional)


`create_alert_group`| `POST /api/v1/capabilities/notifications/groups`| Write
`settings:update`| Add an alert group: a name an inframan.yaml's notify: names, and the channels it sends to.Surfaces: console, cli

  * `name` (string, body, required)
  * `description` (string, body, optional)
  * `channel_ids` (string, body, optional)
  * `send_resolved` (boolean, body, optional)
  * `enabled` (boolean, body, optional)


`create_application`| `POST /api/v1/capabilities/applications`| Write
`application:create`| Create an application from a Git repository and attach it to pipelines.Surfaces: console, cli, agent

  * `name` (string, body, required)
  * `repo_url` (string, body, required)
  * `pipeline_ids` (string, body, required)
  * `branch` (string, body, required)
  * `branch_for_first_deploy` (string, body, optional)
  * `namespace` (string, body, optional)
  * `github_app_id` (string, body, required)


`create_application_revision`| `POST /api/v1/capabilities/applications/:application_id/revisions`| Write
`application:deploy`| Build and deploy an application again as a new revision.Surfaces: console, cli

  * `application_id` (string, path, required)


`create_chart_application`| `POST /api/v1/capabilities/chart-applications`| Write
`application:create`| Install a self-contained app from its public Helm chart, pinned to one version.Surfaces: console, cli, agent

  * `name` (string, body, required)
  * `infrastructure_id` (string, body, required)
  * `manifest` (string, body, required)
  * `namespace` (string, body, optional)


`create_config_pr`| `POST /api/v1/capabilities/services/:service_id/config-pr`| Write
`service:update`| Open a pull request bringing a service's inframan.yaml back in line with the platform.Surfaces: console, cli

  * `service_id` (string, path, required)
  * `base_branch` (string, body, optional)


`create_env_group`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/env-groups`| Write
`service:update`| Create an empty environment group on an infrastructure.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `name` (string, body, required)
  * `group_type` (string, body, optional)


`create_image_application`| `POST /api/v1/capabilities/image-applications`| Write
`application:create`| Create an application of published container images, with no repository, and release it.Surfaces: console, cli, agent

  * `name` (string, body, required)
  * `infrastructure_id` (string, body, optional)
  * `pipeline_ids` (string, body, optional)
  * `manifest` (string, body, required)
  * `namespace` (string, body, optional)


`create_infra_secret`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/secrets`| Write
`settings:update`| Store a secret value on an infrastructure under a name services can reference.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `name` (string, body, required)
  * `value` (string, body, required)


`create_initial_config_pr`| `POST /api/v1/capabilities/applications/:application_id/config-pr/initial`| Write
`application:update`| Open a pull request that adds an application's inframan.yaml to its repository.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `base_branch` (string, body, optional)


`create_notification_channel`| `POST /api/v1/capabilities/notifications/channels`| Write
`settings:update`| Add a notification channel: an SMTP sender, Slack, Google Chat, Microsoft Teams, or a signed webhook.Surfaces: console, cli

  * `type` (string, body, required; values: email, slack, google_chat, teams, webhook)
  * `name` (string, body, optional)
  * `enabled` (boolean, body, optional)
  * `smtp_host` (string, body, optional)
  * `smtp_port` (integer, body, optional)
  * `smtp_security` (string, body, optional; values: starttls, tls)
  * `smtp_username` (string, body, optional)
  * `from_address` (string, body, optional)
  * `from_name` (string, body, optional)
  * `recipients` (string, body, optional)
  * `webhook_url` (string, body, optional)
  * `secret` (string, body, optional)
  * `rules` (string, body, optional)


`create_pipeline`| `POST /api/v1/capabilities/pipelines`| Write
`deployment:create`| Create a CI/CD pipeline on an infrastructure from a YAML definition.Surfaces: console, cli, agent

  * `infrastructure_id` (string, body, required)
  * `yaml` (string, body, required)
  * `format` (string, body, optional; values: inframan, github, json)
  * `drop_unsupported` (boolean, body, optional)


`deactivate_application`| `DELETE /api/v1/capabilities/applications/:application_id`| Write
`application:delete`| Deactivate an application: remove its services from the cluster and mark it inactive, keeping its record.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `keep_data` (boolean, query, optional)


`deactivate_application_deleting_data`| `DELETE /api/v1/capabilities/applications/:application_id/data`| Write
`application:delete`| Deactivate an application and delete the data on its disks. Cannot be undone: a person's choice, made in the console.Surfaces: console, cli

  * `application_id` (string, path, required)


`decide_agent_approval`| `POST /api/v1/capabilities/agents/:service_id/runs/:run_id/approvals/:approval_id/decision`| Write
`service:deploy`| Approve or deny a tool call of an agent's run that waits for a person.Surfaces: console, cli

  * `service_id` (string, path, required)
  * `run_id` (string, path, required)
  * `approval_id` (string, path, required)
  * `decision` (string, body, required; values: approve, deny)
  * `reason` (string, body, optional)


`decide_release_stage`| `POST /api/v1/applications/:application_id/revisions/:revision_id/stages/:stage_id/judgment`| Write
`application:deploy`| Approve or reject a manual judgment stage that is waiting.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `revision_id` (string, path, required)
  * `stage_id` (string, path, required)
  * `decision` (string, body, required; values: approve, reject)
  * `comment` (string, body, optional)


`delete_alert_group`| `DELETE /api/v1/capabilities/notifications/groups/:group_id`| Write
`settings:update`| Delete an alert group nothing names.Surfaces: console, cli

  * `group_id` (string, path, required)


`delete_application_permanently`| `DELETE /api/v1/capabilities/applications/:application_id/permanent`| Write
`application:delete`| Erase an application and all of its history. Cannot be undone.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `keep_databases` (boolean, query, optional)


`delete_application_resources`| `POST /api/v1/capabilities/applications/:application_id/resource-deletions`| Write
`service:delete`| Delete some of a deployment's services, agents, Postgres and Redis: a pull request that removes them from inframan.yaml, whose merge releases and deletes them.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `resources` (string, body, required)
  * `base_branch` (string, body, optional)


`delete_application_resources_deleting_data`| `POST /api/v1/capabilities/applications/:application_id/resource-deletions/deleting-data`| Write
`service:delete`| Delete some of a deployment's services, agents, Postgres and Redis, deleting the data they hold. Cannot be undone: a person's choice, made in the console.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `resources` (string, body, required)
  * `base_branch` (string, body, optional)


`delete_cloud_account`| `DELETE /api/v1/capabilities/cloud-accounts/:cloud_account_id`| Write
`settings:update`| Unlink a GCP project from this instance, removing the platform's record of it.Surfaces: console, cli

  * `cloud_account_id` (string, path, required)


`delete_domain`| `DELETE /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id`| Write
`domain:delete`| Detach a custom domain, removing its gateway and TLS certificate.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)


`delete_env_group`| `DELETE /api/v1/capabilities/infrastructures/:infrastructure_id/env-groups/:group_id`| Write
`service:update`| Delete an environment group and every variable in it.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `group_id` (string, path, required)


`delete_env_group_var`| `DELETE /api/v1/capabilities/infrastructures/:infrastructure_id/env-groups/:group_id/vars/:key`| Write
`service:update`| Remove one variable from an environment group by key.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `group_id` (string, path, required)
  * `key` (string, path, required)


`delete_env_var`| `DELETE /api/v1/capabilities/services/:service_id/env/:key`| Write
`service:update`| Remove an environment variable from a service by key.Surfaces: console, cli

  * `service_id` (string, path, required)
  * `key` (string, path, required)


`delete_infra_secret`| `DELETE /api/v1/capabilities/infrastructures/:infrastructure_id/secrets/:secret_id`| Write
`settings:update`| Remove an infrastructure secret, by id, from the platform's records.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `secret_id` (string, path, required)


`delete_installed_app`| `DELETE /api/v1/capabilities/installed-apps/:installed_app_id`| Write
`infrastructure:provision`| Destroy one installed Redis or Postgres instance and its data. Cannot be undone.Surfaces: console, cli

  * `installed_app_id` (string, path, required)


`delete_kept_data`| `DELETE /api/v1/capabilities/kept-data/:kept_data_id`| Write
`service:delete`| Delete kept data for good: a kept disk, or a Postgres's kept backups and password. Cannot be undone: a person's choice.Surfaces: console, cli

  * `kept_data_id` (string, path, required)


`delete_notification_channel`| `DELETE /api/v1/capabilities/notifications/channels/:channel_id`| Write
`settings:update`| Delete a notification channel and its record of what it was sent.Surfaces: console, cli

  * `channel_id` (string, path, required)


`delete_pipeline`| `DELETE /api/v1/capabilities/pipelines/:pipeline_id`| Write
`deployment:create`| Delete a pipeline definition permanently.Surfaces: console, cli

  * `pipeline_id` (string, path, required)


`deploy_service_image`| `POST /api/v1/capabilities/services/:service_id/image`| Write
`application:deploy`| Move a service pulled from a published image to a new tag or digest.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `tag` (string, body, optional)
  * `digest` (string, body, optional)
  * `base_branch` (string, body, optional)


`destroy_infrastructure`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/destroy`| Write
`infrastructure:destroy`| Tear an infrastructure down — every cloud resource it owns, then its record. Destructive and not reversible.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)


`detect_repository`| `GET /api/v1/capabilities/github/detect`| Read
`settings:read`| Inspect a repository and report what can be deployed from it: declared services, monorepo layout, languages, ports and Dockerfiles.Surfaces: console, cli, agent

  * `owner` (string, query, required)
  * `repo` (string, query, required)
  * `branch` (string, query, optional)
  * `path` (string, query, optional)
  * `github_app_id` (string, query, optional)


`dismiss_activity_event`| `POST /api/v1/capabilities/activity/:event_id/dismiss`| Write
`activity:manage`| Hide one event from an application's default activity feed view.Surfaces: console, cli, agent

  * `event_id` (string, path, required)


`dismiss_update_notification`| `POST /api/v1/capabilities/updates/dismiss`| Write
`settings:update`| Clear the pending-update banner without applying the update.Surfaces: console, cliNone
`enable_application_identities`| `POST /api/v1/capabilities/applications/:application_id/identities`| Write
`service:update`| Start the cloud identity of several services of an application at once, and return one ceremony for all of them.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `service_ids` (string, body, required)


`enable_wif`| `POST /api/v1/capabilities/services/:service_id/enable-wif`| Write
`service:update`| Start a service's cloud identity (Workload Identity, or a Pod Identity role on AWS) and return the commands that create it.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`export_environment`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/environment/export`| Read
`settings:update`| Download an infrastructure's env groups, secret groups and secrets, with their values, as one JSON file.Surfaces: console

  * `infrastructure_id` (string, path, required)


`export_pipeline_yaml`| `GET /api/v1/capabilities/pipelines/:pipeline_id/yaml`| Read
`deployment:read`| Export a pipeline as YAML, in the shape create_pipeline and update_pipeline accept.Surfaces: console, cli, agent

  * `pipeline_id` (string, path, required)
  * `format` (string, query, optional; values: inframan, github, json)


`finish_domain_switch`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id/edge/finish`| Write
`infrastructure:provision`| End a domain's move between load balancers as soon as it is safe.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)


`get_adk_agents`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/adk-agents`| Read
`infrastructure:read`| Read whether an infrastructure can run ADK agents: the switch, whether its Temporal is ready, and what it costs.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_agent`| `GET /api/v1/capabilities/agents/:service_id`| Read
`service:read`| Read one agent: its resolved spec, address, budgets and spend, knowledge, and newest conversations.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_agent_connections`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/agents/connections`| Read
`infrastructure:read`| Read an infrastructure's model connections, and what to enter in Anthropic's console to make one.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_agent_conversation`| `GET /api/v1/capabilities/agents/:service_id/conversations/:conversation_id`| Read
`service:read`| Read one conversation with an agent: each question, its answer, the tools used and what it cost.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `conversation_id` (string, path, required)


`get_agent_run`| `GET /api/v1/capabilities/agents/:service_id/runs/:run_id`| Read
`service:read`| Read one run of an agent: its status, summary, outputs, cost, and a page of its transcript.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `run_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `offset` (integer, query, optional)


`get_alert_group`| `GET /api/v1/capabilities/notifications/groups/:group_id`| Read
`settings:read`| Read one alert group: its channels, whether it sends resolves, and what names it.Surfaces: console, cli, agent

  * `group_id` (string, path, required)


`get_app_metric`| `GET /api/v1/capabilities/app-metric`| Read
`service:read`| Read a metric for an installed Redis or Postgres instance.Surfaces: console, cli, agent

  * `app` (string, query, required)
  * `instance_name` (string, query, required)
  * `metric` (string, query, required)
  * `infrastructure_id` (string, query, required)
  * `minutes` (integer, query, optional)


`get_application`| `GET /api/v1/capabilities/applications/:application_id`| Read
`application:read`| Get one application in full: its services, deployment status, domains, ports and scaling, and how many alerts of its own each service has (alert_count; get_service_alerts lists them).Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`get_application_classes`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/application-classes`| Read
`infrastructure:read`| Read an infrastructure's application pools as Karpenter's classes: limits, disk, machines and where they run.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_application_identities`| `GET /api/v1/capabilities/applications/:application_id/identities`| Read
`service:read`| Every service of an application with its cloud identity, and one ceremony for all those waiting for theirs.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`get_application_manifest`| `GET /api/v1/capabilities/applications/:application_id/manifest`| Read
`application:read`| Read an image or chart application's stored manifest: the latest version, or one by number.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `version` (integer, query, optional)


`get_builder_identity_setup`| `GET /api/v1/capabilities/infrastructure/:infrastructure_id/builder-identity`| Read
`infrastructure:read`| The build identity ceremony of an in-cluster infrastructure: the one grant its build Jobs need, and whether it is verified.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_business_hours`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/business-hours`| Read
`infrastructure:read`| Read when an infrastructure is scheduled to be awake, and whether it is right now.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_chart_release`| `GET /api/v1/capabilities/applications/:application_id/chart-release`| Read
`application:read`| A chart application's install: the latest, the last that was ready, and the history.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`get_chart_resource_types`| `GET /api/v1/capabilities/applications/:application_id/chart-resource-types`| Read
`application:read`| The resource types an operator chart brought, with how many objects of each the cluster holds.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`get_cloud_account`| `GET /api/v1/capabilities/cloud-accounts/:cloud_account_id`| Read
`settings:read`| Get one linked GCP cloud account: project id, service-account emails and when it was linked.Surfaces: console, cli, agent

  * `cloud_account_id` (string, path, required)


`get_cloud_account_setup`| `GET /api/v1/capabilities/cloud-accounts/:cloud_account_id/setup`| Read
`settings:read`| The commands a user must run to establish a cloud account, and the account's verification status.Surfaces: console, cli, agent

  * `cloud_account_id` (string, path, required)


`get_cloud_identity_setup`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/addons/:app_id/cloud-identity`| Read
`infrastructure:read`| Get the commands that establish an add-on's cloud identity, and whether it is done.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `app_id` (string, path, required)
  * `tier` (string, query, optional)


`get_config_pr`| `GET /api/v1/capabilities/applications/:application_id/config-pr`| Read
`application:read`| Show the config pull request the platform has open against an application's repository.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`get_deployment`| `GET /api/v1/capabilities/deployments/:deployment_id`| Read
`deployment:read`| Get one CI/CD run in full: whether it has finished, its status, commit, image and trigger reason.Surfaces: console, cli, agent

  * `deployment_id` (string, path, required)


`get_deployment_logs`| `GET /api/v1/capabilities/deployments/:deployment_id/logs`| Read
`deployment:read`| Get the captured output of one CI/CD run.Surfaces: console, cli, agent

  * `deployment_id` (string, path, required)


`get_deployment_pipeline`| `GET /api/v1/capabilities/deployments/:deployment_id/pipeline`| Read
`deployment:read`| Get the per-step breakdown of one CI/CD run: which stage failed, how long each took.Surfaces: console, cli, agent

  * `deployment_id` (string, path, required)


`get_domain_edge`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id/edge`| Read
`infrastructure:read`| Read a domain's load balancer type, its move between types, and the IAP that applies to each of its paths, with the level it comes from.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)


`get_domain_status`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id/status`| Read
`domain:read`| Check whether a domain's HTTPS certificate has been issued yet.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)


`get_edge`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/edge`| Read
`infrastructure:read`| Read an infrastructure's application load balancer, its domains' load balancer types, and its level of IAP.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_edge_request_logs`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/edge/request-logs`| Read
`infrastructure:read`| Read the requests the application load balancer answered: host, path, status, latency, and whether IAP answered each.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `domain` (string, query, optional)
  * `path` (string, query, optional)
  * `status` (string, query, optional)
  * `minutes` (integer, query, optional)
  * `limit` (integer, query, optional)


`get_github_app_status`| `GET /api/v1/capabilities/github/status`| Read
`settings:read`| Show the GitHub Apps connected to this instance, and the id an application must be linked to.Surfaces: console, cli, agentNone
`get_image_rescan`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/vulnerabilities/rescan`| Read
`infrastructure:read`| Say whether an infrastructure's image rescan is looking now, and when it last and next looks.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_infrastructure`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id`| Read
`infrastructure:read`| Get one infrastructure in detail: cluster endpoint, region, node pools, installed apps, provisioning status.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_infrastructure_config`| `GET /api/v1/capabilities/infrastructure-config`| Read
`infrastructure:read`| Read the network plan and cluster defaults a new infrastructure starts from.Surfaces: console, cli

  * `tag` (string, query, optional)


`get_infrastructure_features`| `GET /api/v1/capabilities/infrastructure/:infrastructure_id/features`| Read
`infrastructure:read`| What one infrastructure actually provides: its runtime, zero-trust posture and which platform apps are ready.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_infrastructure_limit`| `GET /api/v1/capabilities/infrastructure/limit`| Read
`infrastructure:read`| Say how many infrastructures this instance may have on each cloud, and where each may build.Surfaces: console, cli, agentNone
`get_infrastructure_quotas`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/quotas`| Read
`infrastructure:read`| Read an infrastructure's cloud quotas, and what they hold back.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_infrastructure_status`| `GET /api/v1/capabilities/infrastructure-status`| Read
`infrastructure:read`| Get the provisioning status of this instance's infrastructure.Surfaces: console, cli, agentNone
`get_infrastructure_vulnerabilities`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/vulnerabilities`| Read
`infrastructure:read`| List every image in use on an infrastructure, the platform's own included, with what its newest scan found.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `application_id` (string, query, optional)
  * `group` (string, query, optional; values: applications, platform, other)
  * `inventory_id` (string, query, optional)
  * `min_severity` (string, query, optional; values: critical, high, medium, low)
  * `fixable` (boolean, query, optional)
  * `limit` (integer, query, optional)
  * `offset` (integer, query, optional)


`get_installed_app`| `GET /api/v1/capabilities/installed-apps/:installed_app_id`| Read
`infrastructure:read`| Get one installed platform app: status, health, endpoint and config.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)


`get_installed_app_dashboard`| `GET /api/v1/capabilities/monitoring/installed-apps/:installed_app_id/dashboard`| Read
`infrastructure:read`| Read every catalogue metric for one installed Redis or Postgres, grouped.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)
  * `start` (string, query, optional)
  * `end` (string, query, optional)
  * `step` (string, query, optional)


`get_installed_app_metrics`| `GET /api/v1/capabilities/monitoring/installed-apps/:installed_app_id/metrics`| Read
`infrastructure:read`| Read the health metrics of one installed platform app (Redis, Postgres).Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)


`get_investigation`| `GET /api/v1/capabilities/investigations/:investigation_id`| Read
`service:read`| Read one investigation: its issue, its status, its report, and a page of its transcript.Surfaces: console, cli, agent

  * `investigation_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `offset` (integer, query, optional)


`get_investigation_status`| `POST /api/v1/capabilities/investigations/status`| Read
`service:read`| Read, for many issues at once, each one's newest investigation and whether one can be started.Surfaces: console, cli, agent

  * `subjects` (string, body, optional)
  * `log_lines` (string, body, optional)
  * `infrastructure_id` (string, body, optional)


`get_license`| `GET /api/v1/capabilities/license`| Read
`settings:read`| Read this instance's license: its state, when it renews, and whether its code would stop.Surfaces: console, cli, agentNone
`get_logs`| `GET /api/v1/capabilities/logs`| Read
`service:read`| Read application logs by name — no query language required.Surfaces: console, cli, agent

  * `application` (string, query, required)
  * `infrastructure_id` (string, query, optional)
  * `service` (string, query, optional)
  * `version` (string, query, optional)
  * `contains` (string, query, optional)
  * `minutes` (integer, query, optional)
  * `around` (string, query, optional)
  * `limit` (integer, query, optional)


`get_maintenance_pass`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/maintenance-pass`| Read
`infrastructure:read`| Read an infrastructure's last maintenance pass and what became of each lowered request.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_maintenance_window`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/maintenance-window`| Read
`infrastructure:read`| Read when maintenance may restart an infrastructure's platform components.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_metric`| `GET /api/v1/capabilities/metric`| Read
`service:read`| Read one metric for an application over a time window.Surfaces: console, cli, agent

  * `metric` (string, query, required)
  * `application` (string, query, required)
  * `infrastructure_id` (string, query, optional)
  * `service` (string, query, optional)
  * `minutes` (integer, query, optional)
  * `version` (string, query, optional)
  * `group_by` (string, query, optional)


`get_monitoring_retention`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/monitoring/retention`| Read
`infrastructure:read`| Read how long an infrastructure keeps its logs, traces and metrics, and how long its disks can.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_monitoring_status`| `GET /api/v1/capabilities/monitoring/status`| Read
`service:read`| Report which observability endpoints this infrastructure has on record.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)


`get_named_app_metric_series`| `GET /api/v1/capabilities/monitoring/raw/app-metric`| Read
`service:read`| Run a catalog metric for an installed app and return Prometheus's series verbatim.Surfaces: console

  * `app` (string, query, required)
  * `instance_name` (string, query, required)
  * `metric` (string, query, required)
  * `infra_id` (string, query, optional)
  * `start` (integer, query, optional)
  * `end` (integer, query, optional)
  * `step` (integer, query, optional)


`get_named_metric_series`| `GET /api/v1/capabilities/monitoring/raw/metric`| Read
`service:read`| Run a catalog metric for an application and return Prometheus's series verbatim.Surfaces: console

  * `metric` (string, query, required)
  * `application` (string, query, required)
  * `service` (string, query, optional)
  * `group_by` (string, query, optional)
  * `infra_id` (string, query, optional)
  * `start` (integer, query, optional)
  * `end` (integer, query, optional)
  * `step` (integer, query, optional)


`get_node_class`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/node-class`| Read
`infrastructure:read`| Read the node class's findings on an infrastructure: which nodes it would free, at what price and downtime.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_node_pool_defaults`| `GET /api/v1/capabilities/infrastructure-config/node-pools`| Read
`infrastructure:read`| Read the platform node pools a new infrastructure is created with.Surfaces: console, cli

  * `tag` (string, query, optional)


`get_notification_channel`| `GET /api/v1/capabilities/notifications/channels/:channel_id`| Read
`settings:read`| Read one notification channel and the newest messages it was sent, with what it answered.Surfaces: console, cli, agent

  * `channel_id` (string, path, required)


`get_optimizations`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/optimizations`| Read
`infrastructure:read`| Read an infrastructure's incidents and what the actor, Karpenter and the optimizer did about them.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `hours` (integer, query, optional)


`get_pipeline`| `GET /api/v1/capabilities/pipelines/:pipeline_id`| Read
`deployment:read`| Get one pipeline definition: its trigger and its build and deploy steps.Surfaces: console, cli, agent

  * `pipeline_id` (string, path, required)


`get_platform_app_config`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/platform-apps/:app_id/config`| Read
`infrastructure:read`| Read the editable component configuration of an installed platform app.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `app_id` (string, path, required)


`get_preferences`| `GET /api/v1/capabilities/settings/preferences`| Read
`settings:read`| Get the instance's timezone and its current UTC offset.Surfaces: console, cli, agentNone
`get_provisioning_setup`| `GET /api/v1/capabilities/infrastructure/:infrastructure_id/provisioning-setup`| Read
`infrastructure:read`| Provisioning's one setup after GKE: what the infrastructure's apps need granted by the person, as one script, and whether it is verified.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_pull_request_previews`| `GET /api/v1/capabilities/applications/:application_id/previews`| Read
`application:read`| A repository deployment's pull request previews: its setting, and each preview's status, addresses, databases and jobs.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`get_resource_deletions`| `GET /api/v1/capabilities/applications/:application_id/resource-deletions`| Read
`application:read`| List a deployment's deletions, newest first, each with what it deletes, what it keeps and its pull request.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `status` (string, query, optional)


`get_service`| `GET /api/v1/capabilities/services/:service_id`| Read
`service:read`| Get one service in detail: type, port, image, scaling, domain and WIF status.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_service_alerts`| `GET /api/v1/capabilities/services/:service_id/alerts`| Read
`service:read`| List a service's own alerts — each as its release declared it, the expression Prometheus or Loki evaluates, and whether it is firing.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_service_disk`| `GET /api/v1/capabilities/services/:service_id/disk`| Read
`service:read`| A worker's disk: its size and path, and how much of it is used.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_service_env_groups`| `GET /api/v1/capabilities/services/:service_id/env-groups`| Read
`service:read`| List the environment groups attached to a service, as ids.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_service_env_vars`| `GET /api/v1/capabilities/services/:service_id/env`| Read
`service:read`| List a service's environment variables: names, types and non-secret values.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_service_inframan_yaml`| `GET /api/v1/capabilities/services/:service_id/inframan-yaml`| Read
`service:read`| Render the inframan.yaml the platform believes an application should have.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_service_vulnerabilities`| `GET /api/v1/capabilities/services/:service_id/vulnerabilities`| Read
`service:read`| List the known vulnerabilities and baked-in secrets of a service's released image.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `deployment_id` (string, query, optional)
  * `min_severity` (string, query, optional; values: critical, high, medium, low)
  * `fixable` (boolean, query, optional)
  * `limit` (integer, query, optional)
  * `offset` (integer, query, optional)
  * `repository_limit` (integer, query, optional)
  * `repository_offset` (integer, query, optional)


`get_service_wif_info`| `GET /api/v1/capabilities/services/:service_id/wif-info`| Read
`service:read`| Get a service's Workload Identity Federation state and the identities it binds.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`get_sleep_run`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/sleep-runs/latest`| Read
`infrastructure:read`| Read an infrastructure's latest sleep or wake, step by step.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`get_storage_access_setup`| `GET /api/v1/capabilities/installed-apps/:installed_app_id/access/:service_id`| Read
`service:read`| Get the gcloud commands that let a service write to a Storage bucket, and whether it is done.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)
  * `service_id` (string, path, required)


`get_trace`| `GET /api/v1/capabilities/monitoring/traces/:trace_id`| Read
`service:read`| Get one distributed trace: every span, which service ran it and how long it took.Surfaces: console, cli, agent

  * `trace_id` (string, path, required)
  * `infrastructure_id` (string, query, optional)


`get_update_notification`| `GET /api/v1/capabilities/updates/notification`| Read
`settings:read`| Check whether a platform update is waiting for this instance.Surfaces: console, cli, agentNone
`get_vercel_connection`| `GET /api/v1/capabilities/vercel/connection`| Read
`settings:read`| Say whether this instance is connected to Vercel, to which team, by whom, and what Vercel last answered.Surfaces: console, cli, agentNone
`get_vercel_migration`| `GET /api/v1/capabilities/vercel/migrations/:migration_id`| Read
`application:read`| Read one Vercel migration: each step, every variable by name, the pull request, the preview.Surfaces: console, cli, agent

  * `migration_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `offset` (integer, query, optional)


`get_vercel_project`| `GET /api/v1/capabilities/vercel/projects/:project_id`| Read
`application:create`| Read one Vercel project and what moving it onto Inframan would take: build, repository, domains, crons, variable names.Surfaces: console, cli, agent

  * `project_id` (string, path, required)


`get_workload_domain`| `GET /api/v1/capabilities/settings/workload-domain`| Read
`settings:read`| Show the domain the hosting makes hostnames under, if it has one.Surfaces: console, cli, agentNone
`get_workload_recommendations`| `GET /api/v1/capabilities/infrastructure/:infrastructure_id/recommendations`| Read
`infrastructure:read`| What the optimizer's recommender would have each platform workload request, and how far it has got.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`import_environment`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/environment/import`| Write
`settings:update`| Put an exported environment file back: its env groups, secret groups and secrets, onto an infrastructure.Surfaces: console

  * `infrastructure_id` (string, path, required)
  * `file` (string, body, required)
  * `dry_run` (boolean, body, optional)


`install_addon`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/addons/:app_id/install`| Write
`infrastructure:provision`| Install a named Redis or Postgres onto an infrastructure.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `app_id` (string, path, required)
  * `instance_name` (string, body, required)
  * `tier` (string, body, required)
  * `memory` (string, body, optional)
  * `backup_hour_utc` (integer, body, optional)
  * `postgres_version` (string, body, optional)
  * `database_per_application` (boolean, body, optional)
  * `persistence` (boolean, body, optional)


`install_platform_app`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/platform-apps/:app_id/install`| Write
`infrastructure:provision`| Install an app from the store (Knative, KEDA, Grafana, LikeC4, pgweb, Redis, Postgres) onto an infrastructure.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `app_id` (string, path, required)
  * `instance_name` (string, body, optional)
  * `tier` (string, body, optional)
  * `memory` (string, body, optional)
  * `persistence` (boolean, body, optional)
  * `address` (string, body, optional)
  * `auth` (string, body, optional)


`link_pipeline`| `POST /api/v1/capabilities/applications/:application_id/pipelines`| Write
`deployment:create`| Attach a pipeline to an application so pushes run it.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `pipeline_id` (string, body, required)


`list_activity`| `GET /api/v1/capabilities/activity`| Read
`infrastructure:read`| Read the instance's activity feed: every application's events, and each infrastructure's own, newest first.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)
  * `application_id` (string, query, optional)
  * `categories` (string, query, optional)
  * `status` (string, query, optional)
  * `include_dismissed` (boolean, query, optional)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_agent_conversations`| `GET /api/v1/capabilities/agents/:service_id/conversations`| Read
`service:read`| List an always-on agent's conversations, the one last spoken in first.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_agent_runs`| `GET /api/v1/capabilities/agents/:service_id/runs`| Read
`service:read`| List an on-demand agent's runs, newest first.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_agent_templates`| `GET /api/v1/capabilities/agent-templates`| Read
`service:read`| List the agents Inframan can write for you: Docs Q&A, an incident analyser, issue to pull request.Surfaces: console, cli, agent

  * `application_id` (string, query, optional)
  * `infrastructure_id` (string, query, optional)


`list_agents`| `GET /api/v1/capabilities/agents`| Read
`service:read`| List the instance's agents: services of type agent, with their model, address, status and spend.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)
  * `application_id` (string, query, optional)


`list_alert_groups`| `GET /api/v1/capabilities/notifications/groups`| Read
`settings:read`| List the instance's alert groups: who hears each service alert and each pipeline's notify step.Surfaces: console, cli, agentNone
`list_app_components`| `GET /api/v1/installed-apps/:installed_app_id/components`| Read
`infrastructure:read`| List the components of an installed app and where each one stands: ready, failed, blocked, skipped.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)


`list_application_activity`| `GET /api/v1/capabilities/applications/:application_id/activity`| Read
`activity:read`| Read an application's activity feed: builds, deploys, config changes, traffic shifts and auto-remediations.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `categories` (string, query, optional)
  * `status` (string, query, optional)
  * `include_dismissed` (boolean, query, optional)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_application_deployments`| `GET /api/v1/capabilities/applications/:application_id/deployments`| Read
`application:read`| List the CI/CD runs for one application, across all of its services, newest first.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_application_revisions`| `GET /api/v1/capabilities/applications/:application_id/revisions`| Read
`application:read`| List an application's deployed revisions, newest first, with their traffic weights.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `limit` (integer, query, optional)


`list_applications`| `GET /api/v1/capabilities/applications`| Read
`application:read`| List the applications in this instance, with their services. Filter by repo_url to find which applications a repository backs.Surfaces: console, cli, agent

  * `repo_url` (string, query, optional)
  * `infrastructure_id` (string, query, optional)
  * `status` (string, query, optional)
  * `kind` (string, query, optional)


`list_cloud_accounts`| `GET /api/v1/capabilities/cloud-accounts`| Read
`settings:read`| List the linked GCP cloud accounts — the projects infrastructure can be provisioned into.Surfaces: console, cli, agentNone
`list_connectable_services`| `GET /api/v1/capabilities/services/:service_id/connectable-services`| Read
`service:read`| List the services this service may point a connection variable at.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`list_console_domains`| `GET /api/v1/capabilities/settings/console-domains`| Read
`settings:read`| List the hostnames this Inframan console itself is served on, and the IP they point at.Surfaces: console, cli, agentNone
`list_declared_appstore_items`| `GET /api/v1/capabilities/applications/:application_id/appstore-items`| Read
`application:read`| List the Postgres and Redis an application's inframan.yaml (or images manifest) declares under appstore:, each with its install and status.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`list_deployments`| `GET /api/v1/capabilities/deployments`| Read
`deployment:read`| The CI/CD run feed: recent deployments across the instance, newest first.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)
  * `status` (string, query, optional)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_domains`| `GET /api/v1/capabilities/domains`| Read
`domain:read`| List custom domains and the load-balancer IP their DNS must point at.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)


`list_env_group_vars`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/env-groups/:group_id/vars`| Read
`service:read`| List the variable KEYS in an environment group, without their values.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `group_id` (string, path, required)


`list_env_groups`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/env-groups`| Read
`service:read`| List an infrastructure's environment groups, with how many variables each holds.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`list_firing_cluster_alerts`| `GET /api/v1/capabilities/cluster-alerts`| Read
`service:read`| List the alerts Prometheus and Loki are firing right now in an infrastructure's cluster.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)


`list_github_branches`| `GET /api/v1/capabilities/github/branches`| Read
`settings:read`| List a repository's branches, with the head commit of each.Surfaces: console, cli, agent

  * `owner` (string, query, required)
  * `repo` (string, query, required)
  * `github_app_id` (string, query, optional)


`list_github_repositories`| `GET /api/v1/capabilities/github/repositories`| Read
`settings:read`| List the repositories the connected GitHub Apps can reach, each tagged with the App that reaches it.Surfaces: console, cli, agentNone
`list_infra_secrets`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/secrets`| Read
`settings:read`| List the secrets defined on an infrastructure, by name.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`list_infrastructures`| `GET /api/v1/capabilities/infrastructures`| Read
`infrastructure:read`| List the provisioned infrastructure environments (GKE clusters) in this instance.Surfaces: console, cli, agentNone
`list_investigations`| `GET /api/v1/capabilities/investigations`| Read
`service:read`| List the instance's investigations, newest first.Surfaces: console, cli, agent

  * `status` (string, query, optional)
  * `kind` (string, query, optional)
  * `application_id` (string, query, optional)
  * `infrastructure_id` (string, query, optional)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_kept_data`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/kept-data`| Read
`infrastructure:read`| List what deletions kept on an infrastructure — a service's disk, a Postgres's backups and password — newest first, or one deployment's.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `application_id` (string, query, optional)


`list_linked_pipelines`| `GET /api/v1/capabilities/applications/:application_id/pipelines`| Read
`deployment:read`| List the pipelines attached to an application, each with the infrastructure it deploys to.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`list_member_grants`| `GET /api/v1/capabilities/member-grants`| Read
`No permission listed`| List the capabilities members are granted beyond their role: everyone's for an admin, your own for anyone else.Surfaces: console, cli, agent

  * `member_id` (string, query, optional)


`list_metrics`| `GET /api/v1/capabilities/metrics`| Read
`service:read`| List the metrics that can be read, with what each one measures.Surfaces: console, cli, agentNone
`list_notification_channels`| `GET /api/v1/capabilities/notifications/channels`| Read
`settings:read`| List the instance's notification channels: where its alert groups send.Surfaces: console, cli, agentNone
`list_pipelines`| `GET /api/v1/capabilities/pipelines`| Read
`deployment:read`| List CI/CD pipelines, optionally for one infrastructure.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)


`list_platform_alerts`| `GET /api/v1/capabilities/alerts`| Read
`activity:read`| List the platform's own alert records — the console's bell: a release that failed, and what the platform asks a person to look at.Surfaces: console, cli, agent

  * `include_acknowledged` (boolean, query, optional)
  * `limit` (integer, query, optional)


`list_platform_apps`| `GET /api/v1/capabilities/platform-apps`| Read
`infrastructure:read`| List the installable platform apps and where they are installed.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, optional)


`list_release_stages`| `GET /api/v1/applications/:application_id/revisions/:revision_id/stages`| Read
`application:read`| List the release stages of one revision, in order, with each one's status and outputs.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `revision_id` (string, path, required)


`list_repository_workflows`| `GET /api/v1/capabilities/github/workflows`| Read
`deployment:read`| Read a repository's GitHub Actions workflows (.github/workflows/*.yml), each file whole, to bring one onto Inframan.Surfaces: console, cli, agent

  * `application_id` (string, query, optional)
  * `owner` (string, query, optional)
  * `repo` (string, query, optional)
  * `branch` (string, query, optional)
  * `github_app_id` (string, query, optional)


`list_scheduled_job_runs`| `GET /api/v1/capabilities/services/:service_id/scheduled-runs`| Read
`service:read`| A scheduled job's schedule, next runs and recent runs with their logs' ends.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `tail_lines` (integer, query, optional)


`list_service_alerts`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/service-alerts`| Read
`service:read`| List every service's own alerts on an infrastructure, by application and service, and whether each is firing.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `application_id` (string, query, optional)
  * `service` (string, query, optional)


`list_service_deployments`| `GET /api/v1/capabilities/services/:service_id/deployments`| Read
`service:read`| The build-and-deploy history of one service, newest first.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `limit` (integer, query, optional)
  * `cursor` (string, query, optional)


`list_services`| `GET /api/v1/capabilities/services`| Read
`service:read`| List every service in this instance across all applications.Surfaces: console, cli, agentNone
`list_storage_access`| `GET /api/v1/capabilities/installed-apps/:installed_app_id/access`| Read
`service:read`| List every service's access to a Storage bucket.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)


`list_vercel_migrations`| `GET /api/v1/capabilities/vercel/migrations`| Read
`application:read`| List this instance's Vercel migrations, newest first.Surfaces: console, cli, agent

  * `project` (string, query, optional)
  * `status` (string, query, optional)
  * `cursor` (string, query, optional)
  * `limit` (integer, query, optional)


`list_vercel_projects`| `GET /api/v1/capabilities/vercel/projects`| Read
`application:create`| List the connected Vercel team's projects: name, framework, Git repository and production branch.Surfaces: console, cli, agent

  * `cursor` (string, query, optional)
  * `limit` (integer, query, optional)
  * `search` (string, query, optional)


`move_vercel_domains`| `POST /api/v1/capabilities/vercel/migrations/:migration_id/domains`| Write
`domain:create`| Choose which of a migrated Vercel project's domains move to Inframan; Inframan follows their DNS.Surfaces: console, cli, agent

  * `migration_id` (string, path, required)
  * `domains` (string, body, required)


`open_database_ports`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/database-ports`| Write
`infrastructure:provision`| Add ports 5432 and 6379 to an infrastructure's ingress load balancer, once.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)


`open_optimization_pr`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/optimizations/pull-request`| Write
`infrastructure:provision`| Make an application's services' optimizer findings by one pull request to its inframan.yaml, and apply them now.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `workload_ids` (string, body, optional)
  * `workload_id` (string, body, optional)
  * `application_id` (string, body, optional)


`open_vulnerability_fix_pr`| `POST /api/v1/capabilities/services/:service_id/vulnerabilities/fix-pr`| Write
`service:update`| Open a pull request that moves a vulnerable package, or the base image, to its fixed version.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `vulnerability_id` (string, body, optional)
  * `package` (string, body, optional)
  * `manifest` (string, body, optional)
  * `deployment_id` (string, body, optional)


`preview_agent_template`| `GET /api/v1/capabilities/agent-templates/:template_id/preview`| Read
`service:read`| Write an agent from a template: the service's YAML for the name and options you give, and what is wrong with it.Surfaces: console, cli, agent

  * `template_id` (string, path, required)
  * `name` (string, query, optional)
  * `application_id` (string, query, optional)
  * `infrastructure_id` (string, query, optional)
  * `knowledge_content` (string, query, optional)
  * `knowledge_path` (string, query, optional)
  * `knowledge_url` (string, query, optional)
  * `auto_domain` (boolean, query, optional)
  * `slack_secret` (string, query, optional)
  * `open_pull_requests` (boolean, query, optional)
  * `model` (string, query, optional)
  * `adk` (boolean, query, optional)


`preview_chart_application`| `POST /api/v1/capabilities/chart-applications/preview`| Read
`application:create`| Check a chart application's manifest: render the chart against its cluster and list what it would make and what Inframan refuses, installing nothing.Surfaces: console, cli, agent

  * `manifest` (string, body, required)
  * `infrastructure_id` (string, body, optional)
  * `application_id` (string, body, optional)


`preview_maintenance`| `GET /api/v1/capabilities/infrastructures/:infrastructure_id/maintenance-preview`| Read
`infrastructure:read`| See what a maintenance pass would lower on an infrastructure, without changing anything.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`preview_resource_deletion`| `GET /api/v1/capabilities/applications/:application_id/resource-deletions/preview`| Read
`application:read`| List what a deployment's deletion could delete: each service, agent, Postgres and Redis, the data it holds, and what refuses it.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`provision_infrastructure`| `POST /api/v1/capabilities/infrastructures/provision`| Write
`infrastructure:provision`| Provision a new environment: private GKE cluster, VPC, registry, load balancer and the platform stack.Surfaces: console, cli, agent

  * `cloud_account_id` (string, body, required)
  * `name` (string, body, required)
  * `region` (string, body, required)
  * `tag` (string, body, required)
  * `zero_trust` (boolean, body, optional)
  * `cicd_type` (string, body, optional)
  * `secret_manager` (boolean, body, optional)
  * `node_pools` (string, body, required)
  * `primary_cidr` (string, body, optional)
  * `pod_cidr` (string, body, optional)
  * `service_cidr` (string, body, optional)


`query_logs`| `GET /api/v1/capabilities/logs/query`| Read
`infrastructure:read`| Run your own LogQL against an infrastructure, for what get_logs cannot reach.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, required)
  * `query` (string, query, required)
  * `minutes` (integer, query, optional)
  * `around` (string, query, optional)
  * `limit` (integer, query, optional)


`query_loki_logs`| `GET /api/v1/capabilities/monitoring/raw/loki/query`| Read
`service:read`| Run a log query against Loki and return its response verbatim.Surfaces: console

  * `query` (string, query, optional)
  * `application` (string, query, optional)
  * `service` (string, query, optional)
  * `version` (string, query, optional)
  * `level` (string, query, optional)
  * `start` (string, query, optional)
  * `end` (string, query, optional)
  * `limit` (string, query, optional)
  * `direction` (string, query, optional)
  * `infra_id` (string, query, optional)


`query_metrics`| `GET /api/v1/capabilities/metrics/query`| Read
`infrastructure:read`| Run your own PromQL against an infrastructure's metrics, for what get_metric's catalog does not cover.Surfaces: console, cli, agent

  * `infrastructure_id` (string, query, required)
  * `query` (string, query, required)
  * `minutes` (integer, query, optional)
  * `step` (integer, query, optional)


`query_prometheus_instant`| `GET /api/v1/capabilities/monitoring/raw/prometheus/query`| Read
`service:read`| Run a raw PromQL instant query and return Prometheus's response verbatim.Surfaces: console

  * `query` (string, query, required)
  * `infra_id` (string, query, optional)


`query_prometheus_range`| `GET /api/v1/capabilities/monitoring/raw/prometheus/query-range`| Read
`service:read`| Run a raw PromQL range query and return Prometheus's response verbatim.Surfaces: console

  * `query` (string, query, required)
  * `start` (string, query, optional)
  * `end` (string, query, optional)
  * `step` (string, query, optional)
  * `infra_id` (string, query, optional)


`reactivate_application`| `POST /api/v1/capabilities/applications/:application_id/reactivate`| Write
`application:update`| Bring a deactivated application back: release it again and mark it active.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `source` (string, body, optional)


`reconcile_infrastructure_ca`| `POST /api/v1/infrastructure/:infrastructure_id/infrastructure-ca`| Write
`infrastructure:provision`| Create an infrastructure's certificate authority, which Redis external access needs, by reconciling its gateway.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)


`redeploy_pull_request_preview`| `POST /api/v1/capabilities/applications/:application_id/previews/redeploy`| Write
`application:deploy`| Release a pull request's preview again from its pull request's head, as a person's release.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `number` (integer, body, required)


`refresh_infrastructure_quotas`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/quotas/refresh`| Write
`infrastructure:provision`| Read an infrastructure's quotas again now, and wake what they held once they have room.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`register_cloud_account`| `POST /api/v1/capabilities/cloud-accounts`| Write
`settings:update`| Start adding a GCP project or an AWS account as a cloud account: records it and returns the setup commands to run.Surfaces: console, cli, agent

  * `name` (string, body, required)
  * `cloud` (string, body, optional)
  * `gcp_project_id` (string, body, optional)
  * `aws_account_id` (string, body, optional)


`remove_agent_connection`| `DELETE /api/v1/capabilities/infrastructures/:infrastructure_id/agents/connections/:name`| Write
`infrastructure:provision`| Remove one of an infrastructure's model connections.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `name` (string, path, required)


`remove_chart_resource_types`| `POST /api/v1/capabilities/applications/:application_id/chart-resource-types/removal`| Write
`infrastructure:destroy`| Remove the resource types a deactivated operator chart brought, and every object of each in the cluster.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `names` (string, body, optional)
  * `confirm` (boolean, body, required)


`remove_console_domain`| `DELETE /api/v1/capabilities/settings/console-domains/:domain`| Write
`settings:update`| Stop serving this Inframan console on a hostname, removing it from the VM's Caddy config.Surfaces: console, cli

  * `domain` (string, path, required)


`remove_vercel_connection`| `DELETE /api/v1/capabilities/vercel/connection`| Write
`settings:update`| Disconnect this instance from Vercel and forget its token.Surfaces: console, cliNone
`renew_license`| `POST /api/v1/capabilities/license/renew`| Write
`settings:read`| Check this instance's license again now, instead of waiting for the next cycle.Surfaces: console, cliNone
`replay_release`| `POST /api/v1/capabilities/applications/:application_id/replay-release`| Write
`application:deploy`| Release a failed release's commit again: every service of the application, as a fresh release.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `deployment_id` (string, body, optional)
  * `commit` (string, body, optional)


`rescan_images`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/vulnerabilities/rescan`| Write
`service:update`| Check an infrastructure's images in use again now, or an application's or a service's.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `application_id` (string, body, optional)
  * `service_id` (string, body, optional)


`reset_infrastructure_status`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/reset`| Write
`infrastructure:provision`| Force an infrastructure record back to NEVER_PROVISIONED, abandoning whatever was built.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)


`restart_application`| `POST /api/v1/capabilities/applications/:application_id/restart`| Write
`application:deploy`| Restart the services of one serving revision, keeping the same version.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `revision_id` (string, body, optional)


`restore_activity_event`| `DELETE /api/v1/capabilities/activity/:event_id/dismiss`| Write
`activity:manage`| Put a dismissed activity event back into the default feed view.Surfaces: console, cli, agent

  * `event_id` (string, path, required)


`retry_addon_install`| `POST /api/v1/capabilities/installed-apps/:installed_app_id/retry`| Write
`infrastructure:provision`| Retry a failed Redis or Postgres install, in place.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)


`retry_domain`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id/retry`| Write
`domain:update`| Re-run certificate issuance for a domain whose HTTPS setup failed.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)


`retry_infrastructure_provisioning`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/retry`| Write
`infrastructure:provision`| Re-run provisioning for an infrastructure that failed, using the configuration it already has.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`reveal_addon_password`| `POST /api/v1/capabilities/installed-apps/:installed_app_id/external-access/password`| Write
`infrastructure:provision`| Show a Redis or PostgreSQL install's password while its external access is open, or Grafana's admin, LikeC4's or pgweb's sign-in password.Surfaces: console, cli

  * `installed_app_id` (string, path, required)


`rotate_agent_webhook`| `POST /api/v1/capabilities/agents/:service_id/webhook/rotate`| Write
`service:deploy`| Make an on-demand agent's webhook URL, or a new one; the URL is shown once.Surfaces: console, cli

  * `service_id` (string, path, required)


`run_agent`| `POST /api/v1/capabilities/agents/:service_id/runs`| Write
`service:deploy`| Start a run of an on-demand agent now, with an optional input.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `input` (string, body, optional)
  * `resume_from` (string, body, optional)


`run_maintenance_pass`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/maintenance-passes`| Write
`infrastructure:provision`| Apply every finding of the optimizer on an infrastructure now.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`run_scheduled_job`| `POST /api/v1/capabilities/services/:service_id/scheduled-runs`| Write
`service:deploy`| Run a scheduled job now, outside its schedule.Surfaces: console, cli

  * `service_id` (string, path, required)


`save_application_manifest`| `PUT /api/v1/capabilities/applications/:application_id/manifest`| Write
`application:deploy`| Keep a new version of an image or chart application's manifest and release it.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `manifest` (string, body, required)
  * `note` (string, body, optional)


`search_traces`| `GET /api/v1/capabilities/monitoring/traces`| Read
`service:read`| List recent distributed traces, newest first, optionally for one service.Surfaces: console, cli, agent

  * `service` (string, query, optional)
  * `infrastructure_id` (string, query, optional)
  * `minutes` (integer, query, optional)
  * `limit` (integer, query, optional)


`set_addon_external_access`| `PUT /api/v1/capabilities/installed-apps/:installed_app_id/external-access`| Write
`infrastructure:provision`| Open, extend or close a Redis or PostgreSQL install's access from outside the cluster.Surfaces: console, cli

  * `installed_app_id` (string, path, required)
  * `mode` (string, body, required; values: off, permanent, temporary)
  * `duration_minutes` (integer, body, optional)


`set_adk_agents`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/adk-agents`| Write
`infrastructure:provision`| Turn an infrastructure's ADK agents on or off: installs, or removes, the Temporal they run on.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, required)


`set_agent_connection`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/agents/connections`| Write
`infrastructure:provision`| Add a model connection to an infrastructure, or change the one of that name.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `name` (string, body, optional)
  * `provider` (string, body, required; values: anthropic_federation, anthropic_api_key, openai, azure_openai, openai_compatible, gemini, vertex_ai, bedrock)
  * `organization_id` (string, body, optional)
  * `federation_rule_id` (string, body, optional)
  * `service_account_id` (string, body, optional)
  * `workspace_id` (string, body, optional)
  * `api_key_secret` (string, body, optional)
  * `default_model` (string, body, optional)
  * `default` (boolean, body, optional)
  * `region` (string, body, optional)
  * `project_id` (string, body, optional)
  * `test_model` (string, body, optional)
  * `base_url` (string, body, optional)
  * `api` (string, body, optional; values: chat_completions, responses)
  * `prices` (string, body, optional)


`set_business_hours`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/business-hours`| Write
`infrastructure:provision`| Schedule the hours an infrastructure stays up, sleeping it the rest of the week.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, optional)
  * `weekdays` (string, body, optional)
  * `start` (string, body, required)
  * `stop` (string, body, required)
  * `timezone` (string, body, optional)


`set_cicd_type`| `PUT /api/v1/capabilities/infrastructure/:infrastructure_id/cicd-type`| Write
`infrastructure:provision`| Switch where an infrastructure builds its images: on Inframan's builder machines, or inside the infrastructure on its own node pool.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `type` (string, body, required)


`set_cloud_account_secret_manager`| `POST /api/v1/cloud-accounts/:cloud_account_id/secret-manager`| Write
`settings:update`| Put Secret Manager's grants in a cloud account's role list, or take them out.Surfaces: console, cli

  * `cloud_account_id` (string, path, required)
  * `enabled` (boolean, body, required)


`set_connection_env_var`| `PUT /api/v1/capabilities/services/:service_id/connections`| Write
`service:update`| Connect a service to a sibling service or an installed database.Surfaces: console, cli

  * `service_id` (string, path, required)
  * `key` (string, body, required)
  * `target_service_id` (string, body, optional)
  * `target_installed_app_id` (string, body, optional)


`set_default_agent_connection`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/agents/connections/:name/default`| Write
`infrastructure:provision`| Make one of an infrastructure's model connections its default.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `name` (string, path, required)


`set_domain_iap`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id/edge/iap`| Write
`infrastructure:provision`| Set a domain's Identity-Aware Proxy block: who may reach it, through Google sign-in.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)
  * `iap` (string, body, optional)


`set_domain_type`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/domains/:domain_id/edge/type`| Write
`infrastructure:provision`| Move a custom domain between the network (l4) and the application (l7) load balancer.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `domain_id` (string, path, required)
  * `type` (string, body, required)


`set_edge_iap`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/edge/iap`| Write
`infrastructure:provision`| Set the infrastructure's Identity-Aware Proxy block: who may reach it, through Google sign-in.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `iap` (string, body, optional)


`set_edge_load_balancer`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/edge/load-balancer`| Write
`infrastructure:provision`| Turn an infrastructure's application load balancer on or off.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, required)


`set_edge_request_logs`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/edge/request-logs`| Write
`infrastructure:provision`| Turn the application load balancer's request logs on or off for an infrastructure.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, required)
  * `sample_percent` (integer, body, optional)


`set_env_var`| `PUT /api/v1/capabilities/services/:service_id/env`| Write
`service:update`| Set a plain environment variable on a service.Surfaces: console, cli

  * `service_id` (string, path, required)
  * `key` (string, body, required)
  * `value` (string, body, required)
  * `is_build_arg` (boolean, body, optional)


`set_github_personal_access_token`| `POST /api/v1/capabilities/github/token`| Write
`settings:update`| Store the calling user's GitHub Personal Access Token, encrypted.Surfaces: console, cli

  * `token` (string, body, required)


`set_investigator_settings`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/investigator`| Write
`infrastructure:provision`| Set what an infrastructure's investigations call and may spend.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `model` (string, body, optional)
  * `budget` (string, body, optional)
  * `month_budget` (string, body, optional)


`set_maintenance_window`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/maintenance-window`| Write
`infrastructure:provision`| Set when maintenance may restart an infrastructure's platform components.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, optional)
  * `weekdays` (string, body, optional)
  * `start` (string, body, optional)
  * `hours` (integer, body, optional)
  * `timezone` (string, body, optional)
  * `acknowledge_business_hours` (boolean, body, optional)


`set_member_grants`| `POST /api/v1/capabilities/member-grants`| Write
`settings:update`| Grant a member of this instance capabilities by name beyond their role, or take grants off.Surfaces: console, cli

  * `member_id` (string, body, required)
  * `member_email` (string, body, optional)
  * `add` (string, body, optional)
  * `expires_at` (string, body, optional)
  * `remove` (string, body, optional)


`set_monitoring_retention`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/monitoring/retention`| Write
`infrastructure:provision`| Set how long an infrastructure keeps its logs, traces or metrics, in days.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `logs_days` (integer, body, optional)
  * `traces_days` (integer, body, optional)
  * `metrics_days` (integer, body, optional)


`set_postgres_client`| `PUT /api/v1/capabilities/installed-apps/:installed_app_id/client`| Write
`infrastructure:provision`| Switch a PostgreSQL install's client on or off: whether pgweb, the infrastructure's database client (DbGate), connects to it.Surfaces: console, cli

  * `installed_app_id` (string, path, required)
  * `enabled` (boolean, body, required)
  * `pgweb` (string, body, optional)


`set_postgres_database_per_application`| `PUT /api/v1/capabilities/installed-apps/:installed_app_id/database-per-application`| Write
`infrastructure:provision`| Switch whether a basic PostgreSQL install gives each application that connects to it a database and a login of its own.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)
  * `enabled` (boolean, body, required)


`set_pull_request_previews`| `PUT /api/v1/capabilities/applications/:application_id/previews`| Write
`application:update`| Turn a repository deployment's pull request previews on or off, and say where and for which base branches.Surfaces: console, cli

  * `application_id` (string, path, required)
  * `enabled` (boolean, body, required)
  * `infrastructure_id` (string, body, optional)
  * `max_open` (integer, body, optional)
  * `base_branches` (string, body, optional)
  * `expire_after_days` (integer, body, optional)
  * `drafts` (boolean, body, optional)
  * `scale_to_zero` (boolean, body, optional)


`set_secret_manager`| `POST /api/v1/infrastructure/:infrastructure_id/secret-manager`| Write
`infrastructure:provision`| Turn an infrastructure's Secret Manager on or off: whether it keeps secrets in its cloud account's secret manager.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, required)


`set_vercel_connection`| `PUT /api/v1/capabilities/vercel/connection`| Write
`settings:update`| Connect this instance to Vercel with an access token, replacing any connection it had.Surfaces: console, cli

  * `token` (string, body, required)
  * `team` (string, body, optional)


`set_vercel_migration_value`| `PUT /api/v1/capabilities/vercel/migrations/:migration_id/values`| Write
`application:create`| Paste one write-only variable's value for a Vercel migration; it goes straight to its secret.Surfaces: console, cli

  * `migration_id` (string, path, required)
  * `entry` (string, body, required)
  * `value` (string, body, required)


`set_zero_trust`| `PUT /api/v1/capabilities/infrastructure/:infrastructure_id/zero-trust`| Write
`infrastructure:provision`| Switch an infrastructure's zero-trust posture on or off at runtime. Not available in this release.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `enabled` (boolean, body, required)


`sleep_infrastructure`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/sleep`| Write
`infrastructure:provision`| Send a cluster to sleep now, before its window closes.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)


`start_investigation`| `POST /api/v1/capabilities/investigations`| Write
`service:deploy`| Start the platform's investigator on an issue: it finds the root cause and reports it, changing nothing.Surfaces: console, cli, agent

  * `subject` (string, body, optional)
  * `log_line` (string, body, optional)


`start_vercel_migration`| `POST /api/v1/capabilities/vercel/migrations`| Write
`application:create`| Start moving a Vercel project onto Inframan: copy its values, run the migrator, release a preview.Surfaces: console, cli

  * `project_id` (string, body, required)
  * `production_infrastructure_id` (string, body, required)
  * `preview_infrastructure_id` (string, body, optional)
  * `name` (string, body, optional)
  * `model` (string, body, optional)
  * `budget` (string, body, optional)


`stop_agent_run`| `POST /api/v1/capabilities/agents/:service_id/runs/:run_id/stop`| Write
`service:deploy`| Stop a run of an agent that waits or runs.Surfaces: console, cli, agent

  * `service_id` (string, path, required)
  * `run_id` (string, path, required)


`stop_release`| `POST /api/v1/capabilities/applications/:application_id/stop-release`| Write
`application:deploy`| Stop a release that is still running. Nothing it has not deployed is deployed, and traffic does not move.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `commit` (string, body, optional)
  * `deployment_id` (string, body, optional)


`stop_vercel_deployments`| `POST /api/v1/capabilities/vercel/migrations/:migration_id/stop-vercel`| Write
`settings:update`| Stop Vercel building a migrated project's pushes, once every domain moved serves from Inframan.Surfaces: console, cli

  * `migration_id` (string, path, required)
  * `confirm` (string, body, required)


`test_agent_connection`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/agents/connections/test`| Write
`infrastructure:provision`| Test one of an infrastructure's model connections: one exchange and one tiny call through its gateway.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `name` (string, body, optional)


`test_alert_group`| `POST /api/v1/capabilities/notifications/groups/:group_id/test`| Write
`settings:update`| Send each of an alert group's channels a test message now, as the group's messages come, and say what each answered.Surfaces: console, cli

  * `group_id` (string, path, required)


`test_notification_channel`| `POST /api/v1/capabilities/notifications/channels/:channel_id/test`| Write
`settings:update`| Send a notification channel a test message now, and say what it answered.Surfaces: console, cli

  * `channel_id` (string, path, required)


`uninstall_platform_app`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/platform-apps/:app_id/uninstall`| Write
`infrastructure:provision`| Uninstall Knative, KEDA, Grafana, LikeC4 or pgweb from an infrastructure, removing it from the cluster.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `app_id` (string, path, required)
  * `keep_data` (boolean, body, optional)


`unlink_pipeline`| `DELETE /api/v1/capabilities/applications/:application_id/pipelines/:pipeline_id`| Write
`deployment:create`| Detach a pipeline from an application without deleting it.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `pipeline_id` (string, path, required)


`update_alert_group`| `PUT /api/v1/capabilities/notifications/groups/:group_id`| Write
`settings:update`| Change an alert group: its description, channels, whether it sends resolves, or whether it is on.Surfaces: console, cli

  * `group_id` (string, path, required)
  * `name` (string, body, optional)
  * `description` (string, body, optional)
  * `channel_ids` (string, body, optional)
  * `send_resolved` (boolean, body, optional)
  * `enabled` (boolean, body, optional)


`update_application`| `PUT /api/v1/capabilities/applications/:application_id`| Write
`application:update`| Change an application's default branch, for it and all its services: what a release no push started builds, and where its pull requests merge.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `branch` (string, body, required)


`update_application_pools`| `PUT /api/v1/capabilities/infrastructure/:infrastructure_id/application-pools`| Write
`infrastructure:provision`| Change an infrastructure's application pools: Karpenter's pools on AWS, its classes on nonprod GKE.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `node_pools` (string, body, required)


`update_cloud_account`| `PUT /api/v1/capabilities/cloud-accounts/:cloud_account_id`| Write
`settings:update`| Change the name or service-account emails on an existing cloud account link.Surfaces: console, cli

  * `cloud_account_id` (string, path, required)
  * `name` (string, body, optional)
  * `gcp_project_id` (string, body, optional)
  * `sa_email` (string, body, optional)
  * `cluster_sa_email` (string, body, optional)
  * `builder_sa_email` (string, body, optional)


`update_env_group_vars`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/env-groups/:group_id/vars`| Write
`service:update`| Set variables in an environment group, upserting by key.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `group_id` (string, path, required)
  * `variables` (string, body, required)


`update_grafana_settings`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/grafana/settings`| Write
`infrastructure:provision`| Change where an infrastructure's Grafana is served, or how people sign in to it.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `address` (string, body, optional)
  * `auth` (string, body, optional)


`update_installed_app_config`| `PUT /api/v1/capabilities/installed-apps/:installed_app_id/config`| Write
`infrastructure:provision`| Change the settings of one installed Redis or Postgres instance.Surfaces: console, cli

  * `installed_app_id` (string, path, required)
  * `redis_config` (string, body, optional)
  * `tier_overrides` (string, body, optional)


`update_likec4_settings`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/likec4/settings`| Write
`infrastructure:provision`| Change where an infrastructure's LikeC4 is served, or how people sign in to it.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `address` (string, body, optional)
  * `auth` (string, body, optional)


`update_notification_channel`| `PUT /api/v1/capabilities/notifications/channels/:channel_id`| Write
`settings:update`| Change a notification channel: its settings, whether it is on, or its secret.Surfaces: console, cli

  * `channel_id` (string, path, required)
  * `name` (string, body, optional)
  * `enabled` (boolean, body, optional)
  * `smtp_host` (string, body, optional)
  * `smtp_port` (integer, body, optional)
  * `smtp_security` (string, body, optional; values: starttls, tls)
  * `smtp_username` (string, body, optional)
  * `from_address` (string, body, optional)
  * `from_name` (string, body, optional)
  * `recipients` (string, body, optional)
  * `webhook_url` (string, body, optional)
  * `secret` (string, body, optional)
  * `rules` (string, body, optional)


`update_pgweb_settings`| `PUT /api/v1/capabilities/infrastructures/:infrastructure_id/pgweb/settings`| Write
`infrastructure:provision`| Change where an infrastructure's database client (pgweb, running DbGate) is served, or how people sign in to it.Surfaces: console, cli

  * `infrastructure_id` (string, path, required)
  * `address` (string, body, optional)
  * `auth` (string, body, optional)


`update_pipeline`| `PUT /api/v1/capabilities/pipelines/:pipeline_id`| Write
`deployment:create`| Replace a pipeline's definition with new YAML.Surfaces: console, cli, agent

  * `pipeline_id` (string, path, required)
  * `yaml` (string, body, required)
  * `format` (string, body, optional; values: inframan, github, json)
  * `drop_unsupported` (boolean, body, optional)


`update_preferences`| `PUT /api/v1/capabilities/settings/preferences`| Write
`settings:update`| Set the instance's display timezone, instance-wide.Surfaces: console, cli, agent

  * `timezone` (string, body, required)


`update_revision_setting`| `PATCH /api/v1/capabilities/applications/:application_id/revision-setting`| Write
`application:deploy`| Choose which revision serves an application: latest, a fixed one, or a split. THIS IS HOW YOU ROLL BACK.Surfaces: console, cli, agent

  * `application_id` (string, path, required)
  * `mode` (string, body, required; values: latest, fixed, split)
  * `revision_id` (string, body, optional)
  * `splits` (string, body, optional)


`update_service_env_groups`| `PUT /api/v1/capabilities/services/:service_id/env-groups`| Write
`service:update`| Replace the environment groups attached to a service.Surfaces: console, cli

  * `service_id` (string, path, required)
  * `env_group_ids` (string, body, required)


`validate_route`| `GET /api/v1/capabilities/domains/validate-route`| Read
`domain:read`| Check whether a domain and path prefix are free before assigning them to a service.Surfaces: console, cli, agent

  * `domain` (string, query, required)
  * `path_prefix` (string, query, optional)


`verify_application_identities`| `POST /api/v1/capabilities/applications/:application_id/identities/verify`| Write
`service:update`| Verify every service of an application that is waiting for its cloud identity, at once.Surfaces: console, cli, agent

  * `application_id` (string, path, required)


`verify_builder_identity`| `POST /api/v1/capabilities/infrastructure/:infrastructure_id/builder-identity/verify`| Write
`infrastructure:provision`| Verify an in-cluster infrastructure's build identity by reading the builder account's IAM policy, after the user has run the ceremony.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`verify_cloud_account`| `POST /api/v1/capabilities/cloud-accounts/:cloud_account_id/verify`| Write
`settings:update`| Check that a cloud account's setup was run, by acting as the account.Surfaces: console, cli, agent

  * `cloud_account_id` (string, path, required)


`verify_cloud_identity`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/addons/:app_id/cloud-identity/verify`| Write
`infrastructure:provision`| Check an add-on's cloud identity is set up, by reading its IAM policy as the cloud account.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
  * `app_id` (string, path, required)
  * `tier` (string, body, optional)


`verify_provisioning_setup`| `POST /api/v1/capabilities/infrastructure/:infrastructure_id/provisioning-setup/verify`| Write
`infrastructure:provision`| Verify provisioning's setup after the user has run its script; a pass resumes provisioning.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)


`verify_storage_access`| `POST /api/v1/capabilities/installed-apps/:installed_app_id/access/:service_id/verify`| Write
`service:update`| Verify a service's grant on a Storage bucket by reading the bucket's IAM policy, after the user ran the grant commands.Surfaces: console, cli, agent

  * `installed_app_id` (string, path, required)
  * `service_id` (string, path, required)


`verify_vercel_migration`| `POST /api/v1/capabilities/vercel/migrations/:migration_id/verify`| Write
`application:create`| Compare a Vercel migration's site on Vercel and on Inframan again, page by page.Surfaces: console, cli, agent

  * `migration_id` (string, path, required)
  * `paths` (string, body, optional)
  * `vercel_url` (string, body, optional)


`verify_wif`| `POST /api/v1/capabilities/services/:service_id/wif-verify`| Write
`service:update`| Prove a service's Workload Identity binding works, after the ceremony was run.Surfaces: console, cli, agent

  * `service_id` (string, path, required)


`wake_infrastructure`| `POST /api/v1/capabilities/infrastructures/:infrastructure_id/wake`| Write
`infrastructure:provision`| Bring a sleeping cluster back now, without waiting for its start time.Surfaces: console, cli, agent

  * `infrastructure_id` (string, path, required)
