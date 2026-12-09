# Load balancers: L4 and L7

Serve a domain through the network load balancer every infrastructure has, or through an application load balancer that can put it behind Google sign-in.

[Read on the web](https://getinframan.online/docs/deploy/load-balancers/)

Every infrastructure has a **network load balancer** (L4). It passes connections straight through to the infrastructure's Istio ingress gateway, and TLS ends at the gateway. Every domain is on it unless you choose otherwise.

You can also turn on an **application load balancer** (L7) for the infrastructure. It sits in front of the same ingress gateway and ends TLS itself. That is what [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/) needs, and its [request logs](https://getinframan.online/docs/monitor/request-logs/) show every request it answers.

Each custom domain is on one of the two. Both send every request to the same gateway, so a domain's routes, paths and traffic splits are the same on either: the type only decides which load balancer carries its hostname.

| Network load balancer (L4)| Application load balancer (L7)
---|---|---
Google Cloud| A regional passthrough load balancer| Google's global external Application Load Balancer, on a global address of its own
AWS| A Network Load Balancer, one address per zone| An internet-facing Application Load Balancer. Its address is a host name.
Where TLS ends| The ingress gateway| The load balancer. Its certificate is the domain's own Let's Encrypt certificate, uploaded to the cloud's certificate store.
Identity-Aware Proxy| No| Yes, on Google Cloud
Request logs| No| Yes, when you turn them on
Cost| Part of every infrastructure| Billed by your cloud while it exists

Only custom domains can be L7. A service's [automatic address](https://getinframan.online/docs/deploy/domains/#automatic-addresses), the reads Inframan makes of your monitoring data and a database's external access stay on the network load balancer.

## Turn on the application load balancer

The application load balancer is off until you turn it on, and it's made with no domain on it.

**Open the gateway's settings**

Open the infrastructure's **Settings** and select **Load balancer**. It's the gateway's own configuration, also on the infrastructure's **Apps** tab under **Gateway**.

[![The infrastructure's Settings with Load balancer boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-1.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-1.webp)The infrastructure's Settings with Load balancer boxed

**Turn it on**

Under **Application load balancer** , turn the switch on and confirm. Google Cloud or AWS makes the load balancer in five to ten minutes.

[![Settings → Load balancer with the application load balancer's switch boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-2.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-2.webp)Settings → Load balancer with the application load balancer's switch boxed

**Wait for it to be ready**

Once it reads **Ready** , its address is shown there and under the infrastructure's **Settings** → **Domains**. On AWS the address is a host name.

[![Settings → Load balancer with the ready status and the application load balancer's address boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-3.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-3.webp)Settings → Load balancer with the ready status and the application load balancer's address boxed

**Note**

An L7 domain needs Certificate Manager on Google Cloud, or ACM on AWS, and Identity-Aware Proxy needs IAP: grants a cloud account set up before November 2026 doesn't have. Such an account reads **needs reconfiguring** and lists them: select **Reconfigure** , run its setup again and verify. See [Connect a cloud account](https://getinframan.online/docs/provision/cloud-accounts/) and the [permissions reference](https://getinframan.online/docs/provision/permissions/).

Turning it off takes it down and releases its address. That's refused while any domain is L7 or moving between the two.

## Add a domain as L7

Once the application load balancer is ready, a new domain can go straight onto it:

  1. Under the infrastructure's **Settings** → **Domains** , add a domain and choose **Application load balancer (L7)** under **Load balancer**.

[![The Domains tab add form for app.example.com with Application load balancer \(L7\) chosen under Load balancer, boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-4.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-4.webp)The Domains tab add form for app.example.com with Application load balancer (L7) chosen under Load balancer, boxed
  2. Point the domain's DNS record at the address the form shows. On Google Cloud that's an **A record**. On AWS it's a **CNAME** to the load balancer's host name, or an alias record at your zone's apex.

[![The add form for an L7 domain with the application load balancer address to point the A record at boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-5.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-5.webp)The add form for an L7 domain with the application load balancer address to point the A record at boxed
  3. Add it. Inframan checks that the record resolves to the application load balancer, issues the domain's certificate through it, and uploads the certificate to Certificate Manager on Google Cloud or ACM on AWS.

[![The add form for app.example.com on the application load balancer with Add domain boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-6.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-6.webp)The add form for app.example.com on the application load balancer with Add domain boxed



The domain turns **active** once a request through the load balancer reaches the gateway. It's never served by the network load balancer, even for a moment.

The certificate's key goes to your cloud's certificate store and nowhere else. cert-manager renews the certificate a month before it expires, and Inframan uploads the new one within 12 hours.

## Move a domain between L4 and L7

A domain that's already serving can move either way without downtime. Both load balancers serve it while it moves, and DNS changes last.

**Start the move**

Under **Settings** → **Domains** , select **Load balancer** on the domain's row, choose the other type and confirm.

[![A domain's load balancer panel, opened from its row on the Domains tab, with Make it L7 boxed](https://getinframan.online/assets/docs/steps/deploy-load-balancers-7.webp)](https://getinframan.online/assets/docs/steps/deploy-load-balancers-7.webp)A domain's load balancer panel, opened from its row on the Domains tab, with Make it L7 boxed

**Wait until both serve it**

Inframan puts the domain on the new load balancer and checks that requests through it reach the same services as through the old one. Until then, leave your DNS record where it is.

**Point the record at the new load balancer**

The panel then says what to point the record at. Change it at your DNS provider.

If you change the record too early, the panel warns you and says where to point it back: until the new load balancer serves the domain, anyone sent there gets an error.

**Let the old load balancer go**

Once the record has resolved to the new load balancer alone for ten minutes, or for its TTL where that's longer, the old load balancer stops serving the domain.

**Finish now** on the panel ends the wait early. The move still waits until every resolver that looked up the old address has had to look again: the record's TTL plus 15 seconds from when it first pointed at the new address. The panel shows **Finishing at** with that time, typically within a minute.

**Warning**

A domain can't move back to L4 while any of its paths is behind Identity-Aware Proxy: the network load balancer would serve those paths without sign-in. Turn IAP off for them first.

The other way, a move to L7 of a domain with a path behind IAP finishes at once when you select **Finish now** : the network load balancer it leaves would otherwise keep serving that path around the sign-in. Anyone whose resolver still holds the old address can't reach the domain until that answer expires.

## What applies to each path

The domain's **Load balancer** panel shows **What applies to each path** : `/`, which covers every path no service sets, and each path a service routes on the domain, with its Identity-Aware Proxy setting and the level that setting comes from. See [Identity-Aware Proxy](https://getinframan.online/docs/secure/identity-aware-proxy/#where-a-setting-applies).

## Limits

  * At most 200 L7 domains an infrastructure on Google Cloud, and 25 on AWS, which is the number of certificates an AWS Application Load Balancer holds by default.
  * Changing a path's Identity-Aware Proxy setting moves it onto another of the load balancer's backends. Google's load balancer takes a few minutes to serve the change everywhere, and until then some requests still see the old setting.
  * A web application firewall, Cloud Armor or AWS WAF, isn't available yet.



## With an AI assistant

A connected assistant can read the load balancers (`get_edge`), a domain's type and what applies to each of its paths (`get_domain_edge`), and the request logs (`get_edge_request_logs`). Turning the application load balancer on or off, moving a domain and finishing a move are done in the console.
