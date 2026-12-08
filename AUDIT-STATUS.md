# December 2026 website audit

The five supplied audits cover the live marketing site, product documentation, other domains and product operations. This branch applies the findings that could be checked against the repository, the public site and vendor documentation.

| Audit | Changes in this branch | Remaining work |
| --- | --- | --- |
| Executive summary | The homepage explains BYOC Kubernetes and CI/CD, identifies the design partner, and shows a release investigation. Unsupported automation percentages, approval simulations and headline savings claims were removed. | Customer attribution, performance figures and additional case studies need supporting evidence before publication. |
| Page-by-page audit | The pricing calculator, FAQ, comparison and billing documentation reflect the published monthly rates. The features catalogue distinguishes GKE Spot placement from AWS Karpenter. The setup guide covers automatic addresses. The trust page and troubleshooting chapter link to operational detail. | New IAM policies, SSO, contractual terms, formal compliance evidence and changes to cloud infrastructure require their respective owners. |
| Visual findings | The telemetry diagram renders upright. The chapter drawer and contents use responsive layout at first paint. The mobile booking page exposes all available time slots and includes visible time text in accessible names. | Production Core Web Vitals and a comprehensive accessibility audit need measurements on the published release. |
| Competitor benchmarking | Six comparison pages cover Heroku, Railway, Render, Porter, Northflank and Qovery. Each identifies a documented workflow and gives the reader a staging evaluation. | Published quotes, competitive prices and free-tier changes require separate verification or commercial decisions. |
| SEO and AI discovery | Product headings distinguish deployment, Kubernetes management, observability and cost optimization. The homepage describes the software in structured data. Documentation screenshots link to local assets. Blog pages use recorded publication dates and the builder rejects future dates. | Domain consolidation, external listings and the rest of the editorial keyword roadmap remain open. |

## Production reconciliation

The current GitHub source contains 39 articles. The live feed also lists five articles about Kubernetes right-sizing pull requests, release rollback traffic, investigation agents, managed Kubernetes and Docker post-quantum cryptography. Preserve their source and assets when applying the changes against the current Sites project. Confirm publication history for the live-only articles before changing their dates.

GitHub write access and Sites publishing access are separate. The intended production destination is https://getinframan.online/. The audit's proposed domain migration and new commercial tiers require separate owner decisions.
