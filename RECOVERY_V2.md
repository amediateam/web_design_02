# WINKFOLD — FULL SOURCE RECOVERY V2.0

## Scope and decision

- Cumulative baseline: `d9682b8013df6d940f1331424f067d33f25a30b6`, original upstream `99b0fa781b42671703266e303c7446ec88d5160b` (MIT).
- 400/400 original Git blob SHA values independently rechecked at V2 commit `fd38c9bc933e99344b447e4a2160ed251129b92a`; original GitHub workflow files remain inert at relocated paths. No original application code modified. V1 inventory and original notices preserved.
- Preserve the latest verified upstream source instead of substituting production minified JS or inventing missing credentials.
- Do not treat a matching public build, an HTTP 200, a similarity score, or the absence of an exception as proof of complete semantic parity.

## Historical candidate builds

All four candidates built independently on real GitHub Actions, Node 22. Run [49257060520](https://github.com/amediateam/web_design_02/actions/runs/49257060520).

| Candidate | Exact JS/CSS SHA-256 matches | Total |
|---|---:|---:|
| 99b0fa781b42671703266e303c7446ec88d5160b | 24 | 31 |
| f2b1cf84b1d6a52de8bd37b89d21c0249ec385e7 | 23 | 31 |
| d60bf720c8e7216c46503f5c0e45047fcd68d252 | 21 | 31 |
| 17c34e00b3d9baa5859af20bd15b433a97c8437c | 16 | 31 |

99b0fa7 is the best of these candidates. Exact deployed Git revision is HOLD; public deployment headers do not establish the revision. V1 31 adjacent maps returned HTTP 403; no access-control bypass or repeat of known blocked probes was attempted.

## Seven exact deltas

Evidence: [run 49257670906](https://github.com/amediateam/web_design_02/actions/runs/49257670906), [deltas.json artifact](https://github.com/amediateam/web_design_02/actions/runs/49257670906/artifacts/16736607375). Hunk counts are from the lexical tokenizer and git diff, not AST equivalence.

| Production | Local | Token shingle similarity | Exact delta | Status |
|---|---|---:|---|---|
| 2z41im90ycgqq.css | 04m7e19ljtnbf.css | 99.654% | 2 hunks / 4 removed and 4 added tokens; same size; resource identifiers | EXPLAINED_TOKEN_DELTA |
| 2cmxolmq9hcw4.js | 32s0bj4dsz7vn.js | 99.528% | 3 string substitutions: one JS reference, two snow WebP URLs | EXPLAINED_PATH_DELTA |
| 08amms5idqzb3.js | 0i_ds6ak-alh-.js | 99.963% | 2 hunks, 5 removed and 3 added tokens | HOLD_SEMANTICS |
| 2qp62hdx_a0rs.js | 0foi0yewhxk9-.js | 99.245% | Vercel Observability client configuration embedded vs environment reference | EXPLAINED_CONFIG_DELTA |
| 25z0-i_t7_r_h.css | 017htcpr2ktik.css | 97.944% | 30 hunks, 62 removed and 70 added tokens; same size | PARTIAL_EXPLANATION |
| 11y4q1tl7urwx.js | 06u3fo34cc4ga.js | 99.689% | 4 hunks, 169 removed and 6 added tokens, module differences | HOLD_SEMANTICS |
| 2_jx6edn_gs3q.js | 3894-7txlclxv.js | 100% | 1 JS chunk URL; normalized strings equal | EXPLAINED_PATH_DELTA |

Shingle score is set Jaccard similarity of 4-token sequences with chunk path normalization. It is not percentage of byte or behavioral equivalence. The 24 exact files remain the only exact production chunk SHA matches in this crawl.

## Browser matrix

Real Chromium, production versus locally built Next.js. 18 concrete routes: /, /docs, /docs/boring-avatars-alternative, /library, six pack pages, /sponsor, seven checkout placements. Six configurations: 1440x900, 768x1024, 390x844, each light/dark. Viewport screenshots with reduced motion and animations disabled; not full-page or time-aligned video comparison.

- 108/108 page pairs returned HTTP 200 on both sides.
- 216 individual page screenshots, 108 diff images in artifacts; 92/108 pairs have <=1% pixels with max channel delta >16 (chosen exploratory threshold); strict exact pixel match 0/108.
- 0 uncaught pageerror events across all cases. Not equivalent to no console/network errors.
- Desktop/tablet: 16/18 meet threshold for each theme; mobile: 14/18 for each theme.
- Both 390x844 configurations: /docs/boring-avatars-alternative has 2px horizontal overflow on BOTH sides, an upstream parity finding, not a recovery regression.
- Largest measured >16-level RGB difference: 23.7344%, mobile dark title checkout.
- All body text hashes differ in original matrix; targeted follow-up identifies dynamic text causes, not blanket content equality.
- First browser job failed before running because runner Python 3.14 lacked a compatible Pillow 11.1 wheel and JPEG build dependency. Fixed by pinning Python 3.12 and using runner Chrome; intermediate YAML scalar quoting errors corrected. The real second matrix completed all cases, 4 desktop/tablet jobs succeeded, 2 mobile jobs failed because test tried desktop-only Close dialog button. Original component conditionally hides this button on mobile; audit script now uses Escape where unavailable. Preserve original failed evidence.
- [Browser matrix run](https://github.com/amediateam/web_design_02/actions/runs/49257402121), [all 108 measured case records](recovery/browser-matrix-results.json).

| Configuration | Screenshot/diff/report artifact |
|---|---|
| desktop light | [download](https://github.com/amediateam/web_design_02/actions/runs/49257402121/artifacts/16736591468) |
| desktop dark | [download](https://github.com/amediateam/web_design_02/actions/runs/49257402121/artifacts/16736182005) |
| tablet light | [download](https://github.com/amediateam/web_design_02/actions/runs/49257402121/artifacts/16736413546) |
| tablet dark | [download](https://github.com/amediateam/web_design_02/actions/runs/49257402121/artifacts/16736269336) |
| mobile light | [download](https://github.com/amediateam/web_design_02/actions/runs/49257402121/artifacts/16736113106) |
| mobile dark | [download](https://github.com/amediateam/web_design_02/actions/runs/49257402121/artifacts/16737100731) |

## Runtime and dynamic data

[Runtime details run](https://github.com/amediateam/web_design_02/actions/runs/49257946525), [artifact](https://github.com/amediateam/web_design_02/actions/runs/49257946525/artifacts/16735409674).

- 3/3 loaded font file SHA-256 matches. Computed body and h1 typography and loaded font family sets equal on six targeted routes.
- Both sides: 36 physics objects, stage ready, keyboard toss changes transforms, moving flag observed, six active animations in desktop test. No claim of frame-by-frame equivalence. The earlier canvas probes showed no change in either side and are not physics acceptance evidence.
- Mobile menu opened, client transition to Docs succeeded, theme light->dark changed on both.
- Public production sponsor state: title slot booked; local no sponsor credentials and placeholder/checkout form. Main text differences observed in home/docs/library/sponsor/title checkout; docs also uses host-specific example URL. Global GitHub star count differed 345 vs 346 at snapshot. Targeted migration article main text equal. Dynamic state explains significant visual differences; no live credential acquisition or reproduction of sponsor booking data.
- Browser runtime resource hashes stored in each report.json; exhaustive runtime lazy chunk inventory and interaction coverage remain HOLD.
- Mobile targeted test [run 49258182509](https://github.com/amediateam/web_design_02/actions/runs/49258182509): 8/8 drawer present, 4/4 reduced-motion Escape successful, 0/4 touch drag dismissed; same result both sides. Corrected retry [run 49258589598](https://github.com/amediateam/web_design_02/actions/runs/49258589598) waits 800ms for drawer entrance and verifies actual touch target and pointer sequence. SUCCESS: 8/8 dismissals, 4/4 Escape and 4/4 touch drag, no errors, both themes and both sides; actual Chromium CDP touchscreen events. The initial failure was attributable to test timing/targeting, not a demonstrated application defect. No original application changes were necessary. [Evidence artifact](https://github.com/amediateam/web_design_02/actions/runs/49258589598/artifacts/16736312731).

## API and media

[API/media artifact](https://github.com/amediateam/web_design_02/actions/runs/49257060520/artifacts/16735179408). 17/17 status, MIME and body SHA-256 equal, zero parsing errors. Catalog, fixed season SVG/PNG (64x64), invalid season HTTP 400, Bloom ZIP (16 entries and valid CRC), generated CSS, robots, sitemap, manifest, LLM text files, SVG logo, two WebP assets and two MP3 sounds. SVG/PNG/ZIP conditional requests returned 304 on both; catalog ETag behavior was not fully equivalent (no conditional local result). API test coverage is sampled, not exhaustive. npm ci, build, typecheck, lint, original SDK tests and original E2E pass.

## Acceptance gates

| Gate | State |
|---|---|
| 400 original source blobs | PASS |
| Four candidate builds | PASS |
| Best candidate identification | PASS (bounded candidates) |
| Exact production Git SHA | HOLD |
| 24 exact production assets | PASS |
| All 31 exact production assets | HOLD |
| Public source maps | HOLD (403 V1) |
| 108 route response comparisons | PASS |
| Strict pixel perfect | HOLD |
| Responsive overflow parity | PASS for sampled viewports; shared 2px issue OPEN |
| Font bytes / tested typography | PASS |
| Read-only API/media sample | PASS |
| Runtime physics and theme/menu samples | PASS |
| Sampled mobile drawer gesture and Escape | PASS (8/8 corrected retry) |
| Exhaustive animation/gesture/interaction parity | HOLD |
| Live checkout/webhook/payment/booking | NOT_TESTED |
| Third-party sponsor/portrait rights for independent deployment | HOLD |
| Public deployment and merge | NOT_PERFORMED |

No app changes, no deployment, no live payment, no secrets. Audit branch and artifacts are reproducible. Do not claim 100% production parity. Preserve both successful and failed runs.
