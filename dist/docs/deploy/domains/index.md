# Custom domains

Give a web service a public hostname with a free Let's Encrypt certificate that renews itself, or an automatic HTTPS address with nothing to set up.

[Read on the web](https://getinframan.online/docs/deploy/domains/)

A web service is reachable from the internet only at an address: a **custom domain** you attach, its **automatic address** , or both. Each custom domain gets its own TLS certificate from Let's Encrypt, issued and renewed by Inframan at no cost, and HTTP requests to it are redirected to HTTPS.

**Note**

A web service with neither a domain nor an automatic address is reachable only from inside the cluster. The same goes for an [always-on agent](https://getinframan.online/docs/agents/always-on/#give-it-an-address).

## Add a domain

**Choose a load balancer**

A domain is served by the infrastructure's **network load balancer (L4)** , which every infrastructure has, or by its **application load balancer (L7)** , which you turn on when you need [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/) or [request logs](https://getinframan.online/docs/monitor/request-logs/). Start with L4 if you don't need either: a domain can move to L7 later without downtime. See [Load balancers](https://getinframan.online/docs/deploy/load-balancers/).

[![The Domains tab with the add form open for app.example.com and its Load balancer choice boxed](https://getinframan.online/assets/docs/steps/deploy-domains-1.webp)](https://getinframan.online/assets/docs/steps/deploy-domains-1.webp)The Domains tab with the add form open for app.example.com and its Load balancer choice boxed

**Find the load balancer's address**

Open the infrastructure's **Settings** and select **Domains**. It shows the network load balancer's IP, and the application load balancer's address when it's on. On AWS the network load balancer has one IP per zone, and the application load balancer's address is a host name.

[![The infrastructure's Domains tab with the network load balancer's IP and the application load balancer's IP boxed](https://getinframan.online/assets/docs/steps/deploy-domains-2.webp)](https://getinframan.online/assets/docs/steps/deploy-domains-2.webp)The infrastructure's Domains tab with the network load balancer's IP and the application load balancer's IP boxed

**Create the DNS record**

At your DNS provider, create the record for the domain, such as `api.example.com`:

  * **L4** : an **A record** pointing at the IP. On AWS, one A record per IP.
  * **L7 on Google Cloud** : an **A record** pointing at the application load balancer's IP.
  * **L7 on AWS** : a **CNAME** to the load balancer's host name, or an alias record at your zone's apex.

**Warning**

Turn off any proxying for the record, such as Cloudflare's orange cloud. Inframan checks that the domain resolves straight to the load balancer, and Let's Encrypt has to reach it to issue the certificate.

**Add it in Inframan**

Under **Application Domains** , enter the **Domain** , choose its **Load balancer** , and add it. Inframan checks the DNS record first, and refuses the domain if it doesn't resolve to that load balancer yet. DNS changes can take a few minutes to spread.

[![The add form under Application Domains filled with app.example.com, with the Domain field, the Load balancer choice and Add domain boxed](https://getinframan.online/assets/docs/steps/deploy-domains-4.webp)](https://getinframan.online/assets/docs/steps/deploy-domains-4.webp)The add form under Application Domains filled with app.example.com, with the Domain field, the Load balancer choice and Add domain boxed

**Wait for the certificate**

The domain shows **provisioning** while Let's Encrypt validates it and issues the certificate, then **active**. If it shows **failed** , check the DNS record and retry.

[![The Domains tab listing each custom domain, with the first domain's active status boxed](https://getinframan.online/assets/docs/steps/deploy-domains-5.webp)](https://getinframan.online/assets/docs/steps/deploy-domains-5.webp)The Domains tab listing each custom domain, with the first domain's active status boxed

**Use it in inframan.yaml**


     services:
      api:
        port: 8080
        domain: api.example.com


Deploy, and the service answers on `https://api.example.com`.

## Route paths to different services

Several services can share one domain on different paths:


    services:
      web:
        port: 3000
        domain: example.com
        path_prefix: /
      api:
        port: 8080
        domain: example.com
        path_prefix: /api
        path_rewrite: /


Requests to `example.com/api/orders` reach `api` as `/orders`, and everything else reaches `web`. A prefix matches whole path segments, so `/api` doesn't catch `/api-docs`. The longest prefix that matches wins, so `/api` and `/api/v2` can belong to different services.

## Several domains for one service

`domains` lists every domain a service is served at. An entry is a domain name, which takes the service's own `path_prefix` and `path_rewrite`, or a domain with a path of its own:


    services:
      web:
        port: 3000
        path_prefix: /
        domains:
          - example.com
          - www.example.com
          - domain: partners.example.com
            path_prefix: /shop
            path_rewrite: /


`domain` is the shorthand for a list of one. A service sets one or the other, not both.

## Automatic addresses

A web service can also get an HTTPS address with nothing to set up: no DNS record and no certificate to wait for.


    services:
      web:
        port: 3000
        auto_domain: true


Its address is `https://<service>-<application>.<infrastructure>-<id>.<domain>`, under the domain your Inframan instance gives automatic addresses. The deployment's page links to it beside each service, and the service's **Settings** → **Network** shows it. The console's **Automatic HTTPS address** switch, there, when you deploy a repository and when you add a service, writes `auto_domain` for you through a configuration pull request.

  * It's off unless the service asks for it, so a release never puts an internal service on the internet.
  * A service that sets `network.private: true` never gets one.
  * The address is assigned once and kept. If it's too long or taken, a short hash is added to it.
  * Every automatic address of an infrastructure shares one wildcard certificate. A service gets its address at its first release after that certificate is in place, which on a new infrastructure takes a few minutes.
  * Automatic addresses are always on the network load balancer. A service behind [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/) can't have one, since it would be reachable there without signing in.



### More addresses for one service

An app with several entry points, such as a shop's customers, its partners and its admin, can give each its own address while one service serves them all. List a name for each extra address under `auto_domain_names`:


    services:
      web:
        port: 3000
        auto_domain: true
        auto_domain_names: [partner, admin]


Each name is served at `https://<name>-<application>.<infrastructure>-<id>.<domain>`, under the same wildcard certificate as the service's own address. Your code tells them apart by the `Host` header of each request, and shows the right app for it.

  * Up to five names a service. Each is lower-case letters, digits and hyphens, starts with a letter, and is at most 20 characters.
  * The names take effect only where `auto_domain` is on. An environment's `auto_domain_names` replaces the service's list, and `[]` gives that environment none.
  * Each address is assigned once and kept, like the service's own. If one is taken, a short hash is added to it.
  * `get_service` lists them as `auto_domain_hosts`, by name.



## A domain per environment

Give non-production its own hostname with an [environment override](https://getinframan.online/docs/deploy/inframan-yaml/#environment-overrides):


    services:
      api:
        port: 8080
        domain: api.example.com
        environments:
          nonprod:
            service:
              domain: api.staging.example.com


An environment's `domain` or `domains` replaces the service's whole list.

## Rules

A release fails before anything is deployed when:

  * A domain was never added (`DOMAIN_NOT_FOUND`), or isn't active yet (`DOMAIN_NOT_ACTIVE`).
  * A domain was added to another infrastructure (`DOMAIN_ON_OTHER_INFRASTRUCTURE`). A domain routes only on the infrastructure it was added to.
  * Another service on the infrastructure already routes the same domain and path (`ROUTE_TAKEN`).
  * Grafana, LikeC4 or the database client is served at the domain (`DOMAIN_HELD_BY_APP`). They hold every path of their domain.
  * A path is `/.well-known`, or is or sits under `/.well-known/acme-challenge` or `/.well-known/inframan-route-probe`, where the certificate challenge and Inframan's route checks answer on every domain.



Also:

  * Each domain can be added once.
  * Wildcard domains aren't supported.
  * Domains serve HTTP and HTTPS only.



## Certificates

Inframan requests certificates from Let's Encrypt's production service with the HTTP-01 challenge, through the infrastructure's own load balancer. cert-manager renews each certificate before it expires, with no action from you. An L7 domain's certificate is the same certificate, which Inframan also uploads to your cloud's certificate store for the application load balancer. See [Load balancers](https://getinframan.online/docs/deploy/load-balancers/#add-a-domain-as-l7).

## Remove a domain

Under **Settings** → **Domains** , select the trash icon on the domain's row and type the domain's name to confirm. Its gateway and certificate are removed. A domain that Grafana, LikeC4 or the database client is served at can't be removed until it's moved.

## With an AI assistant

A connected assistant can add a domain, check its status and retry a failed one. It can't delete a domain: that's done from the console.
