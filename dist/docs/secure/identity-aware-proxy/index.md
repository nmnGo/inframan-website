# Identity-Aware Proxy

Put a service, a domain or a whole infrastructure behind Google sign-in, so only the people and groups you name can reach it.

[Read on the web](https://getinframan.online/docs/secure/identity-aware-proxy/)

**Identity-Aware Proxy** (IAP) puts Google sign-in in front of a web service. A request reaches the service only once the person has signed in with a Google account that's on the list you give, and IAP checks every request, not only the first.

It runs on the [application load balancer](https://getinframan.online/docs/deploy/load-balancers/), so it applies only on **L7 domains** , and only on Google Cloud.

**Note**

On AWS, IAP isn't available: an AWS Application Load Balancer can sign people in, but can't hold them to a list of members, and the gateway can't check what it sends. A release that asks for IAP on an AWS infrastructure is refused.

## Three levels

You can set IAP at three levels. Each is a **whole block** : members, OAuth client and all.

Level| Applies to| Where you set it
---|---|---
Infrastructure| Every path of every L7 domain| The infrastructure's **Settings** → **Load balancer** → **Identity-Aware Proxy**
Domain| Every path of one L7 domain| **Settings** → **Domains** → **Load balancer** on the domain's row → **Identity-Aware Proxy**. Only while the domain is L7.
Service| The paths one service routes on its L7 domains| `network.iap` in the service's `inframan.yaml`, or the service's **Settings** → **Network** → **Sign-in** , which opens a configuration pull request

## Where a setting applies

For each path, the most specific level that sets a block decides, and nothing from the levels above it is read: a service's block wins over its domain's, and a domain's over the infrastructure's.

  * `enabled: false` is a block too. It turns IAP off for that scope, whatever the levels above say.
  * A level that sets nothing leaves the decision to the level above.
  * `/` stands for every path of a domain that no service routes on.



The domain's **Load balancer** panel lists each path with what applies there and the level it comes from, under **What applies to each path**.

## Set it on a service


    services:
      admin:
        port: 8080
        domain: admin.example.com   # an L7 domain
        network:
          iap:
            members:
              - group:engineering@example.com
              - user:alice@example.com
              - domain:example.com


Field| What it is
---|---
`enabled`| `false` turns IAP off for this scope. Leave it out to turn it on.
`members`| Who may reach it, at least one and at most 50: `user:`, `group:`, `domain:` or `serviceAccount:`. A bare e-mail address is read as `user:`.
`oauth_client_id`| A custom OAuth client's ID, ending in `.apps.googleusercontent.com`. Leave it out to use Google's managed client.
`oauth_client_secret`| The **name** of an [infrastructure secret](https://getinframan.online/docs/secure/secrets/) that holds the custom client's secret, never the secret itself. Required with `oauth_client_id`.

Like any `inframan.yaml` setting, an environment can set its own block under `environments.<tag>.service.network.iap`, which replaces the service's whole.

### Google's client or your own

Without `oauth_client_id`, IAP signs people in with Google's managed OAuth client, which admits only accounts of your Google Cloud project's organization. To let in people from outside it, such as a contractor's Gmail address, create an OAuth client in your project, keep its secret as an infrastructure secret, and name both in the block.

## What a release refuses

A release fails, before anything is deployed, when IAP would protect nothing or leave a way around it:

  * A service sets `network.iap` but routes on no L7 domain, so the block would apply nowhere.
  * A service behind IAP on an L7 domain can also be reached without signing in: on an L4 domain, or at its [automatic address](https://getinframan.online/docs/deploy/domains/#automatic-addresses).
  * The block names an OAuth client secret the infrastructure doesn't hold.
  * The infrastructure is on AWS.



The same checks run when you change a domain's type or save a block at the infrastructure or domain level. Only a problem the change would add refuses it.

## When IAP turns on

IAP fails closed. When a release puts a path behind IAP, the ingress gateway refuses every request to that path that doesn't carry IAP's signed header for your project, before the release moves any traffic. Until Google's load balancer has IAP running for the path, which takes a few minutes, those requests are refused, not let through.

Turning IAP off, or changing who's on the list, is likewise served by Google within a few minutes.

## See who signed in

The application load balancer's [request logs](https://getinframan.online/docs/monitor/request-logs/) mark each request IAP answered, such as a sign-in redirect or a refusal.

## With an AI assistant

A connected assistant can read the levels and what applies to each path (`get_edge`, `get_domain_edge`). It can't set the infrastructure's or a domain's block, which are set in the console. A service's block is a change to its `inframan.yaml`, which an assistant can make only for an application of published images, whose manifest it can save.
