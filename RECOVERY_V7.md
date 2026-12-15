# WINKFOLD V7.0 — Architecture, Memory Retention & RC3

## Provenance and scope
Parent V6: 77cd72d6fe9a337d3fd3688d114ab8d28d463a79. Immutable original baseline d9682b8013df6d940f1331424f067d33f25a30b6. V1–V6 reports, 493 historical log records, 66 prior Lighthouse samples, 96,679 trace events, 708 SVG decode and 354 canvas checks retained. V6's 12 heap usage snapshots were counters, not full V8 graph files. No previous rejected candidate replayed. All V7 application experiments run in disposable worktrees; no promotion, deployment, live payments, package publishing or merge.

## Memory experiment
[49456343622](https://github.com/amediateam/web_design_02/actions/runs/49456343622) SUCCESS: three modes (toss, idle, Matter dynamic chunk blocked), three cycles each, identical Home→Docs intervals and GC, 27 counter records and nine V8 graph files. Docs documents 25→46→67 in all modes; nodes in cycle 3: 7652 / 7595 / 7597; listeners 768 / 768 / 767; JS heap 6742364 / 6645852 / 6179764 bytes. Physics field absent in current DOM after navigation. Blocking Matter reproduces growth, so Matter is not a necessary cause. Blocked chunk is an error-path control, not a production configuration.

[49456748691](https://github.com/amediateam/web_design_02/actions/runs/49456748691) and [49457236804](https://github.com/amediateam/web_design_02/actions/runs/49457236804) SUCCESS: all nine graphs analyzed using strong-edge reachability and iterative immediate dominators (20 rounds each), retained self-byte sum (not complete native memory). Detached nodes toss 212/424/636, idle 205/410/615, no-physics 205/414/623. Native picture counts 20/40/60. Representative strong shortest root paths: (GC roots) → (Global handles) → detached div.physics-field → button → picture. Other paths include overlay/nav spans. These paths establish retained subtrees, not the owner of the global handles. Strong graph excludes weak edges; not a full Blink/V8 ephemeron or native allocator analysis.

## Handle-free controls
[49457446854](https://github.com/amediateam/web_design_02/actions/runs/49457446854) first raw SPA attempt failed at coordinate click (2 observations retained); hard-navigation job SUCCESS, 9 counters, 3 graphs. Full-document Docs counters: documents 3/3/3, nodes 4555/4555/4555, listeners 441/442/441. JS heap 4339032/4404364/4421784 bytes.

[49458277719](https://github.com/amediateam/web_design_02/actions/runs/49458277719) SUCCESS: by-value CDP evaluation and same Next Link programmatic click, no locator handles. 9 counter observations, 3 graphs. Docs documents 4/4/4, nodes 4544/4544/4544, listeners 486/486/486. JS heap 5435172/5572200/5629284 bytes; embedder heap 9888024/9911440/9913432. Home docs 50/50/50, nodes 2439/2450/2450, listeners 425/488/488. Strong evidence that original linear DOM counter growth is dependent on test scenario/instrumentation, not a demonstrated app or Matter leak. Exact retaining operation and long-run app leak absence are not yet established. [49458731768](https://github.com/amediateam/web_design_02/actions/runs/49458731768) SUCCESS: identical dominator analysis on all six handle-free graph files, detachedness=2 count 0/0/0 for both raw SPA and hard navigation. The previous 205–212 detached nodes per cycle are not reproduced. The remaining JS heap increase is small and not proof of leakage. Single-operation locator isolation is separate; do not attribute the original growth to a specific API without its result.

## Runtime architecture
[49456608904](https://github.com/amediateam/web_design_02/actions/runs/49456608904) SUCCESS: 18 routes, 19 observed JS chunks and 12 CSS chunks; 8 resources common to all and 11 single-route resources. Uncompressed response body bytes, not transfer sizes: Home 634586 JS/58764 CSS; Docs 980356/297330; Migration 947249/291203; Library 1018904/352804; all six pack pages 961874/352804; Sponsor 504943/67266; seven checkout routes 501065/60716. Library 148 inline avatar instances, 118 unique IDs, 3419 SVG descendant nodes. Pack pages 25/31/37/13/21/21 avatar instances (Doodles/Blocks/Profiles/Bloom/Stamps/Pixels); all hover motion. Shared renderer and six-pack registry are still imported. V6 common avatar stylesheet 234878 UTF-16 units; no safe generic dead-code elimination established. Route-specific JS extraction not implemented: no measured new change, no speculative split of interactive renderer.

[49456637535](https://github.com/amediateam/web_design_02/actions/runs/49456637535) SUCCESS: disposable instrumented Engine.update; mobile 227 steps, 51.5ms sum, max 57 bodies/121 pairs, mean 107.75 pairs; desktop 323 steps, 42.6ms, max 47 bodies/83 pairs, mean 69.62. Different step counts and instrumentation overhead limit comparison; not LCP attribution. No collision behavior modifications.

## Pack-scoped CSS candidate
Only fixed pack and other pack sample IDs passed to existing buildAvatarStylesheet, all three motion modes and interaction rules included, inline style on pack page. Scoped chars by pack: 64461/44043/71233/32932/29013/33277 vs historical common 234878. Not a net transfer saving claim; all built JS/CSS byte totals identical since other routes retain shared assets.

Initial benchmark [49456565775](https://github.com/amediateam/web_design_02/actions/runs/49456565775) failed because nested route output filename lacked directory. Corrected filename run [49456866532](https://github.com/amediateam/web_design_02/actions/runs/49456866532) SUCCESS: five samples each side per six routes, 60 total. Lighthouse 12.8.2, same runner per route, alternating order, synthetic independent origin. Guard: LCP improvement >=max(100ms,5%) or TBT improvement >=max(30ms,10%), bounded regressions, E2E and visual state acceptance.

| Pack | LCP base→candidate ms | TBT base→candidate ms | Performance | eligible |
|---|---|---|---|---|
| Doodles | 3620.6076→3624.0164 | 88→92 | 89→89 | false |
| Blocks | 3061.3146→3475.8658 | 43.5→85 | 94→90 | false |
| Profiles | 3625.1718→3625.9094 | 61→60 | 90→90 | false |
| Bloom | 3619.0592→3467.4786 | 57→57 | 90→91 | false |
| Stamps | 3033.1854→3467.2606 | 25→51 | 94→91 | false |
| Pixels | 3619.5156→3471.592 | 56→57 | 90→91 | false |

All 12 benchmark E2E exit codes zero, build/typecheck/lint/package tests passed on all 12 builds. Median CLS 0 and accessibility 100 in measured cases. Built JS 1358885 bytes/24 chunks, CSS 386817 bytes unchanged. No route meets gain threshold; Blocks and Stamps fail guard. No promotion.

[49456713551](https://github.com/amediateam/web_design_02/actions/runs/49456713551) state gate FAILURE: 18/18 HTTP pairs and avatar ID sequences match, 0/18 raw sampled computed-style arrays equal. [49457134361](https://github.com/amediateam/web_design_02/actions/runs/49457134361) SUCCESS diagnosis: 17/18 cases differ only in generated gradient URL IDs; WebKit Profiles also has sampled animationName/duration/timing differences (reaction vs idle). Time/hover phase not proven equivalent. Do not label as demonstrated semantic regression solely on ID mismatch. Independent visual [49457341057](https://github.com/amediateam/web_design_02/actions/runs/49457341057) SUCCESS: 36/36 functional and 36/36 exact full-page pixel pairs (Chromium 24, Firefox 6, WebKit 6), 12/12 physics interactions; separate from failed state gate. Candidate still rejected on independent measured performance grounds.

## Release status
No app candidate promoted. V7 provides engineering evidence and diagnostic harnesses only. Stable LCP/TBT gains OPEN. Exact deployed source provenance, strict original production identity, independent rights/domain authorization and public release HOLD. Field CWV, live/sandbox payment and physical device testing not performed here. No repeat of V6 catalog/security tests required with unchanged app; benchmark SDK/build checks new. Final RC3 public release HOLD. Preserve failed runs and raw artifacts.
