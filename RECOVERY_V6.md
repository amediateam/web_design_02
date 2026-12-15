# WINKFOLD V6.0 — Deep Runtime Optimization & RC2

## Provenance
Parent V5: a4eb815a72a597cfd0965ca8da45984d46476975; original baseline: d9682b8013df6d940f1331424f067d33f25a30b6. Read V1–V5 reports and V5 gates; counted 36 Lighthouse sample records and 275 historical evidence records. Verified all 454 V5 tracked blobs unchanged at 234b97b19952f111f2f77dac89d86a41fa149104; original baseline ref unchanged. No previously rejected V5 optimization replayed. No public deployment, financial operations or package publication.

## Root cause: Firefox SVG false positive
V5 classified complete images with naturalWidth=0 as broken. Original viewBox-only SVGs lack explicit intrinsic width and height. V6 actual decode succeeds in Firefox for original winking and sponsor logo SVGs, with and without version query; six controlled variants per engine (plain, nosniff, CSP, gzip, logo, combined policy) succeed. Chromium and WebKit report nonzero dimensions for these fixtures. Dimension-only synthetic control demonstrates Firefox reports 0x0 intrinsic but actual box is 100x80 and a canvas center pixel is [255,0,0,255]. Adding width/height changes intrinsic size to 100x80, not the rendered pixel. Three engines, six control cases all decoded and drew expected pixel. Thus prior naturalWidth-only predicate is a false positive for these SVGs, not proven decode failure. No need to change art bytes or loosen CSP. New V6 harness tests decode promises, records zero-intrinsic observations separately, and preserves visual and functional checks. Changed dynamic image URLs during decode are not counted as stable failures, and full catalog decode control is separate.

- Root cause run 49446804732; intrinsic control 49447055320.
- Targeted Firefox regression 49447220853 SUCCESS: Home and Sponsor 2/2 functional, 2/2 visual, 2 exact; 2/2 real pointer physics tests. Historical V5 other route evidence retained, not relabeled as new tests. V5 initial 106/108 functional and 105/108 visual, with earlier V5 5/5 exact targeted visual retry. V6 corrects the remaining two naturalWidth false positives in the bounded scenario. No claim of exhaustive browser/device parity.
- Catalog decode and pixel sweep 49447543140 SUCCESS: all 236 SVG editions decoded in each of Firefox, Chromium and WebKit (708/708). All 118 still SVGs rendered nontransparent pixels on 64x64 Canvas in each engine (354/354). Firefox reported zero intrinsic width on 184/236 despite successful decode. Six negative controls (malformed SVG, missing URL across three engines) all rejected. Catalog art unchanged.

## Production runtime profiles
Run 49446872851 SUCCESS, Chromium mobile viewport 390x844, normal motion, cache disabled, production app. Raw trace events 59,377 home + 17,116 docs + 20,186 library = 96,679. Separate analysis of renderer main-thread union durations from existing artifacts (49447482966 SUCCESS). Timing categories overlap; do not sum them into wall time or attribute them directly to LCP.

| Route | DOM | SVG | SVG descendants | SVG paths | Main RunTask ms | Style ms | Layout ms | Paint ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| / | 460 | 17 | 62 | 33 | 1537.044 | 310.916 | 198.921 | 95.154 |
| /docs | 2630 | 148 | 1212 | 391 | 739.576 | 308.639 | 93.446 | 33.938 |
| /library | 4913 | 191 | 3419 | 976 | 444.023 | 102.471 | 39.416 | 15.317 |

Profiled startup JavaScript covered/observed UTF-16 source units: Home 277705/653269, Docs 689751/1026160, Library 664808/1034168. Coverage is not transfer size and absence of execution in this scenario is not dead-code proof. No removal from minified bundles.

CSS corrected denominator run 49447262201 SUCCESS: CSS.getStyleSheetText UTF-16 length + union of used ranges, startup then sampled scroll/theme/FAQ/inspector/shape actions. Home 25543→30397/58764; Docs 37333→41147/297330; Library 42806→63441/352804. Initial CSS tracking returned matched-rule records only, not valid total rule denominator; corrected analysis retained. Shared avatar CSS chunk 234878 source units, startup matched 8574 on both Docs and Library. Source inspection confirms it includes shared rules, generated keyframes, interaction CSS and six packs; deleting unmatched rules could break other state combinations. Candidate CSS split/critical loading requires state coverage and exact styles; no speculative application edit.

## React hydration and update profiling
Run 49446950913 SUCCESS: temporary Next build --profile with root client Profiler; no instrumentation committed to application source. React actualDuration on mount: 24.0/44.2/50.2 ms Home/Docs/Library. Update commits: 6/3/7. Total actualDuration 33.6/47.2/73.3 ms. These measure profiled client-tree render work; not full hydration wall time or production Lighthouse metrics. Raw commits stored in artifact. SVG descendants are 69.6% of Library DOM, but neither high DOM count nor sampled coverage alone justifies removing interactive avatars.

## Physics CPU and memory
Home startup Matter.js _overlapAxes self time 41.12ms; interaction sample 57.84ms, update 25.35ms, GC 40.62ms. Five tosses, 52 field pieces at snapshot. Post-GC JS heap 4,963,048→6,294,860 bytes. Single growth observation does not establish a leak; cached resources, spawned bodies and animation state may account for it. Repeated memory cycles 49447702879 SUCCESS: three cycles of five tosses, 12 post-GC snapshots. At settled Home, JS heap 4,732,448 / 6,348,928 / 6,410,384 bytes, documents 50/71/92, nodes 2443/3490/4526, listeners 451/588/680. After navigation to Docs field elements 0/0/0, JS heap 6,480,804 / 6,645,012 / 6,730,300, embedder heap 11,524,392 / 13,504,880 / 15,544,936, listeners 584/676/768. The sampled DOM counters increase even though the stage unmounts. Source teardown removes observed listeners, observers, animation frame, timers and Matter composite; counter growth does not identify retaining roots or distinguish cache from leak. Memory retention OPEN; next step controlled heap snapshot dominators and matched no-physics navigation control. Do not change collision algorithm or reintroduce previously rejected delayed physics without verified gain.

## Font candidate
Runtime trace on each route records preloads Inter 48260, Caveat hint 7696, Quicksand 28244 encoded bytes (84200 total). Source inspection shows Caveat used by .wf-nav-star-hint-text, rendered only on event. Experiment only sets preload:false for Caveat in detached V5 worktree; no font file/display or UI logic changes. Predeclared gate as V5: meaningful LCP gain (>=100ms and >=5%) or TBT gain (>=30ms and >=10%), bounded regressions, E2E and visual tests. Five samples per side per route, same runner alternating order, Lighthouse 12.8.2. 30 planned measurements. Benchmark 49447136894 and font/visual regression 49447392637 pending at initial snapshot. Not promoted absent complete evidence. No user-facing performance claim based on byte savings alone.

## Core
49294198005 historical V5 evidence retained. V6 core 49447220853 SUCCESS: npm ci/build/typecheck/lint/SDK E2E, clean generated file check and 23/23 local security/asset/config tests; original 400 blobs and 236 SVG local byte match. No payment credentials, deployment, or external writes to original service. Actual HTTPS edge and independent release authorization remain HOLD/OPEN.

## Release status
RC2 engineering branch, not public release. No application change promoted as of this snapshot. Firefox bounded root cause corrected at test level; exact original production provenance, strict visual identity, manual WCAG, Safari/iOS hardware, field CWV, actual TLS edge, independent rights and payment sandbox/live remain unresolved. Stable performance improvements require completed repeated benchmarks. No HOLD closure based on workflow launch alone.
