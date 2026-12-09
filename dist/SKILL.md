---
name: inframan
description: Use the Inframan docs and your instance’s approved MCP connection for Kubernetes and CI/CD workflows.
---

# Inframan

Inframan is a bring-your-own-cloud platform for AWS EKS and Google Cloud GKE.
It provisions and runs Kubernetes, CI/CD, the gateway, scaling and observability
inside the customer's cloud account.

## Start here

- Documentation — https://getinframan.online/docs/
- Staging quickstart — https://getinframan.online/how-to-connect/#staging
- Architecture — https://getinframan.online/architecture/
- Permissions — https://getinframan.online/docs/provision/permissions/
- Billing — https://getinframan.online/pricing/
- Machine-readable index — https://getinframan.online/llms.txt

## Connect through MCP

Get the instance-specific MCP URL from **Connect AI** in the Inframan console.
Use the setup instructions at
https://getinframan.online/docs/get-started/ai-assistants/.

Read the MCP resource inframan://instructions before operating the platform.
The resource describes current instance state, the configuration schema and the
platform's operation order. Sign in through the documented OAuth flow.
The assistant acts with the connected user's role and an instance-scoped token.
Keep tool approval prompts enabled.

Ask for a release's status, error logs, metrics or traces by name.
Use the resulting evidence to propose changes and obtain the required approval.
Use staging for the first evaluation.

## Boundaries

Supported providers are AWS and Google Cloud. Follow each capability's provider
and release-status limits in the documentation.
Cloud identities belong to the customer and can be revoked there.
Self-healing acts on supported platform components. Application resource
configuration follows inframan.yaml.
A person handles setting secret values, changing node pools and destructive
operations excluded from MCP. See
https://getinframan.online/docs/secure/ai-assistants/.

## Rates

- Compute: $13 per vCPU per month.
- Memory: $6 per GB RAM per month.

The fee is prorated for CPU and RAM requested by customer apps and installed add-ons.
Inframan’s own platform services are excluded from the standard platform fee.
The estimator is at https://getinframan.online/pricing/.
AWS or Google Cloud bills underlying infrastructure separately.
