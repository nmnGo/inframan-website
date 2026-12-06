# Inframan keyword and content map

Updated 19 November 2026. This is a search-intent plan, not a search-volume or ranking report. No paid keyword dataset or verified Search Console query data was available. Priorities reflect product fit, public search results, and the needs of engineering leaders.

## Priority pages

| Canonical path | Primary topic | Supporting terms | Visitor intent |
| --- | --- | --- | --- |
| `/` | managed cloud and cloud automation | cloud operations platform, engineering teams | Understand the product and find the right workflow |
| `/managed-cloud/` | managed cloud operations | managed cloud platform, cloud infrastructure management | Evaluate scope, ownership, and support |
| `/cloud-automation/` | cloud automation platform | infrastructure automation, DevOps automation | Evaluate repeatable provisioning and operations |
| `/platform/` | BYOC cloud platform | bring your own cloud, application platform | Understand deployment model and account ownership |
| `/for-engineering-leaders/` | cloud platform for engineering leaders | CTO cloud operations, engineering productivity | Evaluate team fit and operating outcomes |
| `/google-cloud/` | Google Cloud automation | GCP deployment, GKE application platform | Evaluate a Google Cloud rollout |
| `/aws/` | AWS deployment automation | EKS application platform, AWS cloud automation | Evaluate an AWS rollout |
| `/application-deployment/` | application deployment automation | Git-based deployment, GitHub deployment workflow | Understand the release path |
| `/kubernetes-management/` | Kubernetes management | Kubernetes for growing teams, managed Kubernetes platform | Understand the platform work around a cluster |
| `/observability/` | cloud observability | application metrics and logs, deployment monitoring | Evaluate the investigation workflow |
| `/cloud-cost-optimization/` | cloud cost optimization | Kubernetes rightsizing, application scaling, scale to zero | Evaluate cost drivers with reliability constraints |
| `/ai-devops/` | AI DevOps workflows | MCP cloud automation, Claude DevOps, Cursor cloud deployment | Understand supported assistant tools and approvals |
| `/security/` | BYOC security and access | cloud permissions, account boundary | Review access and shared responsibilities |
| `/pricing/` | Inframan pricing | metered vCPU and RAM, BYOC platform fee | Estimate your monthly platform fee |
| `/how-to-connect/` | Inframan deployment quickstart | connect cloud account, GitHub deployment setup | Complete setup |
| `/about/` | Inframan company | Inframan founders | Understand the publisher and contact the team |
| `/book-a-demo/` | book an Inframan demo | Inframan walkthrough | Choose a preferred meeting time |
| `/roadmap/` | Inframan product roadmap | Kubernetes platform roadmap, deployment features | Review in-development and planned features |
| `/changelog/` | Inframan changelog | shipped platform capabilities, BYOC releases | Review live capabilities across AWS and GCP |
| `/privacy/` | Inframan privacy policy | BYOC data residency, control plane storage | Verify where workloads, secrets, and logs live |
| `/terms/` | Inframan terms of service | BYOC operational boundary, liability scope | Review shared cloud responsibilities and terms |
| `/blog/` | cloud automation engineering guides | BYOC guides, Kubernetes operations blog | Find educational content |

## Editorial cluster

| Article path under `/blog/` | Main informational query | Related commercial destination |
| --- | --- | --- |
| `bring-your-own-cloud-explained/` | what is bring your own cloud | `/platform/` |
| `managed-cloud-vs-managed-services/` | managed cloud vs managed services | `/managed-cloud/` |
| `cloud-automation-checklist/` | cloud automation checklist | `/cloud-automation/` |
| `gcp-deployment-checklist/` | GCP deployment checklist | `/application-deployment/` and `/google-cloud/` |
| `kubernetes-without-a-platform-team/` | Kubernetes without a platform team | `/kubernetes-management/` |
| `kubernetes-cost-optimization/` | Kubernetes cost optimization | `/cloud-cost-optimization/` |
| `nginx2root-patch-restart-verify/` | NGINX2Root patching, NGINX reload vs restart, running-process verification | `/security/` and `/cloud-automation/` |

Each article has a distinct decision to help the reader make, an indexable HTML page, an author/publisher link, a real publication date, a table of contents, related guides, and relevant product links. BlogPosting schema describes the visible article without fabricated reviews or individual author credentials. The listing includes category/search controls and an RSS feed; filter query parameters canonicalize to the blog listing.

## Research and positioning

Reviewed Qovery's homepage and blog for topic organization and search intent, not as copy to reproduce:

- https://www.qovery.com/
- https://www.qovery.com/blog
- https://www.qovery.com/blog/best-deployment-automation-tools-google-cloud

Useful patterns were distinct product capabilities, reader-role solutions, and guides that connect to product pages. Inframan content is original and describes Inframan's own documented scope. Qovery's customer numbers, certifications, supported features, pricing, and results are not Inframan claims.

Public search results for BYOC, GCP deployment, and cloud automation support a topic split between ownership, provisioning, release delivery, and operations. “Managed cloud” is broad and can imply a people-based MSP contract, so the landing page explains the software operating model. “GCP deployment” can refer to several tool layers, so the page and article explicitly describe application delivery rather than claiming to replace every infrastructure tool.

Product references are hosted canonically under `https://getinframan.online/docs/`, covering Google Cloud and AWS account connection, EKS/GKE foundation, and assistant permissions:

- https://getinframan.online/docs/
- https://getinframan.online/llms.txt
- https://getinframan.online/docs/get-started/how-it-works/
- https://getinframan.online/docs/provision/cloud-accounts/
- https://getinframan.online/docs/provision/landing-zone/
- https://getinframan.online/docs/get-started/ai-assistants/

Technical article references use Kubernetes, Google Cloud, and OpenTelemetry documentation. Source-specific statements are limited and linked from the relevant article. General evaluation checklists are original editorial guidance, not claimed customer outcomes.

Google's people-first content guidance informed the scope: answer a useful question, provide clear sourcing, avoid invented evidence, and do not create pages only to repeat keywords. https://developers.google.com/search/docs/fundamentals/creating-helpful-content

## Measurement and remaining account work

After Search Console ownership is verified, submit `https://getinframan.online/sitemap.xml` and monitor indexing, queries, impressions, clicks, and qualified inquiries. Search-volume estimates, competitor rankings, and traffic growth are not independently established by this work.

The `www` DNS/redirect configuration still needs the DNS provider connection; site source cannot repair DNS. All marketing copy, documentation chapters (`/docs/`), and JSON-LD identity metadata standardize canonically on `https://getinframan.online/`.

## Maintain

Edit `content/pages.json` or `content/articles.json`, then run:

```sh
python3 scripts/build-content.py
python3 scripts/seo.py --write
python3 scripts/check-links.py
```

Keep existing article publication dates accurate. Do not change them simply to imply freshness. Add actual reviews or measured case studies only when the team can support them publicly.
