# WINKFOLD V4.0 — Production Hardening & Final Release Readiness

## Scope and source integrity

Parent: V3 `40411944a80b839880bbbfe71df457ad4571a8a4`. Immutable source snapshot: `d9682b8013df6d940f1331424f067d33f25a30b6`. V1–V3 reports and gates are retained, not rewritten. The regression job independently verified all 400 original blob hashes in the pinned baseline. Changes in V4 are intentional maintenance, not newly recovered source. No merge, public deployment, package publication, credential acquisition, live payment, booking or production write performed.

## Implemented changes

- Accessibility: animated text is exposed as natural text rather than a generic span with prohibited aria-label; decorative garden footer is hidden from assistive technology; sponsor badge, code comment and Wall of Fame handle contrast increased. Visual differences in these colors and the opening headline animation are intentional.
- Mobile: diagnosed 392px document width at 390px viewport on the migration article. The actual overflowing descendant was .wf-docs-feature-table; fixed its mobile column layout and wrap rules, rather than clipping the page globally. Earlier grid-only change did not resolve it; failed evidence retained.
- Generator: 16 stamps template body strings differed only by a space versus newline before __CONTOUR__. V4 tracked generated file synchronized to the observed generator output. No original source SVG changed. Two generations have identical SHA-256 inventories, and tracked generated files remain clean through build and tests.
- Performance: headline text is no longer initially opacity-gated; preserve a subtle transform entrance (reduced motion disables it). Removed SSR dependency on public GitHub star fetch; existing client-side fallback remains. Removed original Talvess and Vercel analytics integrations; no independent analytics is enabled.
- Security: HTML routes emit CSP, frame denial, nosniff, referrer policy, permissions policy and (configured HTTPS origin) HSTS. Existing avatar API CSP is preserved. Current compatible CSP uses inline scripts/styles for Next hydration and theme attributes; no production unsafe-eval. It is not a nonce-based strict CSP or proof of deployment edge policy.
- Independent deployment: configurable NEXT_PUBLIC_SITE_URL, default localhost, explicit HTTPS indexing opt-in, otherwise noindex/robots disallow all/empty sitemap. .env.example uses empty independent product IDs and credentials. Shared sponsor repository guard requires a valid independently controlled owner/repo and rejects AdityaKodez/winkfold before checkout/webhook or storage operations. Upstream attribution and public project links retained.
- Runbook: DEPLOYMENT_V4.md. Public launch requires separate authorization, domain and third-party asset rights, actual edge security, payment sandbox and operator approval. No host chosen or deployment executed.

## Verified regression

Tested source commit `85d31f9c6692c74deda941f5e6090f31edeadc48`, [GitHub Actions 49262525767](https://github.com/amediateam/web_design_02/actions/runs/49262525767), all five jobs SUCCESS. Subsequent V4 changes are audit/documentation only, unless separately documented.

| Configuration | HTTP 200 | Axe pages | Axe rule/page instances | Overflow | Page errors | CSP errors | Action errors | Headers | Checkout noindex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Desktop light 1440x900 | 18/18 | 18 | 0 | 0 | 0 | 0 | 0 | 18 | 7 |
| Desktop dark 1440x900 | 18/18 | 18 | 0 | 0 | 0 | 0 | 0 | 18 | 7 |
| Mobile light 390x844 | 18/18 | 18 | 0 | 0 | 0 | 0 | 0 | 18 | 7 |
| Mobile dark 390x844 | 18/18 | 18 | 0 | 0 | 0 | 0 | 0 | 18 | 7 |

- 72/72 local browser page/config cases; 0 axe findings with selected WCAG 2/2.1 A/AA tags, not a full manual accessibility certification. Sampled FAQ, inspector and theme actions pass. Mobile full-page screenshots captured for all 18 routes in both themes. All 28 checkout page/config cases carry noindex.
- 23/23 security/config checks: six protective headers on sampled HTML routes, original analytics absent, independent canonical, fail-closed checkout/webhook without credentials, SVG sandbox/nosniff and escaping, invalid route behavior, robots/sitemap preview behavior, 236/236 local SVG source byte match, original 400 tracked blobs. HSTS tested in local HTTP response with a synthetic configured HTTPS origin, actual TLS deployment remains unverified.
- npm ci/build/typecheck/lint and original npm test all succeeded. Generator repeated and tracked clean: STAMP_DIFF [], GENERATION_REPEAT PASS, TRACKED_GENERATION_CLEAN PASS. SHA manifests in core artifact.
- Earlier initial regression [49262005593](https://github.com/amediateam/web_design_02/actions/runs/49262005593): 0 axe findings but two mobile jobs failed due to 2px overflow; diagnosis [49262384939](https://github.com/amediateam/web_design_02/actions/runs/49262384939) identified the table. Initial invalid workflow YAML (49261915418) corrected; preserve all failed attempts.
- Logs extracted into recovery/v4-regression-results.json, 100 records (72 page records, four browser summaries, 23 individual security checks and summary).

Evidence artifacts:
- Core: https://github.com/amediateam/web_design_02/actions/runs/49262525767/artifacts/16738182960
- Desktop light: https://github.com/amediateam/web_design_02/actions/runs/49262525767/artifacts/16737568756
- Desktop dark: https://github.com/amediateam/web_design_02/actions/runs/49262525767/artifacts/16738877830
- Mobile light: https://github.com/amediateam/web_design_02/actions/runs/49262525767/artifacts/16738523777
- Mobile dark: https://github.com/amediateam/web_design_02/actions/runs/49262525767/artifacts/16738846288

## Performance: measured, not accepted

Comparative Lighthouse 12.8.2 mobile lab profile: [run 49262224991](https://github.com/amediateam/web_design_02/actions/runs/49262224991). Baseline V3 and intermediate V4 (`7cb9749ad0c42b4a855b0edf32071bd8a12dd894`) on separate runners; one measurement per route/version, not statistically controlled field metrics or final commit measurements.

| Page | Baseline LCP ms | V4 LCP ms | Delta | Baseline TBT ms | V4 TBT ms | Baseline Perf | V4 Perf |
|---|---:|---:|---:|---:|---:|---:|---:|
| Home | 3090.54 | 3645.78 | +555.24 | 609.56 | 1425.47 | 77 | 62 |
| Docs | 3634.61 | 3267.63 | -366.98 | 46 | 97.5 | 90 | 91 |
| Library | 3473.8 | 3954.99 | +481.19 | 61.02 | 84.5 | 90 | 86 |

LCP improved on Docs in this sample, but home and library regressed. All V4 sample CLS values 0 (home baseline 0.038). V4 Lighthouse SEO scores 69/69/66 reflect intentionally noindex preview (not independent production SEO verification). Performance gate OPEN. Do not claim optimization success across all pages.

Diagnostic run [49263028062](https://github.com/amediateam/web_design_02/actions/runs/49263028062) identifies LCP text elements (home headline line, Docs/Library summary paragraph); render delay accounts for 86–88% of V4 LCP, not image load. Home has 19 measured long tasks and elevated TBT. Third-party analytics no longer appears. Further performance experiment isolated in recovery/v4-performance-experiment, not merged. It loads Matter.js and physics simulation after first animation frame with bounded idle scheduling and interaction priority. Run [49263336039](https://github.com/amediateam/web_design_02/actions/runs/49263336039) completed SUCCESS, including build, typecheck and lint. Two home lab runs: performance 87/94, LCP 3738.82/2976.33 ms, TBT 159/37 ms, CLS 0/0, no Lighthouse runtime errors. TBT was lower than the single intermediate V4 measurement, but LCP remains variable and the experiment has no browser physics regression acceptance. Retained on separate branch, NOT promoted. [Artifact](https://github.com/amediateam/web_design_02/actions/runs/49263336039/artifacts/16738582279).

Lighthouse artifacts: baseline https://github.com/amediateam/web_design_02/actions/runs/49262224991/artifacts/16739096597 ; intermediate hardened https://github.com/amediateam/web_design_02/actions/runs/49262224991/artifacts/16738451682 .

## Completed raw mobile baseline parity

V3 original full-page mobile job was not completed at V3 snapshot; its missing raw comparison is superseded by the separate successful bounded retry. V4 mobile regression is complete, but original production vs pinned V3 raw full-page comparison is a different gate. Separate bounded retry created; first YAML scalar failure and second callback-arity failure preserved (49262845081 and 49263022598). Corrected run [49263417451](https://github.com/amediateam/web_design_02/actions/runs/49263417451) SUCCESS: 18/18 HTTP 200 pairs and 18/18 full-height screenshot pairs, 6 raw exact, 16/18 within 1% of pixels above 16 RGB levels, 0 recorded exceptions. [Artifact](https://github.com/amediateam/web_design_02/actions/runs/49263417451/artifacts/16739028784). Combined with V3 completed desktop evidence: 90 raw full-page pairs, 76/90 within exploratory threshold, 6 exact (different run snapshots). Normalized mobile comparison was not executed; strict pixel identity remains HOLD. No repeat of completed V3 desktop evidence.

## Release status

- PASS: source baseline integrity; generated source reproducibility; original SDK/E2E and build; measured axe and responsive regressions; V4 sampled header/security/metadata behavior.
- OPEN: LCP/TBT and broader performance, manual accessibility, actual independent HTTPS edge, own domain and indexing approval; branded Safari/iOS/physical devices; normalized mobile parity and exhaustive interaction coverage.
- HOLD: strict original pixel/byte identity, exact deployed upstream revision, complete runtime module enumeration, unavailable source maps, independent rights for sponsor/third-party assets and release authorization.
- NOT TESTED: live payment/webhook signatures and authenticated financial workflows.
- NOT PERFORMED: merge, public deployment or publication.
- Final release authorization: HOLD. V4 is a tested maintenance candidate, not a production release. Further changes must be independently tested and preserve the original recovery baseline.
