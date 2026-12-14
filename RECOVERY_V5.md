# WINKFOLD V5 — Performance Optimization & Release Candidate RC1

## Scope and provenance

- V4 parent: eaa15dce27bc0466bc0be187bc9a7257c679f0a3.
- Original immutable 400-blob baseline: d9682b8013df6d940f1331424f067d33f25a30b6. V1–V4 reports/gates preserved.
- RC branch contains audit infrastructure and evidence; app source stays at V4 until a candidate satisfies performance and regression gates. Candidate edits are made only in detached disposable worktrees. No deployment, merge, live payments, or package publication.
- All Lighthouse benchmarks use pinned 12.8.2, same runner/browser within each experiment, same site/env, alternating baseline/candidate order for three samples per side per affected route. Public GitHub host resolution blocked in lab. Separate jobs are not directly comparable. These are lab measurements, not field INP or production Core Web Vitals.
- Predeclared gate: at least 5% and 100ms LCP gain or 10% and 30ms TBT gain; LCP/TBT regressions limited by same tolerances, performance score loss <=3, accessibility loss <=1, CLS <= max(0.1, baseline+0.02), original SDK/E2E and functional/visual regressions. No cherry-picking fastest runs.

## Completed experiment matrix

| Candidate/route | Baseline LCP ms | Candidate LCP ms | Baseline TBT ms | Candidate TBT ms | Perf before/after | Decision |
|---|---:|---:|---:|---:|---|---|
| Physics / | 3039.87 | 2970.98 | 41 | 36 | 93/94 | Insufficient gain |
| SVG /docs | 3273.00 | 3215.78 | 101 | 48.5 | 91/93 | Significant TBT benefit |
| SVG /library | 3954.46 | 3941.60 | 88 | 79 | 86/86 | Insufficient gain |
| CSS /library | 3961.68 | 3951.16 | 81 | 83 | 86/86 | Insufficient gain |

24 completed Lighthouse samples, 3 per side on each listed route/experiment. All median CLS 0. SVG combined candidate increases total built JS from 1,358,885 to 1,362,287 bytes and observed Library route JS from 1,018,904 to 1,049,057 bytes; no material improvement for Library. Physics built JS +808 bytes, 24→25 chunks. CSS visual Firefox height differs by 1px and 1.365444% pixels exceed RGB threshold 16; rejected. Original V4 experiment is not automatically promoted.

Benchmark run [49292340436](https://github.com/amediateam/web_design_02/actions/runs/49292340436): physics and SVG jobs successful, CSS original E2E timeout retained. Corrected CSS retry [49292942725](https://github.com/amediateam/web_design_02/actions/runs/49292942725) both baseline/candidate E2E successful, 6 lab samples. Artifacts:
- Physics https://github.com/amediateam/web_design_02/actions/runs/49292340436/artifacts/16753338806
- SVG https://github.com/amediateam/web_design_02/actions/runs/49292340436/artifacts/16753229152
- CSS https://github.com/amediateam/web_design_02/actions/runs/49292942725/artifacts/16753904545

## Candidate functional/visual acceptance

First workflow [49292729695](https://github.com/amediateam/web_design_02/actions/runs/49292729695) failed to install Playwright 1.51 on ubuntu-latest (26.04). Retry [49293088727](https://github.com/amediateam/web_design_02/actions/runs/49293088727) pins ubuntu-24.04.
- Physics: 3/4 functional, 4/4 visual, 1 exact; 8/8 real mouse toss/grab cases across baseline/candidate in three engines. Firefox baseline and candidate both have broken image findings. Insufficient performance gain independent of that issue. Not promoted.
- SVG: 8/8 functional, 8/8 visual, 4 exact (Library all four configurations); Docs max thresholded difference 0.002916%, no axe violations or exceptions; original SDK/E2E successful. Combined candidate not promoted because Library has no meaningful benefit and adds requested JS. Separate Docs-only candidate created in patch harness, tested as a new experiment including Library guard.
- CSS: 4/4 functional, 3/4 visual, 1 exact; failed Firefox height/pixel gate, no meaningful gain. Not promoted.
- Artifacts: physics 16754216371, SVG 16753299375, CSS 16752104444 on run 49293088727.

## Full control regression before application changes

[49293238349](https://github.com/amediateam/web_design_02/actions/runs/49293238349), same V4 application source on both sides. Six configs × 18 routes:
| Engine | Pairs | Functional | Visual <=1% with equal dimensions | Exact | Physics actions |
|---|---:|---:|---:|---:|---:|
| Chromium desktop/mobile light/dark | 72 | 72 | 72 | 67 | 8/8 |
| Firefox desktop light | 18 | 16 | 15 | 12 | 2/2 |
| WebKit desktop light | 18 | 18 | 18 | 16 | 2/2 |
| Total | 108 | 106 | 105 | 95 | 12/12 |

No app change between these control builds. The 2 functional misses in Firefox are broken-image findings on Home and Sponsor, reproduced on both sides; no HTTP error/pageerror/CSP log in those cases. Three Firefox visual failures due to 2–3px full page height variation, not a demonstrated source regression. [Diagnostic 49293881368](https://github.com/amediateam/web_design_02/actions/runs/49293881368) extracts detailed records.
Targeted retry [49294198005](https://github.com/amediateam/web_design_02/actions/runs/49294198005) native same-origin request stack, bounded image decoding/font settling, strict original thresholds: 5/5 exact visual, 3/5 functional; Home/Sponsor Firefox image findings remain. Do not infer the root cause; browser image delivery/decoding remains OPEN. WebKit engine is not branded Safari or physical device validation. No pixel masking used.
Full artifacts: Chromium 16755800366, Firefox 16754425941, WebKit 16754550707 (run 49293238349).

## Original SDK/E2E and security

First RC core failed waiting for Chrome remote debugging endpoint on ubuntu-24.04. Retry on ubuntu-latest [49294198005](https://github.com/amediateam/web_design_02/actions/runs/49294198005) core job SUCCESS: install/build/TS/lint, original SDK/E2E (Library state, inspector, PNG/ZIP), tracked generation clean, 23/23 V4 security/config checks including baseline 400 blobs, 236 exact local SVGs, no credentials, independent metadata, headers. [Core artifact](https://github.com/amediateam/web_design_02/actions/runs/49294198005/artifacts/16754182249). This is local evidence, not deployed HTTPS edge or live payments.

## Docs-only experiment

[Performance 49294030463](https://github.com/amediateam/web_design_02/actions/runs/49294030463) completed SUCCESS; [visual 49294039257](https://github.com/amediateam/web_design_02/actions/runs/49294039257) completed FAILURE of the strict visual gate. Candidate modifies only noninteractive comparison examples in Docs, using existing static renderer; Library-specific matrix untouched. Both baseline/candidate original E2E passed. 12 additional Lighthouse samples, 3 per side per route. Docs LCP 3780.76→3776.77ms, TBT 59→57ms, performance 89→89; Library LCP 3931.76→3933.11ms, TBT 45→51ms, performance 87→87; CLS 0. Neither route meets improvement threshold. Functional 8/8, visual 7/8, exact 4/8; Firefox Docs height 6826→6829 and 3.522% pixels over threshold. Built JS +3460 bytes. **Not promoted.** Total 36 completed Lighthouse samples (24 initial + 12 narrowed), 24 targeted candidate page pairs (23 functional, 22 visual) and 108 separate full control pairs. Repeated cases are not independent unique routes.

## Release gate status

RC1 engineering branch, **release HOLD**. All four experiments rejected for promotion; only test, audit and documentation infrastructure added. Independent Git-tree comparison: all 444 V4 tracked file blobs unchanged, original baseline ref unchanged. No app source optimization was promoted; successful isolated results must not be presented as production improvements. Preserve original V4 source and all failed evidence. Do not claim full production parity, field performance, WCAG certification, Safari/iOS/real devices, payment sandbox/live or release rights. LCP across all three routes remains OPEN, with median lab LCP >2.5s in tested samples. Source maps and exact deployment provenance remain HOLD. No public deployment.
