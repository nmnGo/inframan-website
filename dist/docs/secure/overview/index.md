# Secure

How Inframan keeps your cloud, your workloads and your data safe: no stored keys, private clusters, secrets in your own secret manager, and one permission model for people and AI agents.

[Read on the web](https://getinframan.online/docs/secure/overview/)

Inframan is built so that the things you most need to protect never leave your control: your workloads and data stay in your cloud account, Inframan holds no key to that account, and everyone who acts on the platform, people and AI assistants alike, goes through the same permissions.

## Principles

**[Your cloud, your data](https://getinframan.online/docs/secure/data-and-audit/)**

Clusters, databases, backups, images, secrets, metrics, logs and traces all live in your own Google Cloud project or AWS account.

**[No keys to steal](https://getinframan.online/docs/provision/permissions/)**

Inframan never stores a credential for your cloud. It acts through identities you created, and you can revoke them from your cloud at any time.

**[Private by default](https://getinframan.online/docs/secure/network/)**

Nodes have no public IP addresses, monitoring data has no public address, and kubectl goes through an authenticated tunnel.

**[One permission model](https://getinframan.online/docs/secure/sign-in-and-roles/)**

Admin, Developer and Viewer roles apply the same way in the console, the CLI and to AI assistants.

## At a glance

Area| How it's protected| Read more
---|---|---
Signing in| Google sign-in, invitation only, short-lived tokens| [Sign-in and roles](https://getinframan.online/docs/secure/sign-in-and-roles/)
Cloud access| Impersonation on Google Cloud, role assumption with a pinned identity on AWS, no stored keys| [Permissions reference](https://getinframan.online/docs/provision/permissions/)
Your services' cloud access| Each service gets its own cloud identity, with no key file| [Workload identity](https://getinframan.online/docs/secure/workload-identity/)
Secrets| Kept in your cloud's secret manager, referenced by name, mounted at runtime| [Secrets](https://getinframan.online/docs/secure/secrets/)
Images and dependencies| Every release's image and repository scanned in your cluster, rescanned daily, signed in your KMS| [Vulnerability scanning](https://getinframan.online/docs/secure/vulnerabilities/)
Network| Private nodes, an allow-listed Kubernetes API, optional zero-trust networking| [Network security](https://getinframan.online/docs/secure/network/)
Traffic| Free, auto-renewing TLS for every domain, HTTP redirected to HTTPS| [Custom domains](https://getinframan.online/docs/deploy/domains/)
Who reaches a service| Google sign-in in front of a service, a domain or an infrastructure, on Google Cloud| [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/)
AI assistants| OAuth per instance, same roles as people, destructive actions withheld| [AI assistant access](https://getinframan.online/docs/secure/ai-assistants/)
Agents| No credential in an agent's pod. Its tools, hosts, approvals and spend are enforced outside it| [Security and budgets](https://getinframan.online/docs/agents/security-and-budgets/)
Audit| Every cloud action appears in your own cloud audit logs| [Data and audit](https://getinframan.online/docs/secure/data-and-audit/)

## What you're responsible for

Inframan secures the platform it runs and the way it reaches your cloud. You're responsible for:

  * Your application code and its dependencies, including the base images in your `Dockerfile`s. Inframan scans them on every release and every day, and opens fix pull requests when you ask, but what ships is yours to decide. See [Vulnerability scanning](https://getinframan.online/docs/secure/vulnerabilities/).
  * The permissions you grant to your services' own identities.
  * Who you invite, and with which role.
  * Your DNS records and the domains you attach.



To cut Inframan off from a cloud account at any time, see [Revoking access](https://getinframan.online/docs/provision/permissions/#revoking-access).
