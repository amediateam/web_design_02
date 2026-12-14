# WINKFOLD FULL SOURCE RECOVERY V3.0 — Final Production Acceptance

## Baseline and scope

- V2 parent: d5ae09a07b78417ff09e25a910067265fc90d0fe. Original upstream: 99b0fa781b42671703266e303c7446ec88d5160b (MIT).
- All V1/V2 reports, audit scripts and evidence retained. 400/400 original tracked Git blobs independently matched; no original application code committed changes. The upstream GitHub publishing workflows remain inert.
- V2 evidence retained: four candidate builds, 24/31 exact JS/CSS assets, 108 viewport pairs, 17 API/media samples, 3 exact fonts, 8 mobile drawer checks.
- Production requests are bounded public GET/HEAD only. Local negative POST checks do not use credentials. No live payment, deployment, booking mutation, secrets or production write. Synthetic sponsor fixtures exist only in disposable runners.
- Final production identity, exhaustive interaction coverage and independent deployment authorization are not implied by passing samples.

## Complete avatar and extended API checks — PASS

Run: https://github.com/amediateam/web_design_02/actions/runs/49259285493
Artifact: https://github.com/amediateam/web_design_02/actions/runs/49259285493/artifacts/16736034661

- Catalog 118 unique IDs; source XML valid 236/236; both production and local static/animated SVG valid and HTTP 200 in 236/236; exact SHA-256 236/236.
- All 118 avatars rendered as winter PNG 64x64; correct dimensions/status and exact SHA-256 118/118.
- 30/30 extended API contract cases and exact body matches: shapes, four seasons, tonal palette, six pack ZIPs, size boundaries, invalid season, escaped title, download and auto-season. 28 successful conditional 304 pairs. Two 400 cases are excluded from conditional checks.
- V2 samples remain separate; this is not an exhaustive test of all combinatorial API options or all animation frames.

## Runtime and semantic attribution

Run: https://github.com/amediateam/web_design_02/actions/runs/49259615833
Artifact: https://github.com/amediateam/web_design_02/actions/runs/49259615833/artifacts/16736218594
Followup: https://github.com/amediateam/web_design_02/actions/runs/49260012141
Artifact: https://github.com/amediateam/web_design_02/actions/runs/49260012141/artifacts/16737403870

- Static public reference crawl: 18 paths, 39 visited URLs, queue exhausted, 21 production JS, 24 local JS files, 157 extracted production module IDs, 156 local IDs, 151 exact factory IDs, 1 missing ID and 5 changed factory occurrences, zero parse errors. This parser is bounded to supported Turbopack registrations; targeted scan also identified the injected toolbar factory 62826, not a claim that the general inventory exhausts all module formats.
- 43369 in 08amms5idqzb3.js: deployment ID / asset token functions. Production getAssetToken returns undefined, local returns false; query functions return empty string, production additionally calls its no-op getter. Installed Next.js source exports same functions and imports them in image and route loaders. Framework-level difference, not a demonstrated app regression.
- 83793 in 11y4q1tl7urwx.js: Vercel toolbar wrapper requiring 62826. Targeted factory scan shows 62826 conditionally injects Vercel feedback script when explicit toolbar cookie is present; local has no corresponding injected factory. Do not recreate third-party observability or deployment-specific settings.
- V2 path/hash/config differences remain explained or partially explained as recorded in RECOVERY_V2.md. Exact deployed Git SHA still HOLD. No source-map retry of previously forbidden resources.
- Runtime asset requests on completed browser configs: 21 production JS, 20 local JS, 12 CSS on each side. Full inventory of observed requests retained; unvisited interactions, dynamically computed paths and unrecognized factory registrations remain outside exhaustive coverage.

## Dynamic-state fixtures — PASS (sample)

Same followup run. Open fixture: 6/6; booked synthetic fixture: 6/6.
Artifacts: https://github.com/amediateam/web_design_02/actions/runs/49260012141/artifacts/16737154682 and https://github.com/amediateam/web_design_02/actions/runs/49260012141/artifacts/16737388854.
Both local sponsor display/checkout states are exercised with a disposable source override; no production account data is copied and no checkout submission occurs. This establishes local conditional-state behavior, not same-state server-side pixel identity. Browser normalization collapses known variable sponsor slots, hides star text, and normalizes sample API origins on 16 paths; sponsor and title checkout excluded from normalization due to structurally different dynamic states.

## Full page cross-browser evidence (snapshot)

Run: https://github.com/amediateam/web_design_02/actions/runs/49259505385

Full height screenshots after bounded below-fold scrolling, reduced motion, disabled screenshot animations; exact pixel or percentage of pixels with max RGB-channel delta >16. Mismatched heights padded in magenta before comparison. 1% threshold is exploratory, not WCAG or pixel-perfect acceptance. No masking of raw captures. Four completed configurations at time of this report:

| Engine/config | HTTP 200 pairs | Raw <=1% | Normalized <=1% | Normalized exact |
|---|---:|---:|---:|---:|
| Chromium desktop light | 18/18 | 16/18 | 16/16 | 0/16 |
| Chromium desktop dark | 18/18 | 16/18 | 16/16 | 15/16 |
| Firefox desktop light | 18/18 | 13/18 | 14/16 | 7/16 |
| WebKit desktop light | 18/18 | 15/18 | 16/16 | 13/16 |
| Chromium mobile light | RUNNING at snapshot | — | — | — |

Totals for completed configurations: 72/72 HTTP 200, raw 60/72 within threshold, zero raw exact; normalized 62/64 within threshold, 35/64 exact. Zero uncaught pageerror and zero recorded interaction exceptions. WebKit engine is not a test of branded Safari on macOS/iOS; real device acceptance remains open.
Artifacts: Chromium light https://github.com/amediateam/web_design_02/actions/runs/49259505385/artifacts/16736599240 ; Chromium dark https://github.com/amediateam/web_design_02/actions/runs/49259505385/artifacts/16735589749 ; Firefox https://github.com/amediateam/web_design_02/actions/runs/49259505385/artifacts/16737807259 ; WebKit https://github.com/amediateam/web_design_02/actions/runs/49259505385/artifacts/16737112934 .
Aggregation run https://github.com/amediateam/web_design_02/actions/runs/49260295752 returned failure because mobile artifact was not yet present; valid four-config aggregate retained: https://github.com/amediateam/web_design_02/actions/runs/49260295752/artifacts/16737777965 .

## Lighthouse — completed

Run https://github.com/amediateam/web_design_02/actions/runs/49259730064 ; Lighthouse artifact https://github.com/amediateam/web_design_02/actions/runs/49259730064/artifacts/16739175013 .
Four local lab measurements; not production field data, not comparative production speed or guarantee of performance.

| Route | Performance | Accessibility | Best practices | SEO | FCP ms | LCP ms | TBT ms | CLS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 85 | 91 | 93 | 100 | 907.37 | 4092.83 | 25 | 0 |
| /docs | 90 | 89 | 96 | 100 | 1513.90 | 3627.80 | 52 | 0 |
| /library | 90 | 90 | 96 | 100 | 1812.58 | 3475.16 | 55.86 | 0 |
| /sponsor | 98 | 96 | 96 | 100 | 1068.46 | 2361.93 | 50 | 0 |

No Lighthouse runtime errors. LCP improvement is open for first three pages.

## Accessibility and SEO

- Axe (Chromium desktop light, WCAG 2 A/AA and 2.1 A/AA tags): 18 routes, 19 serious rule/page instances, all 18 routes affected. Two unique rules: color-contrast (10 instances) and aria-prohibited-attr (9). Not 19 distinct root causes. Examples: sponsor placeholder/handle text, code comments, generic span aria-label and footer ARIA attributes. See aggregate artifact with selectors. Do not claim WCAG conformance.
- 18/18 title, description, exactly one h1, lang=en, zero broken loaded images. 11/11 public pages canonical and parseable JSON-LD. Seven checkout pages intentionally noindex by original source, no canonical/JSON-LD; runtime robots value not independently asserted in this V3 test. Canonical host points at original domain, must change for independent deployment.
- V2 robots and sitemap exact, no repeat beyond metadata inspection.

## Security — partial acceptance

Run https://github.com/amediateam/web_design_02/actions/runs/49259730064 ; evidence https://github.com/amediateam/web_design_02/actions/runs/49259730064/artifacts/16735639632 .
- npm audit metadata: zero vulnerabilities (including zero high/critical) at time of scan, not a guarantee of future security.
- 8/8 local negative/defensive checks: checkout and webhook without credentials return 503; invalid logo name, unknown pack and placement 404; invalid season 400; SVG CSP sandbox and nosniff; SVG title escaping. No live signatures or authenticated flow tested.
- Four local HTML routes lack CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, HSTS in sampled headers. Local HTTP environment does not establish edge HTTPS policy. Production deployment header hardening/verification remains open.
- The security job failed its post-build blob check (399/400 working-tree matches). Followup independently proves 400/400 tracked Git blobs before build and identifies generated packages/avatars/src/generated/stamps.ts as the sole modified working-tree file after prepare-art. This is build-generated drift, not a committed source loss. Exact generated difference/root cause and reproducibility gate OPEN. No fix committed to original generated source.

## Final gates and remediation

| Gate | State |
|---|---|
| Original source tracked integrity | PASS 400/400 |
| Generated output reproducibility | OPEN: stamps.ts drift |
| All 236 SVG and 118 winter PNG | PASS exact |
| Extended read-only API sample | PASS 30/30 |
| Historical source candidates | PASS V2 bounded |
| Two targeted JS deltas attribution | PASS framework/platform origin; full semantic identity HOLD |
| Exact production Git revision | HOLD |
| Exact all public JS/CSS | HOLD |
| Observed runtime inventory | PASS bounded; exhaustive HOLD |
| Synthetic open/booked states | PASS 12/12 |
| Full page desktop cross-browser | PASS sampled response/interaction; pixel exact HOLD |
| Full page mobile | RUNNING / NOT ACCEPTED at snapshot |
| Lighthouse measurements | PASS execution; performance improvement OPEN |
| Accessibility | OPEN 19 serious rule/page instances |
| SEO metadata sample | PASS; independent canonical and checkout runtime robots verification OPEN |
| Dependency audit | PASS snapshot |
| Local fail-closed checks | PASS 8/8 |
| Security hardening | OPEN |
| Source Maps | HOLD HTTP 403 from V1 |
| Live payment, webhook signature/integration | NOT TESTED |
| Independent rights for sponsor branding/portraits and publication | HOLD |
| Public deployment / merge | NOT PERFORMED |

Prioritized next engineering actions (do not change the pinned recovery baseline):
1. P0 before independent public deployment: configure own canonical/domain and approved assets; review payment configuration and test only in isolated sandbox; define and test CSP/frame/referrer/permissions/nosniff/HSTS at actual deployment edge; verify secrets are not bundled.
2. P1: repair shared contrast and ARIA patterns with axe reruns, fix mobile 2px overflow inherited from original, investigate generated stamps drift and pin reproducible preparation.
3. P1: optimize LCP on home/docs/library with traces, repeat Lighthouse measurements and monitor field metrics after authorized deployment.
4. P2: targeted same-state visual comparisons without DOM masking, real Safari/iOS and touch device testing, exhaustive interaction and runtime module coverage as needed. Exact deployed Git revision requires deployment provenance; do not infer it from high similarity.
5. Preserve original source, avoid replicating Vercel toolbar or private sponsor data, do not close any gate solely because a workflow ran.

Overall: recovered source and sampled public application behavior accepted; strict final production and independent public release approval remain HOLD. No application code rewrite or production deployment performed.
