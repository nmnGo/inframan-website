# Migrate an application

Plan a staging migration from Heroku, Render, Railway, Docker Compose, or existing Terraform-managed infrastructure.

[Read on the web](https://getinframan.online/docs/migrate/)

Start with one representative staging service. Keep the current platform serving production until the team has tested reachability, release recovery, ownership and cloud charges in the new environment.

## Inventory what you run today

Current setup| Check before you move
---|---
Heroku| Map Procfile web and worker processes to container commands. Record add-on connections and what runs during the release phase. See the [Heroku comparison](https://getinframan.online/compare/heroku/).
Render| Record health checks, service addresses and which traffic moves only after readiness. See the [Render comparison](https://getinframan.online/compare/render/).
Railway| Record environment variables, volumes and the configuration you would need to restore an earlier release. See the [Railway comparison](https://getinframan.online/compare/railway/).
Docker Compose| Inventory service images, ports, network names, health checks and volume data. Convert these individually using the [configuration reference](https://getinframan.online/docs/deploy/inframan-yaml/) and [connection settings](https://getinframan.online/docs/deploy/connections/).
Terraform| Document the owner of each existing cloud resource and the proposed staging boundary. Choose a dedicated staging account or project where feasible and review [Inframan’s provisioning permissions](https://getinframan.online/docs/provision/permissions/) before applying any configuration.

## Rehearse the first release

  1. Choose the cloud account and read the [quickstart](https://getinframan.online/docs/quickstart/). Start with non-production data.
  2. [Deploy your repository](https://getinframan.online/docs/deploy/create-application/) and confirm the same version starts and passes readiness checks. Inject sensitive values through the [supported secret settings](https://getinframan.online/docs/deploy/environment-variables/).
  3. Decide who owns database backups and data consistency during a switch. Test restoration before planning a production data move.
  4. Rehearse a failed release and [moving traffic between revisions](https://getinframan.online/docs/deploy/revisions/). Validate logs and metrics before redirecting any live traffic.
