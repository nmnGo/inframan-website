# `inframan-site-v2` — Complete Website Architecture, Design & Build Specification

**Version:** v2 (Vorflux 13-Band Placement + Strict Sentry Dark-Plum Design System)  
**Project Root:** `inframan-site-v2/` (isolated from the earlier `inframan-site/` codebase)  
**Local Preview:** `PORT=4319 node server.mjs` → `http://127.0.0.1:4319/` (`inframan-site/` remains separate on `:4318`)  
**Target Domain:** `https://getinframan.online/` (current SSR canonical constant in `site.mjs`: `https://inframancloud.online`)  
**Build Runtime:** Node.js `>=22.13` ESM, `node:sqlite` (`DatabaseSync`), `esbuild` worker bundle (`dist/server/index.js`)

---

## 1. Strategic Positioning & Competitor Integration

This specification bridges `getinframan.online` messaging with live B2B DevOps buyer expectations benchmarked against **Porter**, **Qovery**, and **Northflank**.

### Competitive Positioning Matrix

| Dimension | Legacy `getinframan.online` Gap | Porter (`porter.run`) | Qovery (`qovery.com`) | Northflank (`northflank.com`) | Implementation in `inframan-site-v2` |
|---|---|---|---|---|---|
| **Core Value Prop** | Generic *"Deploy apps in your own cloud"*; MCP buried in card #6 | Heroku-like PaaS on customer AWS/GCP/Azure | Agentic DevOps with policy tokens & audit trails | Full-stack BYOC + microVM sandboxes & GPUs | Lead immediately with **Autonomous BYOC Platform**: single-run EKS/GKE foundation, deterministic remediation, and native Claude/Cursor MCP |
| **Pricing Trust** | `/faq/` quoted per-minute compute rates while `/pricing/` previously gated quotes | Publishes fixed per-vCPU / GB RAM rates + interactive calculator | Publishes tiered pricing + free tier | Publishes Free Sandbox + transparent BYOC node rates | Dedicate **Band 11** to Vorflux-style transparent pricing: `$0.001187/vCPU-min`, `$0.000548/GB-min`, `$52/vCPU/mo + $24/GB/mo` tariff note, BYO cloud credits, `$0` idle staging, and live slider calculator |
| **IAM & Security Anxiety** | Demo-first friction without clear trust architecture upfront | Transparent IAM/quota documentation | SOC 2 / HIPAA badges, CLI quickstart | Clear *"data plane in your VPC"* framing | Highlight **zero stored cloud keys** (customer-created IAM role / GCP service account), **deterministic production runbooks**, and a **non-prod staging wedge** |
| **Hero Conversion** | Off-site *"Ask AI"* prompt box & generic box graphics | Clean product UI + direct CTA | Streaming console deployment proof | Multi-cloud BYOC diagram | Remove off-site `Ask AI` hero widget; use centered hero CTAs + copyable CLI pill + **Band 2** interactive 3-tab product stage |

### SEO & High-Intent Keyword Map
- **Category:** `BYOC DevOps platform`, `Bring Your Own Cloud PaaS`, `Agentic DevOps platform`, `self-hosted Kubernetes PaaS`
- **Infrastructure & Architecture:** `AWS EKS + Karpenter`, `GCP GKE`, `single-tenant VPC`, `zero credential handover`, `immutable revisions`, `zero-downtime rolling deploy`, `Prometheus, Loki, and Tempo`, `scale-to-zero non-prod`, `ephemeral preview environments`, `Helm chart and Dockerfile deployment`
- **Governance & AI:** `MCP server for Claude and Cursor`, `deterministic remediation`, `scoped cloud IAM roles`, `cloud audit logs`, `human-in-the-loop rollout approval`

---

## 2. File & Architecture Inventory

| File | Responsibility |
|---|---|
| `inframan-site-v2/package.json` | Defines `"dev": "node server.mjs"`, `"build": "node build.mjs"`, `"check": "node check.mjs"`, `esbuild ^0.28.2` |
| `inframan-site-v2/server.mjs` | Local HTTP server serving `public/assets/*`, SSR HTML via `handleRequest()`, and local SQLite persistence (`.local/demo-leads.sqlite` using `drizzle/0000_demo_leads.sql`) |
| `inframan-site-v2/build.mjs` | Inlines `public/assets/*` base64 entries into `dist/server/index.js` ESM worker bundle with `.openai/hosting.json` |
| `inframan-site-v2/site.mjs` | Master SSR router (`146` pages), Band 0A top marquee, Band 0B sticky header + `Product` dropdown + mobile drawer, Band 12 footer, SEO/meta (`canonical`, Open Graph, JSON-LD `Organization` + `SoftwareApplication`), `/sitemap.xml`, `/blog/feed.xml`, `/robots.txt`, `/agents.md`, `/llms.txt` |
| `inframan-site-v2/home.mjs` | Renders Bands `1` through `12` of `/` |
| `inframan-site-v2/content.mjs` | Renders platform, features, architecture, security, cloud guides, FAQ, changelog, roadmap, and all blog/doc pages from `legacy-content.json` |
| `inframan-site-v2/funnel.mjs` | Renders `/pricing/` estimator and `/book-a-demo/` qualification form + Cal/Calendly schedule container (`DEMO_CALENDAR_URL`) |
| `inframan-site-v2/leads.mjs` | Validates and persists `POST /api/leads/demo` JSON payloads (`8192` byte max) into `demo_leads` |
| `inframan-site-v2/store.mjs` | Parameterized SQLite `UPSERT` statement and field extractor for `demo_leads` |
| `inframan-site-v2/mime.mjs` | Content-Type mapping for static assets (`.css`, `.js`, `.svg`, `.webp`, `.woff2`, etc.) |
| `inframan-site-v2/public/assets/css/tokens.css` | `@font-face` (`Geist`, `Geist Mono`), L0–L3 surface tokens, border/shadow tokens, semantic tokens, and compatibility mappings for `content.css` & `funnel.css` |
| `inframan-site-v2/public/assets/css/base.css` | Resets, typography scale, Band 0A marquee keyframes, Band 0B sticky header + popover dropdown + mobile drawer, CTA/UI button system, Band 12 footer |
| `inframan-site-v2/public/assets/css/components.css` | Section layouts, Hero starfield dots, Band 2 tabbed stage & triage thread, Band 3–12 components, subpage `.content-hero` compatibility, responsive rules (`<= 960px`, `<= 768px`, `<= 560px`) |
| `inframan-site-v2/public/assets/content.css` | Subpage article, FAQ accordion, callout table, and step-list styles aligned to dark-plum tokens |
| `inframan-site-v2/public/assets/funnel.css` | `/pricing/` rate card, presets, estimator controls, `::picker(select)` custom select, and `/book-a-demo/` form grid aligned to dark-plum tokens |
| `inframan-site-v2/public/assets/site.js` | Client behavior: mobile drawer, Top-Layer dropdown popovers (`@oddbird/popover-polyfill` fallback), Band 1 CLI clipboard copy, Band 2 keyboard/click tabs, mockup toggle buttons, Band 5 scroll-spy sticky nav, Band 7 cadence selector, Band 11 live slider calculator |
| `inframan-site-v2/public/assets/funnel.js` | Client behavior for `/pricing/` and `/book-a-demo/` form submission and calendar mounting |
| `inframan-site-v2/check.mjs` | End-to-end verification suite across all `146` routes, CSS tokens, required homepage sections, redirects (`301`), `404`, `405`, and `/api/leads/demo` DB persistence |

---

## 3. Design System Specification (`tokens.css` & `base.css`)

### Local Webfonts (`public/assets/fonts/`)
- **`Geist` (`400`, `500`, `600 700`):** Loaded from `/assets/fonts/Geist-Regular.woff2`, `Geist-Medium.woff2`, and `Geist-SemiBold.woff2` (`font-display: swap`), preloaded in `<head>` for zero layout shift.
- **`Geist Mono` (`400`, `500 600`):** Loaded from `/assets/fonts/GeistMono-Regular.woff2` and `GeistMono-Medium.woff2`, paired with `font-variant-numeric: tabular-nums` on all pricing figures, metrics, diffs, and logs.

### Typography Hierarchy

| Element / Class | Font Family | Weight | Desktop / Mobile Size | Line Height | Letter Spacing |
|---|---|---|---|---|---|
| `h1` | `--font-sans` (`Geist`) | `600` | `clamp(2.375rem, 4.8vw, 4rem)` (`64px` max / `38px` min) | `1.04` | `-0.035em` |
| `h2` | `--font-sans` | `600` | `clamp(1.875rem, 3.2vw, 2.75rem)` (`44px` max / `30px` min) | `1.10` | `-0.03em` |
| `h3` | `--font-sans` | `550` | `clamp(1.125rem, 1.5vw, 1.375rem)` (`18px–22px`) | `1.25` | `-0.02em` |
| `.hero-lead` / `.section-header p.sub` | `--font-sans` | `400` | `clamp(16px, 1.35vw, 18px)` / `17px` | `1.55` | `-0.01em` |
| Body copy | `--font-sans` | `400` | `15px–16px` / `14px` | `1.55–1.60` | `0` |
| `.btn` / Nav links | `--font-sans` | `500` | `14px` (`btn-header`: `13.5px`) | `1.20` | `-0.005em` |
| `.eyebrow`, `.eyebrow-pill`, `.marquee-group` | `--font-mono` (`Geist Mono`) | `500` | `12px` | `1.35` | `0.05em–0.08em` |
| `.log-well`, `.diff-well`, `.cli-pill`, metrics | `--font-mono` | `400–600` | `11.5px–13px` | `1.35–1.65` | `0` (`tabular-nums`) |

### Strict L0–L3 Dark-Plum Surface Palette

```css
:root {
  /* LEVEL 0: Full-width band backgrounds */
  --bg-canvas-primary: #1F1633;
  --bg-canvas-secondary: #181225;
  --bg-canvas-deep: #150F23;

  /* LEVEL 1-3: Nested container ladder */
  --box-l1-bg: #261C3D;
  --box-l1-hover: #2E234A;
  --box-l2-bg: #1B132B;
  --box-l2-elevated: #362D59;
  --box-l3-bg: #140E22;
  --box-glass-overlay: rgba(38, 28, 61, 0.72);

  /* Hairlines, borders, shadows */
  --border-l1: rgba(255, 255, 255, 0.12);
  --border-l2: rgba(255, 255, 255, 0.08);
  --border-l3: rgba(106, 95, 193, 0.24);
  --border-divider: rgba(255, 255, 255, 0.07);
  --border-focus: #6A5FC1;
  --specular-top: inset 0 1px 0 rgba(255, 255, 255, 0.08);
  --shadow-panel: 0 16px 40px rgba(8, 4, 18, 0.42);

  /* Ink scale */
  --ink-primary: #FFFFFF;
  --ink-body: #CFCFDA;
  --ink-secondary: #A99EC2;
  --ink-muted: #7F739B;

  /* Brand & action colors */
  --cta-primary-bg: #FFFFFF;
  --cta-primary-text: #1F1633;
  --cta-primary-hover: #F2EFFA;
  --accent-blurple: #6A5FC1;
  --accent-blurple-hover: #584DB3;
  --accent-blurple-soft: rgba(106, 95, 193, 0.18);
  --accent-blurple-border: rgba(106, 95, 193, 0.40);
  --accent-hero-pop: #FD44B0;

  /* Mockup-only semantic states */
  --sem-success-ink: #48DECC;
  --sem-success-bg: rgba(72, 222, 204, 0.12);
  --sem-success-border: rgba(72, 222, 204, 0.30);

  --sem-warn-ink: #F4834F;
  --sem-warn-bg: rgba(244, 131, 79, 0.12);
  --sem-warn-border: rgba(244, 131, 79, 0.30);

  --sem-error-ink: #E1567C;
  --sem-error-bg: rgba(225, 86, 124, 0.14);
  --sem-error-border: rgba(225, 86, 124, 0.32);

  --sem-info-ink: #E2ABE0;
  --sem-info-bg: rgba(226, 171, 224, 0.12);
  --sem-info-border: rgba(226, 171, 224, 0.28);
}
```

### Nested Component Discipline
1. **Strict Button Role Separation:**
   - Main Page Primary CTA (`.btn`): `#FFFFFF` fill + `#1F1633` dark-plum ink (`8px` radius, `min-height: 40px`).
   - Main Page Secondary CTA (`.btn.secondary`): `transparent` bg + `1px solid #6A5FC1` border + `#FFFFFF` ink (`hover`: `--accent-blurple-soft`).
   - Mockup Internal Primary CTA (`.ui-btn`): `#6A5FC1` Blurple fill + `#FFFFFF` text (`6px` radius, `6px 12px` padding).
   - Mockup Internal Secondary CTA (`.ui-btn.neutral`): `rgba(255, 255, 255, 0.06)` fill + `1px solid var(--border-l1)`.
   - Toggled Confirmed State (`.ui-btn.confirmed`): `--sem-success-bg` fill + `--sem-success-border` + `#48DECC` text.
2. **Window Chrome Bar (`.window-chrome`):** `min-height: 44px`, `#1B132B` (`L2`) bg, bottom `1px solid var(--border-divider)`, 3 neutral `9px` circular indicators in `rgba(255, 255, 255, 0.16)`, monospace breadcrumb title.
3. **Status Pills (`.ui-pill`):** `4px` radius, `2px 8px` padding, `11px` mono; default lavender pill or semantic `.success` (`#48DECC`), `.warn` (`#F4834F`), `.error` (`#E1567C`).
4. **Spacing & Container Limits:** `.wrap` max-width `1200px`, horizontal gutter `24px`; desktop bands use `112px` vertical padding (`120px` pricing band, `96px` final CTA), collapsing to `64px` below `768px`.

---

## 4. Complete 13-Band Homepage Blueprint

### Band 0A: Top Announcement Infinite Marquee (`site.mjs`)
- **Surface:** `38px` tall, `#150F23` (`--bg-canvas-deep`), `1px solid var(--border-l2)` bottom hairline.
- **Mechanics:** 2× duplicated `.marquee-group` animating smoothly (`@keyframes inframan-marquee { from { transform: translateX(0); } to { transform: translateX(-50%); } }` over `32s linear infinite`), `48px` left/right linear fade masks, pauses on hover, collapses cleanly under `@media (prefers-reduced-motion: reduce)`.
- **Marquee Entries (separated by `6px` `#6A5FC1` glowing dots):**
  1. `Inframan MCP is live — deploy, inspect logs & right-size AWS EKS or GCP GKE from Claude and Cursor.` → **`Read quickstart →`** (`/docs/`)
  2. `Zero credential handover — everything runs inside your own VPC with Prometheus, Loki & Tempo built in.` → **`See architecture →`** (`/platform/`)
  3. `34% lower cloud bills after startup credits ($14,000 → $9,260/mo) with Karpenter & scale-to-zero.` → **`Read case study →`** (`/blog/cloud-cost-after-startup-credits/`)

### Band 0B: Minimal Sticky Header (`site.mjs`)
- **Surface:** `64px` high, sticky `top: 0`, `z-index: 50`, `rgba(31, 22, 51, 0.84)` + `backdrop-filter: blur(16px)`, bottom `1px solid var(--border-divider)`.
- **3-Column Grid (`1fr auto 1fr`):**
  - **Left:** `inframan.` mark (`28×28` `/assets/inframan-mark.webp`) + `600` wordmark.
  - **Center:** `Product` dropdown button (`#nav-menu-product` popover panel on `#261C3D` with 5 items: *Platform Overview* `/platform/`, *Cloud Automation* `/features/`, *MCP & AI Assistants* `/architecture/`, *Observability* `/platform/#observe`, *Security & IAM* `/security/`), `Pricing` (`/pricing/`), `Blog` (`/blog/`), `Docs` (`/docs/`).
  - **Right:** `Book a demo` (`/book-a-demo/`, `.btn.secondary.btn-header`) + `Start on staging` (`/how-to-connect/#staging`, `.btn.btn-header`).
  - **Responsive (`<= 900px`):** Collapses center nav into `.menu-button` opening `#mobile-nav` drawer with `Sign in to console` and dual CTAs; header buttons hide below `560px` to prevent crowding.

### Band 1: Centered Hero Section (`home.mjs`)
- **Surface:** `#1F1633` with top-center `rgba(106, 95, 193, 0.16)` radial glow and two subtle layered radial starfield dot patterns (`44px` and `73px` grids, strictly confined to Band 1). `padding: 96px 0 56px` desktop (`64px 0 40px` at `<= 768px`).
- **Content Stack (`.hero-stack`, centered):**
  - Eyebrow Pill: `AGENT-NATIVE BYOC PAAS · AWS EKS & GCP GKE`
  - H1: `Build <span class="hero-pop">self-driving</span> cloud infrastructure.`
  - Subheadline (`max-width: 640px`): `Provision once inside your own AWS or Google Cloud account—and it runs itself. Automated Kubernetes, CI/CD, observability, and Karpenter cost optimization operated via Git, console, CLI, or Claude MCP.`
  - CTA Row (3 items):
    1. `Start on staging` (`.btn`, solid white -> `/how-to-connect/#staging`)
    2. `Book a walkthrough` (`.btn.secondary`, blurple outline -> `/book-a-demo/`)
    3. `.cli-pill` (`data-copy-cli="curl -fsSL https://inframan.cloud/install.sh | sh"`): `$ curl -fsSL https://inframan.cloud/install.sh | sh` + `Copy` badge (`padding: 8px 14px` so 2-line wrap on `390px` mobile maintains comfortable padding).
  - Micro Trust Line: `Single-tenant BYOC · Zero stored cloud keys · 94% of ops automated by software · Keep your AWS/GCP credits`
  - Hero Customer Proof (Xulux-style compact inline block directly above `.stage-window`, avoiding a sparse full-width logo band): muted label `Trusted by teams at` + borderless monochrome white clickable logo ([Clarity App](https://www.clarityapp.in/), `/assets/clarity-logo.png`, `80×28`).

### Band 2: Interactive Below-Hero Product Stage (`home.mjs`)
- **Surface:** Outer `.stage-window` (`max-width: 1120px`, `#261C3D` `L1`, `12px` radius, `1px solid var(--border-l1)`, `--shadow-panel`).
- **Chrome Tabs (`[data-tabs="hero-stage"]`):**
  1. **`01 · Ops Workflows`:** Header *"Autonomous Cloud Workflows — Runs inside your AWS or GCP VPC with deterministic guardrails."* over 3×2 nested `L2` (`#1B132B`) grid: `Deploy Pipeline` (`Ship`), `Deterministic Triage` (`Pulse`), `Karpenter Cost Optimizer` (`Lean`), `Security & IAM Guard` (`Shield`), `PR Preview Provisioner` (`Preview`), `Custom MCP Workflow` (`Custom`).
  2. **`02 · Scoped Cloud Setup`:** `aws-staging-us-east-1` (`Zero Key Handover` pill) showing 3 `L2` rows (`Step 1 · Cloud Identity`: AWS IAM Role / `Scoped to Staging VPC`, `Step 2 · Connected Surfaces`: GitHub / Slack / MCP green pills, `Step 3 · Operating Boundary`: `Prod Gated` warn pill), plus `[Back]` (`data-stage-nav="0"`) and interactive `[Verify & Provision Staging]` (`data-toggle-state`).
  3. **`03 · Live 2:12 AM Triage`:** Nested `#140E22` (`L3`) Slack/MCP thread (`#infra-oncall · Cluster: prod-eks-us-east-1`) with OOMKilled + commit `#418` log excerpt (`.log-err` / `.log-inf`), interactive `[Approve Rollback]` (`[data-toggle-triage]` updating border & divider highlight) + `[Inspect Loki Logs]`, and resolved confirmation message (`Resolved in 4 min`).

### Band 3: Cloud Stack & Ecosystem Strip
- **Surface:** `#181225`, `padding: 48px 0`, `1px solid var(--border-divider)` top & bottom.
- **Content:** Eyebrow `RUNS NATIVE IN YOUR CLOUD STACK` + 7 monochrome vector items (`AWS EKS`, `Google Cloud GKE`, `Karpenter`, `Prometheus`, `Loki & Tempo`, `Claude MCP`, `GitHub`); customer proof sits in the compact Hero `.hero-customer-proof` block (`Trusted by teams at` -> Clarity App) while early customer count stays selective.

### Band 4: Autonomous Ops 50/50 Split
- **Surface:** `#1F1633`, `padding: 112px 0`, 2-column `.split-50` (`56px` gap).
- **Left (`L1` `#261C3D` MCP Card):** Chrome header (`Claude Code · Inframan MCP Server`, `Scoped Role: staging-deployer`), prompt bubble, green trace output (`inspect_release`, `query_metrics`, `deploy_revision`), result bar + interactive `[Create Prod PR]`.
- **Right:** `AUTONOMOUS OPS`, H2 `An AI DevOps platform with explicit boundaries.`, 4 pillars with `36×36` `#1B132B` icon boxes (*Your cloud, zero stored keys*, *Deterministic remediation*, *One role model for humans & AI*, *94% of routine ops automated by software*), link `Explore cloud automation →` (`/features/`).

### Band 5: Numbered 4-Step Lifecycle (`01 → 04`)
- **Surface:** `#181225`, `padding: 112px 0`.
- **Sticky Navigation Bar (`.lifecycle-nav`):** Full-width shelf (`width: 100%`, `background: rgba(24, 18, 37, 0.97)`, `backdrop-filter: blur(12px)`, `position: sticky; top: 64px; z-index: 25`), preventing text collisions on scroll; `.step-row` uses `scroll-margin-top: 140px` and `IntersectionObserver` highlights active links (`01 Provision`..`04 Optimize`).
- **Steps (`40% / 60%` rows, `80px` vertical spacing):**
  - `01 · PROVISION`: Platform foundation blueprint card (`VPC & Private Nodes`, `Gateway + Automated TLS`, `Karpenter Node Pools`, `Cloud Identity ✓`).
  - `02 · DEPLOY`: `payments-api · rev #420` release stages + interactive `[1-Click Rollback to #419]`.
  - `03 · OBSERVE`: Split `p95 Latency: 38ms` / `Error Rate: 0.02%` metric cards + correlated Loki & Tempo `L3` log excerpt.
  - `04 · OPTIMIZE`: Karpenter node consolidation bar (`6 → 4 nodes`) + `$14,000/mo` vs `$9,260/mo (-34%)` savings visual.

### Band 6: Deep-Dive Release & Infra Reviews
- **Surface:** `#1F1633`, `padding: 112px 0`, 50/50 split.
- **Left:** `RELEASE & INFRA REVIEWS`, H2 `Know which changes need your eyes.`, subhead, left-bordered sub-points (*Config PRs from engineers*, *Diffs proposed via MCP*), link `Review security & access →` (`/security/`).
- **Right (`L1` Card `#261C3D`):** `Infra Review · payments-api #248` (`1 Finding · Medium Risk`), `#1B132B` finding box with `2px solid #F4834F` accent border, `#140E22` diff (`- memory_limit: 256Mi` red / `+ memory_limit: 512Mi` & `+ readiness_probe: /healthz (5s)` teal), interactive `[Apply Patch & Deploy]` & `[Hold Rollout]`.

### Band 7: Scheduled & Event-Triggered Ops
- **Surface:** `#181225`, `padding: 112px 0`, 2-column `.dual-grid`.
- **Left Card:** *Scheduled ops* with `Weekly Cloud Cost & Idle Node Audit` widget and interactive `[data-cadence-group]` pills (`Daily`, `Weekly`, `Monthly`) dynamically updating `#cadence-readout`.
- **Right Card:** *Event-triggered workflows* showing `WHEN TRIGGER FIRES` (`CrashLoopBackOff`) → `THEN EXECUTE BOUNDED CHECK` (`Correlate Loki/Tempo -> Post rollback proposal`).

### Band 8: Platform Capabilities 3×2 Bento Grid
- **Surface:** `#1F1633`, `padding: 112px 0`, 3×2 `.bento-3x2` grid (`gap: 24px`).
- **6 Cards (each `L1` `#261C3D` with `112px` `L2/L3` mini preview):** `Single-Tenant BYOC`, `MCP & CLI Native`, `Built-In Observability`, `Zero Credential Handover`, `Karpenter & Scale-to-Zero`, `Deploy Anything`.

### Band 9: Proven Outcome Case Study
- **Surface:** `#181225`, `padding: 112px 0`, single `.outcome-card` (`#261C3D`, `1.08fr : 0.92fr` split inside).
- **Content:** `PROVEN OUTCOME`, H2 `34% lower cloud bills after graduating from startup credits.`, challenge/result breakdown (`$14,000/mo → $9,260/mo`), explicit quote placeholder slot, `/blog/cloud-cost-after-startup-credits/` link, and visual bar breakdown + `0 DevOps hires needed` / `100% workloads in own VPC` pills.

### Band 10: Multi-Surface Access Showcase
- **Surface:** `#1F1633`, `padding: 112px 0`, centered header + 3 uniform `.surface-card` (`L1`) panels (`MCP AI Assistants`, `Git & Terminal CLI`, `Inframan Web Console`).

### Band 11: Vorflux-Style Transparent Pricing + Mini-Estimator
- **Surface:** `#181225`, `padding: 120px 0`, centered header + 4-column `.pricing-4` grid (`BYO cloud credits`, `$0.001187 / vCPU-min`, `$0.000548 / GB-min`, `$0 when idle`).
- **Interactive Estimator (`.mini-estimator` in `#1B132B` `L2`):**
  - 3 range inputs: `#est-vcpu` (`1–32`, default `2`), `#est-ram` (`1–64`, default `4`), `#est-hours` (`1–24`, default `24`).
  - Calculation in `site.js`: `(0.001187 * 60 * hours * 30 * vCPU) + (0.000548 * 60 * hours * 30 * RAM)`, formatted to 2 decimals with `tabular-nums` (equals `$197.25 / mo` default at `2 vCPU, 4 GB, 24h`, with explicit tariff note clarifying `$52/vCPU/mo + $24/GB RAM/mo` / `$200.00/mo at 730 hrs` and direct cloud billing).

### Band 12: Final CTA Band + 4-Column Footer
- **CTA Band (`#1F1633`, `padding: 96px 0`):** Eyebrow `YOUR NEXT STEP`, H2 `Put your cloud on <span class="hero-pop">autopilot.</span>`, subhead, CTAs (`Start on staging`, `Book a walkthrough`, `Read quickstart →`).
- **Footer (`#150F23`, `padding: 64px 0 40px`):** Brand summary column (`inframan.`, tagline, `mailto:naman@inframan.cloud`) + 3 link columns (`PLATFORM`, `COMPANY`, `RESOURCES`) + copyright bar.

---

## 5. Backend Routes, Lead Capture & Validation (`site.mjs`, `leads.mjs`, `check.mjs`)

- **Routes:** `site.mjs` serves all `146` routes (`/` plus `content.mjs` and `funnel.mjs` routes), `301` trailing-slash normalization (e.g. `/pricing` -> `/pricing/`), `404` HTML fallback, `/sitemap.xml`, `/blog/feed.xml`, `/robots.txt`, `/agents.md`, `/llms.txt`.
- **Preview Caching Rule:** When `PUBLIC_SITE !== 'true'`, `/assets/*` sets `Cache-Control: no-store` so local browser reloads receive live edits immediately; in production (`PUBLIC_SITE === 'true'`), assets cache for `max-age=3600`.
- **Lead API (`POST /api/leads/demo` in `leads.mjs`):**
  - Enforces `POST` (`405`), same-origin `Origin` check (`403`), `application/json` (`415`), max `8192`-byte JSON body (`400`), required `full_name` / valid `work_email` / allowed `cloud` (`aws`, `gcp`, `both`, `evaluating`) + optional `team_size` / `monthly_spend` / `timezone` (`422`), `saveLead` SQLite `UPSERT` (`201` `{ id }`, `503` if store missing).

---

## 6. Verification & Pre-Launch Gate

### Verified Checkpoints
1. **Build & Assertions (`npm run check && npm run build`):** Passed all `146` routes, CSS tokens, homepage section markers, font files, HTTP status codes (`200`, `301`, `404`, `405`), and lead DB validation/writes (`201`, `422`, `403`, `503`).
2. **Browser Audit (`http://127.0.0.1:4319/`):** Verified desktop (`1440×900`) and mobile (`390×844`) across `/`, `/pricing/`, and `/book-a-demo/` with `0` console errors, `0` failed requests, `0` horizontal overflow, working tabs/toggles/sliders, and opaque Band 5 sticky bar fix.

### Required Sign-Off Before Setting `PUBLIC_SITE=true`
Per project governance rules ([00_start_here.md](file:///Users/execute1/Downloads/Inframan_GPT_Project_Knowledge_Pack_FINAL/00_start_here.md), [04_pricing_and_pilots.md](file:///Users/execute1/Downloads/Inframan_GPT_Project_Knowledge_Pack_FINAL/04_pricing_and_pilots.md), [05_traction_and_outcomes.md](file:///Users/execute1/Downloads/Inframan_GPT_Project_Knowledge_Pack_FINAL/05_traction_and_outcomes.md)), confirm before live release:
- **Proof & Case Study Clearances:** Founder confirmed `"94% of ops automated by software"` (nothing executed by AI agents), approved `"$14,000/mo → $9,260/mo (34% savings)"`, and approved featuring Clarity App (`https://www.clarityapp.in/`) logo in the Xulux-style hero proof strip; Band 9 displays grounded Clarity pilot outcomes (`6 production microservices`, `~5 min deploys`, `2–3 min MTTR`) while awaiting an attributed customer quote.
- **Live Endpoints & Contact Info:** `https://inframan.cloud/install.sh` confirmed active by founder; remaining items: unify contact address (`naman@inframan.cloud` vs `naman@inframancloud.online` in `funnel.mjs`/`content.mjs`) and canonical origin (`getinframan.online` vs `inframancloud.online` in `site.mjs`), and configure `DEMO_CALENDAR_URL` for `/book-a-demo/`.
