# AWS and Google Cloud capabilities

Compare EKS and GKE provisioning, production node pools, right-sizing, control-plane options and network boundaries.

[Read on the web](https://getinframan.online/docs/provision/cloud-comparison/)

Check the differences that affect provisioning, capacity and production readiness before choosing a cloud. A staging cluster exercises the deployment flow. Use the documented production configuration when estimating costs or capacity.

## Platform by cloud

Capability| AWS| Google Cloud
---|---|---
Kubernetes| Amazon EKS with Karpenter node pools.| Google Kubernetes Engine with the GKE cluster autoscaler and non-production Spot placement.
Production application pools| Select supported instance families and sizes in application pools.| Application pools retain their original machine type. Check pod requests against allocatable capacity on the documented node types.
Application right-sizing| Use workload metrics to review and update resource requests.| The resource optimizer can open a configuration pull request and apply proposed resource changes to running workloads during review.
Control plane| Inframan-hosted.| Inframan-hosted or a self-hosted Google Cloud control plane for one Google Cloud infrastructure.
Application-edge identity| Review access on the supported load balancer and your application.| Optional Identity-Aware Proxy for supported L7 domains. Optional zero-trust networking uses permissive mutual TLS.
Bundled databases| PostgreSQL and Redis add-ons are for non-production.| PostgreSQL and Redis add-ons are for non-production.

## Estimate production capacity

Use the [Google Cloud production pool table](https://getinframan.online/docs/provision/node-pools/#production-google-cloud) or the [AWS configuration](https://getinframan.online/docs/provision/node-pools/#aws) to estimate baseline provider costs. Add the application pools and cloud charges for storage, load balancers, NAT and network traffic. Estimate the separate Inframan workload fee with the [pricing calculator](https://getinframan.online/pricing/).

Before connecting an existing database, compare address ranges and ownership of the network route. See the [landing zone](https://getinframan.online/docs/provision/landing-zone/), [cloud permissions](https://getinframan.online/docs/provision/permissions/) and [right-sizing workflow](https://getinframan.online/docs/optimize/right-sizing/).

## Plan private access to production databases

Use the built-in add-ons to test application behavior in staging. Connect production workloads to a database you operate or a managed service such as Amazon RDS or Cloud SQL. Design the network connection and database provisioning in your cloud account.

  * **AWS.** Compare the database network with the Inframan VPC range, `10.0.0.0/16`. Verify routing in both directions, DNS resolution, and which source the database security group sees. Test access to the private endpoint from a workload on the target cluster. See [RDS network configurations](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Scenarios.html).
  * **Google Cloud.** Check whether the Cloud SQL instance uses private services access or Private Service Connect, and plan a connection from the workload VPC. VPC Network Peering does not carry traffic through a second peering connection. See [Cloud SQL private IP configuration options](https://docs.cloud.google.com/sql/docs/postgres/private-ip).
  * **Both clouds.** Use authenticated TLS and database credentials scoped to the application. Store credentials through the documented [secret workflow](https://getinframan.online/docs/secure/secrets/). Verify DNS, a test query, and restore access before moving application traffic.
