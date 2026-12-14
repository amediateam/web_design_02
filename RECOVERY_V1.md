# Recovery V1 — source inventory

Upstream: https://github.com/AdityaKodez/winkfold/commit/99b0fa781b42671703266e303c7446ec88d5160b

400 upstream files; tree SHA `e816a5d8fdcab961d5bc5505a5d64734074176e4`. MIT license and NOTICE verified from upstream. Site uses Next.js App Router, React, TypeScript and npm workspaces, not Vite. No React Router migration is justified. Source inventory below is from the original Git tree, not production bundle disassembly.

Production root DNS failed in local environment; web retrieval also failed. GitHub Actions then retrieved HTML, robots and sitemap with HTTP 200; 10 JS and 4 CSS chunks were HTTP 200; all 14 adjacent map probes returned HTTP 403. No access-control bypass was attempted. Source maps, lazy chunk graph, deployed commit and production equivalence remain HOLD. No server secrets or live payment operations are in scope. The original example environment contains live product IDs but empty credentials; do not configure live keys in this recovery workspace. Original upstream publish workflows are relocated to inert files by the import workflow. Third-party sponsor branding and portraits are retained as historical source assets; review independent rights before public redeployment.

## Source groups

### pages (7)
- `app/docs/boring-avatars-alternative/page.tsx`
- `app/docs/page.tsx`
- `app/library/[pack]/page.tsx`
- `app/library/page.tsx`
- `app/page.tsx`
- `app/sponsor/checkout/[placement]/page.tsx`
- `app/sponsor/page.tsx`

### route handlers (9)
- `app/api/avatar/route.ts`
- `app/api/avatars/route.ts`
- `app/api/avatars/zip/route.ts`
- `app/api/dodo-webhook/route.ts`
- `app/api/sponsor-checkout/route.ts`
- `app/api/sponsor-logo/[file]/route.ts`
- `app/library/avatar-styles.css/route.ts`
- `app/llms-full.txt/route.ts`
- `app/llms.txt/route.ts`

### components (22)
- `components/avatar-inspector.tsx`
- `components/blur-text.tsx`
- `components/bridge-walker.tsx`
- `components/code-block.tsx`
- `components/docs-demos.tsx`
- `components/docs-faq.tsx`
- `components/garden-illustration.tsx`
- `components/harvest-garden.tsx`
- `components/hero.tsx`
- `components/icons.tsx`
- `components/install-command.tsx`
- `components/intent-link.tsx`
- `components/json-ld.tsx`
- `components/library-showcase.tsx`
- `components/link-arrow.tsx`
- `components/pack-sponsor-card.tsx`
- `components/physics-field.tsx`
- `components/site-nav.tsx`
- `components/sponsor-garden-footer.tsx`
- `components/sponsor-pill.tsx`
- `components/theme-provider.tsx`
- `components/wall-of-fame.tsx`

### styles (12)
- `app/docs/docs.css`
- `app/globals.css`
- `app/library/library.css`
- `app/sponsor/checkout/[placement]/checkout.css`
- `app/sponsor/sponsor.css`
- `components/code-block.css`
- `components/hero.css`
- `components/pack-sponsor-card.css`
- `components/physics-field.css`
- `components/site-nav.css`
- `components/sponsor-pill.css`
- `components/wall-of-fame.css`

### library utilities and services (21)
- `lib/avatar-api.ts`
- `lib/avatar-package.ts`
- `lib/avatar-packs.ts`
- `lib/clipboard.ts`
- `lib/github.ts`
- `lib/highlight.ts`
- `lib/library-palettes.ts`
- `lib/library-session.ts`
- `lib/lru-cache.ts`
- `lib/motion.ts`
- `lib/physics-simulation.ts`
- `lib/seo.ts`
- `lib/site.ts`
- `lib/snow-bank.ts`
- `lib/sponsor-logo.ts`
- `lib/sponsor-payments.ts`
- `lib/sponsor-placements.ts`
- `lib/sponsor-store.ts`
- `lib/title-sponsor.ts`
- `lib/wall-of-fame.ts`
- `lib/zip.ts`

### avatar source (37)
- `packages/avatars/src/blocks.tsx`
- `packages/avatars/src/bloom.tsx`
- `packages/avatars/src/core.ts`
- `packages/avatars/src/doodles.tsx`
- `packages/avatars/src/engine.ts`
- `packages/avatars/src/generated/blocks.ts`
- `packages/avatars/src/generated/bloom.ts`
- `packages/avatars/src/generated/doodles.ts`
- `packages/avatars/src/generated/index.ts`
- `packages/avatars/src/generated/pixels.ts`
- `packages/avatars/src/generated/profile-reactions.ts`
- `packages/avatars/src/generated/profiles.ts`
- `packages/avatars/src/generated/stamps.ts`
- `packages/avatars/src/generated/types.ts`
- `packages/avatars/src/index.tsx`
- `packages/avatars/src/palettes.ts`
- `packages/avatars/src/pixels.tsx`
- `packages/avatars/src/profiles.tsx`
- `packages/avatars/src/react/avatar-group.tsx`
- `packages/avatars/src/react/avatar-renderer.tsx`
- `packages/avatars/src/react/config.tsx`
- `packages/avatars/src/react/shared.ts`
- `packages/avatars/src/react/static-avatar.tsx`
- `packages/avatars/src/react/style-registry.ts`
- `packages/avatars/src/seasons/art.ts`
- `packages/avatars/src/seasons/blocks.ts`
- `packages/avatars/src/seasons/bloom.ts`
- `packages/avatars/src/seasons/calendar.ts`
- `packages/avatars/src/seasons/clock.ts`
- `packages/avatars/src/seasons/doodles.ts`
- `packages/avatars/src/seasons/pixels.ts`
- `packages/avatars/src/seasons/profiles.ts`
- `packages/avatars/src/seasons/stamps.ts`
- `packages/avatars/src/server.tsx`
- `packages/avatars/src/stamps.tsx`
- `packages/avatars/src/web.ts`
- `packages/avatars/src/web/register.ts`

### avatar artwork (236)
- `packages/avatars/assets/blocks/animated/bright-eyed.svg`
- `packages/avatars/assets/blocks/animated/bummed-stagger.svg`
- `packages/avatars/assets/blocks/animated/cheeky-bleb.svg`
- `packages/avatars/assets/blocks/animated/cozy-doze.svg`
- `packages/avatars/assets/blocks/animated/curious-tilt.svg`
- `packages/avatars/assets/blocks/animated/dismayed-towers.svg`
- `packages/avatars/assets/blocks/animated/dizzy-scale.svg`
- `packages/avatars/assets/blocks/animated/ecstatic-pop.svg`
- `packages/avatars/assets/blocks/animated/existential-void.svg`
- `packages/avatars/assets/blocks/animated/furious-furnace.svg`
- `packages/avatars/assets/blocks/animated/gentle-calm.svg`
- `packages/avatars/assets/blocks/animated/manic-glee.svg`
- `packages/avatars/assets/blocks/animated/mischievous-plot.svg`
- `packages/avatars/assets/blocks/animated/shocked-monolith.svg`
- `packages/avatars/assets/blocks/animated/shy-glance.svg`
- `packages/avatars/assets/blocks/animated/side-eye-smirk.svg`
- `packages/avatars/assets/blocks/animated/snooze-drift.svg`
- `packages/avatars/assets/blocks/animated/squint-grumble.svg`
- `packages/avatars/assets/blocks/animated/starry-beam.svg`
- `packages/avatars/assets/blocks/animated/sunny-grin.svg`
- `packages/avatars/assets/blocks/animated/suspicious-glare.svg`
- `packages/avatars/assets/blocks/animated/tall-deadpan.svg`
- `packages/avatars/assets/blocks/animated/thoughtful-hm.svg`
- `packages/avatars/assets/blocks/animated/unbothered-lids.svg`
- `packages/avatars/assets/blocks/animated/wink-swagger.svg`
- `packages/avatars/assets/blocks/animated/zen-bliss.svg`
- `packages/avatars/assets/blocks/still/bright-eyed.svg`
- `packages/avatars/assets/blocks/still/bummed-stagger.svg`
- `packages/avatars/assets/blocks/still/cheeky-bleb.svg`
- `packages/avatars/assets/blocks/still/cozy-doze.svg`
- `packages/avatars/assets/blocks/still/curious-tilt.svg`
- `packages/avatars/assets/blocks/still/dismayed-towers.svg`
- `packages/avatars/assets/blocks/still/dizzy-scale.svg`
- `packages/avatars/assets/blocks/still/ecstatic-pop.svg`
- `packages/avatars/assets/blocks/still/existential-void.svg`
- `packages/avatars/assets/blocks/still/furious-furnace.svg`
- `packages/avatars/assets/blocks/still/gentle-calm.svg`
- `packages/avatars/assets/blocks/still/manic-glee.svg`
- `packages/avatars/assets/blocks/still/mischievous-plot.svg`
- `packages/avatars/assets/blocks/still/shocked-monolith.svg`
- `packages/avatars/assets/blocks/still/shy-glance.svg`
- `packages/avatars/assets/blocks/still/side-eye-smirk.svg`
- `packages/avatars/assets/blocks/still/snooze-drift.svg`
- `packages/avatars/assets/blocks/still/squint-grumble.svg`
- `packages/avatars/assets/blocks/still/starry-beam.svg`
- `packages/avatars/assets/blocks/still/sunny-grin.svg`
- `packages/avatars/assets/blocks/still/suspicious-glare.svg`
- `packages/avatars/assets/blocks/still/tall-deadpan.svg`
- `packages/avatars/assets/blocks/still/thoughtful-hm.svg`
- `packages/avatars/assets/blocks/still/unbothered-lids.svg`
- `packages/avatars/assets/blocks/still/wink-swagger.svg`
- `packages/avatars/assets/blocks/still/zen-bliss.svg`
- `packages/avatars/assets/bloom/animated/chuckle.svg`
- `packages/avatars/assets/bloom/animated/drowsy.svg`
- `packages/avatars/assets/bloom/animated/giddy.svg`
- `packages/avatars/assets/bloom/animated/oops.svg`
- `packages/avatars/assets/bloom/animated/peeking.svg`
- `packages/avatars/assets/bloom/animated/pout.svg`
- `packages/avatars/assets/bloom/animated/smirk.svg`
- `packages/avatars/assets/bloom/animated/wink.svg`
- `packages/avatars/assets/bloom/still/chuckle.svg`
- `packages/avatars/assets/bloom/still/drowsy.svg`
- `packages/avatars/assets/bloom/still/giddy.svg`
- `packages/avatars/assets/bloom/still/oops.svg`
- `packages/avatars/assets/bloom/still/peeking.svg`
- `packages/avatars/assets/bloom/still/pout.svg`
- `packages/avatars/assets/bloom/still/smirk.svg`
- `packages/avatars/assets/bloom/still/wink.svg`
- `packages/avatars/assets/doodles/animated/beaming.svg`
- `packages/avatars/assets/doodles/animated/blissful.svg`
- `packages/avatars/assets/doodles/animated/frowning.svg`
- `packages/avatars/assets/doodles/animated/frustrated.svg`
- `packages/avatars/assets/doodles/animated/grimacing.svg`
- `packages/avatars/assets/doodles/animated/gritting-teeth.svg`
- `packages/avatars/assets/doodles/animated/heart-eyes.svg`
- `packages/avatars/assets/doodles/animated/laughing-tear.svg`
- `packages/avatars/assets/doodles/animated/outraged.svg`
- `packages/avatars/assets/doodles/animated/shy.svg`
- `packages/avatars/assets/doodles/animated/side-eye.svg`
- `packages/avatars/assets/doodles/animated/smirking.svg`
- `packages/avatars/assets/doodles/animated/sparkling.svg`
- `packages/avatars/assets/doodles/animated/squealing.svg`
- `packages/avatars/assets/doodles/animated/starry-grin.svg`
- `packages/avatars/assets/doodles/animated/sulking.svg`
- `packages/avatars/assets/doodles/animated/sunglasses.svg`
- `packages/avatars/assets/doodles/animated/tongue-out.svg`
- `packages/avatars/assets/doodles/animated/unimpressed.svg`
- `packages/avatars/assets/doodles/animated/winking.svg`
- `packages/avatars/assets/doodles/still/beaming.svg`
- `packages/avatars/assets/doodles/still/blissful.svg`
- `packages/avatars/assets/doodles/still/frowning.svg`
- `packages/avatars/assets/doodles/still/frustrated.svg`
- `packages/avatars/assets/doodles/still/grimacing.svg`
- `packages/avatars/assets/doodles/still/gritting-teeth.svg`
- `packages/avatars/assets/doodles/still/heart-eyes.svg`
- `packages/avatars/assets/doodles/still/laughing-tear.svg`
- `packages/avatars/assets/doodles/still/outraged.svg`
- `packages/avatars/assets/doodles/still/shy.svg`
- `packages/avatars/assets/doodles/still/side-eye.svg`
- `packages/avatars/assets/doodles/still/smirking.svg`
- `packages/avatars/assets/doodles/still/sparkling.svg`
- `packages/avatars/assets/doodles/still/squealing.svg`
- `packages/avatars/assets/doodles/still/starry-grin.svg`
- `packages/avatars/assets/doodles/still/sulking.svg`
- `packages/avatars/assets/doodles/still/sunglasses.svg`
- `packages/avatars/assets/doodles/still/tongue-out.svg`
- `packages/avatars/assets/doodles/still/unimpressed.svg`
- `packages/avatars/assets/doodles/still/winking.svg`
- `packages/avatars/assets/pixels/animated/ball-cap.svg`
- `packages/avatars/assets/pixels/animated/beanie.svg`
- `packages/avatars/assets/pixels/animated/beret.svg`
- `packages/avatars/assets/pixels/animated/blossom.svg`
- `packages/avatars/assets/pixels/animated/bow.svg`
- `packages/avatars/assets/pixels/animated/bucket-hat.svg`
- `packages/avatars/assets/pixels/animated/cat-ears.svg`
- `packages/avatars/assets/pixels/animated/crown.svg`
- `packages/avatars/assets/pixels/animated/goggles.svg`
- `packages/avatars/assets/pixels/animated/grump.svg`
- `packages/avatars/assets/pixels/animated/headphones.svg`
- `packages/avatars/assets/pixels/animated/shades.svg`
- `packages/avatars/assets/pixels/animated/side-sweep.svg`
- `packages/avatars/assets/pixels/animated/spark.svg`
- `packages/avatars/assets/pixels/animated/sprout.svg`
- `packages/avatars/assets/pixels/animated/tilted-nap.svg`
- `packages/avatars/assets/pixels/still/ball-cap.svg`
- `packages/avatars/assets/pixels/still/beanie.svg`
- `packages/avatars/assets/pixels/still/beret.svg`
- `packages/avatars/assets/pixels/still/blossom.svg`
- `packages/avatars/assets/pixels/still/bow.svg`
- `packages/avatars/assets/pixels/still/bucket-hat.svg`
- `packages/avatars/assets/pixels/still/cat-ears.svg`
- `packages/avatars/assets/pixels/still/crown.svg`
- `packages/avatars/assets/pixels/still/goggles.svg`
- `packages/avatars/assets/pixels/still/grump.svg`
- `packages/avatars/assets/pixels/still/headphones.svg`
- `packages/avatars/assets/pixels/still/shades.svg`
- `packages/avatars/assets/pixels/still/side-sweep.svg`
- `packages/avatars/assets/pixels/still/spark.svg`
- `packages/avatars/assets/pixels/still/sprout.svg`
- `packages/avatars/assets/pixels/still/tilted-nap.svg`
- `packages/avatars/assets/profiles/animated/bald-moustache.svg`
- `packages/avatars/assets/profiles/animated/blue-boater.svg`
- `packages/avatars/assets/profiles/animated/blue-visor.svg`
- `packages/avatars/assets/profiles/animated/brush-pompadour.svg`
- `packages/avatars/assets/profiles/animated/charcoal-fade.svg`
- `packages/avatars/assets/profiles/animated/chestnut-fringe.svg`
- `packages/avatars/assets/profiles/animated/combed-side-part.svg`
- `packages/avatars/assets/profiles/animated/copper-side-part.svg`
- `packages/avatars/assets/profiles/animated/crown-tuft.svg`
- `packages/avatars/assets/profiles/animated/felt-fedora.svg`
- `packages/avatars/assets/profiles/animated/first-curl.svg`
- `packages/avatars/assets/profiles/animated/flat-top.svg`
- `packages/avatars/assets/profiles/animated/floppy-dog.svg`
- `packages/avatars/assets/profiles/animated/flower-bob.svg`
- `packages/avatars/assets/profiles/animated/golden-quiff.svg`
- `packages/avatars/assets/profiles/animated/green-helmet.svg`
- `packages/avatars/assets/profiles/animated/grey-ball-cap.svg`
- `packages/avatars/assets/profiles/animated/hero-side-part.svg`
- `packages/avatars/assets/profiles/animated/hero-yellow-band.svg`
- `packages/avatars/assets/profiles/animated/notched-fringe.svg`
- `packages/avatars/assets/profiles/animated/rolled-quiff.svg`
- `packages/avatars/assets/profiles/animated/round-frames.svg`
- `packages/avatars/assets/profiles/animated/scalloped-bob.svg`
- `packages/avatars/assets/profiles/animated/silver-bun.svg`
- `packages/avatars/assets/profiles/animated/square-frames.svg`
- `packages/avatars/assets/profiles/animated/swept-bun.svg`
- `packages/avatars/assets/profiles/animated/tabby-cat.svg`
- `packages/avatars/assets/profiles/animated/temple-comb.svg`
- `packages/avatars/assets/profiles/animated/victory-roll.svg`
- `packages/avatars/assets/profiles/animated/warm-receding.svg`
- `packages/avatars/assets/profiles/animated/yellow-bow.svg`
- `packages/avatars/assets/profiles/animated/yellow-hard-hat.svg`
- `packages/avatars/assets/profiles/still/bald-moustache.svg`
- `packages/avatars/assets/profiles/still/blue-boater.svg`
- `packages/avatars/assets/profiles/still/blue-visor.svg`
- `packages/avatars/assets/profiles/still/brush-pompadour.svg`
- `packages/avatars/assets/profiles/still/charcoal-fade.svg`
- `packages/avatars/assets/profiles/still/chestnut-fringe.svg`
- `packages/avatars/assets/profiles/still/combed-side-part.svg`
- `packages/avatars/assets/profiles/still/copper-side-part.svg`
- `packages/avatars/assets/profiles/still/crown-tuft.svg`
- `packages/avatars/assets/profiles/still/felt-fedora.svg`
- `packages/avatars/assets/profiles/still/first-curl.svg`
- `packages/avatars/assets/profiles/still/flat-top.svg`
- `packages/avatars/assets/profiles/still/floppy-dog.svg`
- `packages/avatars/assets/profiles/still/flower-bob.svg`
- `packages/avatars/assets/profiles/still/golden-quiff.svg`
- `packages/avatars/assets/profiles/still/green-helmet.svg`
- `packages/avatars/assets/profiles/still/grey-ball-cap.svg`
- `packages/avatars/assets/profiles/still/hero-side-part.svg`
- `packages/avatars/assets/profiles/still/hero-yellow-band.svg`
- `packages/avatars/assets/profiles/still/notched-fringe.svg`
- `packages/avatars/assets/profiles/still/rolled-quiff.svg`
- `packages/avatars/assets/profiles/still/round-frames.svg`
- `packages/avatars/assets/profiles/still/scalloped-bob.svg`
- `packages/avatars/assets/profiles/still/silver-bun.svg`
- `packages/avatars/assets/profiles/still/square-frames.svg`
- `packages/avatars/assets/profiles/still/swept-bun.svg`
- `packages/avatars/assets/profiles/still/tabby-cat.svg`
- `packages/avatars/assets/profiles/still/temple-comb.svg`
- `packages/avatars/assets/profiles/still/victory-roll.svg`
- `packages/avatars/assets/profiles/still/warm-receding.svg`
- `packages/avatars/assets/profiles/still/yellow-bow.svg`
- `packages/avatars/assets/profiles/still/yellow-hard-hat.svg`
- `packages/avatars/assets/stamps/animated/beaming.svg`
- `packages/avatars/assets/stamps/animated/bluffing.svg`
- `packages/avatars/assets/stamps/animated/deadpan.svg`
- `packages/avatars/assets/stamps/animated/delighted.svg`
- `packages/avatars/assets/stamps/animated/dissociate.svg`
- `packages/avatars/assets/stamps/animated/drowsy.svg`
- `packages/avatars/assets/stamps/animated/fuming.svg`
- `packages/avatars/assets/stamps/animated/processing.svg`
- `packages/avatars/assets/stamps/animated/shades.svg`
- `packages/avatars/assets/stamps/animated/side-eye.svg`
- `packages/avatars/assets/stamps/animated/smirk.svg`
- `packages/avatars/assets/stamps/animated/startled.svg`
- `packages/avatars/assets/stamps/animated/stifled-laugh.svg`
- `packages/avatars/assets/stamps/animated/teary.svg`
- `packages/avatars/assets/stamps/animated/under-review.svg`
- `packages/avatars/assets/stamps/animated/wink.svg`
- `packages/avatars/assets/stamps/still/beaming.svg`
- `packages/avatars/assets/stamps/still/bluffing.svg`
- `packages/avatars/assets/stamps/still/deadpan.svg`
- `packages/avatars/assets/stamps/still/delighted.svg`
- `packages/avatars/assets/stamps/still/dissociate.svg`
- `packages/avatars/assets/stamps/still/drowsy.svg`
- `packages/avatars/assets/stamps/still/fuming.svg`
- `packages/avatars/assets/stamps/still/processing.svg`
- `packages/avatars/assets/stamps/still/shades.svg`
- `packages/avatars/assets/stamps/still/side-eye.svg`
- `packages/avatars/assets/stamps/still/smirk.svg`
- `packages/avatars/assets/stamps/still/startled.svg`
- `packages/avatars/assets/stamps/still/stifled-laugh.svg`
- `packages/avatars/assets/stamps/still/teary.svg`
- `packages/avatars/assets/stamps/still/under-review.svg`
- `packages/avatars/assets/stamps/still/wink.svg`

### public files (18)
- `public/library-kitchen-garden.svg`
- `public/react-wildflowers.svg`
- `public/snow-left.webp`
- `public/snow-right.webp`
- `public/snowdrift.svg`
- `public/sounds/copy-confirm.mp3`
- `public/sounds/ice-crack.mp3`
- `public/sponsor-cottage-garden.svg`
- `public/talvess-logo.svg`
- `public/wall-of-fame/alaymanguy.jpg`
- `public/wall-of-fame/bhushan4work.jpg`
- `public/wall-of-fame/codewarnab.jpg`
- `public/wall-of-fame/nil_phy_dreamer.jpg`
- `public/wall-of-fame/rachitthakur146.jpg`
- `public/wall-of-fame/radiumcoders.jpg`
- `public/wall-of-fame/subhanhq.jpg`
- `public/wall-of-fame/uiinspoo.jpg`
- `public/winkfold-logo.svg`

## Full source manifest (original Git blob SHA and bytes)

cd2f764ac584a5b1b7d6d42286f0e0bab918a3f5 428 .env.example
d60a256bea7e5cfb91d8eea3ebb97877c26486fa 86 .github/FUNDING.yml
50bd6e8bd8619ed9704d733049091b0269cd9424 691 .github/workflows/ci.yml
f99d60f4499c967ea965aea57a6e6e2044573628 1277 .github/workflows/publish-avatars.yml
25fb554c8b49a48c4944049b00db94ba9e75059f 130 .gitignore
419975016cc3db40614cb149e6b64bc518736a4f 1028 AGENTS.md
9f062d0f86812766b2ee66705d0168f61d2c7c1d 4463 CHANGELOG.md
b2033d651d7ed04f4894169578a63d624b8649a8 1077 LICENSE
70c7b4a3e9355dc3d99447137fee06de84f97ab1 7604 MIGRATION.md
464937021a63bf610e588b0011b3f48915a7419f 886 NOTICE
a19533da61386de3138ced9db4cd99981fb565c6 24890 README.md
1fdc1edd80776f39bbabdeedd0d6787750ad1410 5679 app/api/avatar/route.ts
59feec8bc62583ae0dd49a94c96c03e933c1012d 185 app/api/avatars/route.ts
3a7c049003e8cdeb544a5086c4e38c55f56e57a9 4456 app/api/avatars/zip/route.ts
9de8abc53ffe965ba8d562d54dbb237d029ff1f4 16040 app/api/dodo-webhook/route.ts
6f0c3d4a151fe6841efe701e0a8d268e5ecd5043 4758 app/api/sponsor-checkout/route.ts
45078a41c7cb665d4d2142f5399ba55132f7eda2 916 app/api/sponsor-logo/[file]/route.ts
c2826ea6a81bc7df57163a8e7929318b0e2dfab7 3537 app/apple-icon.png
bfeca2b6347d2e60bb20fb92f011616d47efd064 14551 app/docs/boring-avatars-alternative/page.tsx
df6fcd90c5ab3d2ca668c7855ed700b9a0974c5e 21015 app/docs/docs.css
b3dc0c6d3ab7740de7b18bf323ad992070243d63 19139 app/docs/page.tsx
5303054dc8fe29cde1b9b39d23b8a76b48807faf 4384 app/fonts/OFL.txt
64bee7d6c0b032011e498ae4e75262adf73572cf 7696 app/fonts/caveat-hint.woff2
ef5f66d475ce90a40918b9378b138552b22afcd0 2335 app/globals.css
7a22216440f556199002576d23c8ac53af608956 705 app/icon.svg
31fb32125175a76916bbc7a4ec6e41c7e8bf4849 3546 app/layout.tsx
9418be049f5d0dc1fb36dceca5b3bea38232d2fd 12476 app/library/[pack]/page.tsx
faff1b0dad7f763eef76dc4f35448a8e717fe8eb 545 app/library/avatar-styles.css/route.ts
c77b6978f92a2b8bce005f142217c8f41bf22e55 58444 app/library/library.css
6e841307f12682ccc50e59584ea71f20f9a8432d 2965 app/library/page.tsx
eac2817a9e3e617e317b8edc2a164be2789d3738 6776 app/llms-full.txt/route.ts
a57e7379009f4e2bc6a86e329511ad4632f0b81a 3432 app/llms.txt/route.ts
d3409c03acb67376824633a289608896c99f8461 511 app/manifest.ts
440d36bd33b9e51d9380e3b858d3cb7fb21eaf29 108 app/opengraph-image.alt.txt
4b3f9337e61cb5b557582991354b9fea79f4bf71 246215 app/opengraph-image.png
bd6e041bb4e5b924230b2bde8b8b32fb615e50d8 4437 app/page.tsx
a084fb568785dded8446226f44097dbe813f70b5 690 app/robots.ts
d5a79d83669eb0ba27ed513646c07a198527f77e 988 app/sitemap.ts
9380c53408d8b13f757f0a7f00fd9a5d97551310 4931 app/sponsor/checkout/[placement]/checkout.css
ea32f77764e0d2c2dbe62c8f7e25dc2229b6e7b7 2609 app/sponsor/checkout/[placement]/page.tsx
e9b3ba6d460d3881fc98e6e09859340e5d80c19c 8333 app/sponsor/checkout/[placement]/sponsor-form.tsx
18e792b41240995ea154de4b86b1b85de270a801 12934 app/sponsor/page.tsx
83abed0f0b8181a19abfede156a6d5eb364ceb44 4974 app/sponsor/sponsor.css
f8e73dcfde4679cac0008ef9b4efca5bcd0e11ea 45791 components/avatar-inspector.tsx
80f4c3f56026fe3451edcea13a9d18a522d5a9e0 1209 components/blur-text.tsx
599f4ac6aa4ba6ce970a78ac17da4035a9521e51 16428 components/bridge-walker.tsx
2dd05ee6af7c2ff2cef8efd02cc52256ff7a0109 5379 components/code-block.css
afa415892534b42772d441d85846698f935b6d1a 4537 components/code-block.tsx
4cba734ae0296180523118c95a3c94b04e29911d 16960 components/docs-demos.tsx
20b79b33593d06e9bcfd38b77ac1956981e3b48c 1196 components/docs-faq.tsx
cc0f78f98eee4c7cd5124717778018d38d22b59e 3544 components/garden-illustration.tsx
be6190b3f5355898473cc2a1488bf9d6984df508 6182 components/harvest-garden.tsx
68672b215ffc806aaa455806065db64d61e6b00f 17141 components/hero.css
128c1a68754132ad44f64ced1d5015e022908a67 16430 components/hero.tsx
55637d4c8eced9807c2ede502e63c8dba8426c23 2976 components/icons.tsx
686a3569fe3d641325e80a3a224f03b438d38e5d 2387 components/install-command.tsx
08f13d912f76124689d104f01b188b8cd52d7887 641 components/intent-link.tsx
4c5cd2e59def483f49e10a3b53de1008501a2a6e 241 components/json-ld.tsx
60c663e59e210ef1b25c7e1a42f116ca87c4d4e4 29551 components/library-showcase.tsx
93337169f3b8c4ee4bcc4137139971c208c5c5f4 635 components/link-arrow.tsx
0a896614b4625bae0f123749c4f8f8d358b7a385 5714 components/pack-sponsor-card.css
93a02bf86a86500f46a484bc3956818e2517fd47 10002 components/pack-sponsor-card.tsx
ae19f900159da1cf7e6d6b19354dd69f79342c3b 6216 components/physics-field.css
2c34e7acbae2564d0536000f82d8924b8d26f241 2367 components/physics-field.tsx
4c857fc6c456a9c968bf4a8ec705b3a7139158f0 26126 components/site-nav.css
1dd2012dd52d6a04a5fa110586a444a6ad3992f6 22088 components/site-nav.tsx
c3b492efe02b3f345fdb29b78bd2619e6a026623 723 components/sponsor-garden-footer.tsx
33d3f62ef557fde78b7597933b4c433dcad0513f 6671 components/sponsor-pill.css
866da4757eedad7336c597aa2ddba5350936f1c0 4167 components/sponsor-pill.tsx
bf25305d46c7890a7cedff95d9f47cbd0f311b52 314 components/theme-provider.tsx
56b963f243913750e83110579b0e7ecda76a143a 5606 components/wall-of-fame.css
5fa08981e9214e755c237222169233795ac09ea8 3514 components/wall-of-fame.tsx
7f2e900955ddce8431f1ef7279dcefaf2b469b14 391 eslint.config.js
d5f688e07676b5608b77cad149850814e7bddf07 3955 lib/avatar-api.ts
5beebe475b7b4404b7276650da3e15a3c9b10027 318 lib/avatar-package.ts
b15885bdbed52c964f9a155faec5a2ce029fc796 5980 lib/avatar-packs.ts
749b27067dd11a977dfddf4647fcb2cc534fdff5 1410 lib/clipboard.ts
7023281007d865e719a7c66891e5303b54e4b364 2816 lib/github.ts
734f014d6b00867218b5888e866440d2cea88007 5692 lib/highlight.ts
c9ed1b1383772002e5e0f1a8ac7cca4d753ab597 1254 lib/library-palettes.ts
be0041be909177fe99d96f0ff49ae9af9be171fd 5761 lib/library-session.ts
152cdb494185731af2272942015f61b9e10aba9e 926 lib/lru-cache.ts
29acbe63ab2ffd98886903c48bff40dc1314da64 6136 lib/motion.ts
8ecf614e1bff619d72c4c0c8072b7be5f04034cd 41588 lib/physics-simulation.ts
530713eac2e78ebc011456376f7e381c973e7cbf 1717 lib/seo.ts
abfb6dd513e2b4f599970d2c67618fefdc47071b 465 lib/site.ts
98298622e851039ba2511055d96c6a7bf78277c4 7224 lib/snow-bank.ts
875090e2d97923faa42e970b2dedd18b89552962 10894 lib/sponsor-logo.ts
7bdda92146fbe259334f2986e7e1cea690c68329 2935 lib/sponsor-payments.ts
2653a0430517bf7a9f57a3e9464b5766129021b9 1575 lib/sponsor-placements.ts
77d69a7f82a99184087cc502ccebe83c1e67e1e4 16462 lib/sponsor-store.ts
86717acab39b5cb9b45855eb658c6548aedeb6fb 1182 lib/title-sponsor.ts
73ed795514a07e8cca7f536337603a0ffd975bc6 1910 lib/wall-of-fame.ts
f0dbb69c4c3f99172219950e04a67559889fa4bf 2768 lib/zip.ts
e8ffafc86bd9709d6ca9fff9e327508926de07db 988 next.config.mjs
c9946c1ca3291a39494d4fc78b37390d090839f9 229472 package-lock.json
e02731357aff51f87f229ca48b648e4eb09b8aa2 1167 package.json
b2033d651d7ed04f4894169578a63d624b8649a8 1077 packages/avatars/LICENSE
464937021a63bf610e588b0011b3f48915a7419f 886 packages/avatars/NOTICE
0910cb395631445039dc6e93388fbf924220c98e 10999 packages/avatars/README.md
cc2180f7277e0ccdbe916c3788bc61c73f15d0b5 2706 packages/avatars/assets/blocks/animated/bright-eyed.svg
dd20f1b12e918d66179be776807f8bdee64de409 2416 packages/avatars/assets/blocks/animated/bummed-stagger.svg
8d8f16008abd505ef0fbcc8c78e0ba6ab132763c 2823 packages/avatars/assets/blocks/animated/cheeky-bleb.svg
73ab70927536d8d5d3612a271acde5fbbebe1ae8 2460 packages/avatars/assets/blocks/animated/cozy-doze.svg
805cb5a76423db81544ed5a95a83b64c4c0ca8e9 2866 packages/avatars/assets/blocks/animated/curious-tilt.svg
50b719c32f7733b7fa4b1f7f6fe1bd5e8185a8b2 2836 packages/avatars/assets/blocks/animated/dismayed-towers.svg
e9dc09a6f58562e0ee4a7f6fc5fa510cfcd73e9c 2667 packages/avatars/assets/blocks/animated/dizzy-scale.svg
25b865aa7d32f5c88524d150133b8bd61fd4b00e 3000 packages/avatars/assets/blocks/animated/ecstatic-pop.svg
c63883b04e8cc636e761e63bd2ec0d3d2051aaf1 2201 packages/avatars/assets/blocks/animated/existential-void.svg
051516a0e7ac7d26075bf03b04487fa1a4149a46 3000 packages/avatars/assets/blocks/animated/furious-furnace.svg
80cf288f79139fe5421bb749b0d82538e194cf2f 2167 packages/avatars/assets/blocks/animated/gentle-calm.svg
b58d397dd84f6194fe746631d8ca6d9d68b26dd9 2672 packages/avatars/assets/blocks/animated/manic-glee.svg
85f39737fbfe7b391ac3ffdc2bde0a6795cfce89 3049 packages/avatars/assets/blocks/animated/mischievous-plot.svg
229ac8fba868aed53817571b0522f7c2e94efee4 2540 packages/avatars/assets/blocks/animated/shocked-monolith.svg
eaef2f342cd6b06158603a3e62cf783180aa1a36 2556 packages/avatars/assets/blocks/animated/shy-glance.svg
2233a107f05ff431d48b28fb22cbf68df9ae3a2b 3143 packages/avatars/assets/blocks/animated/side-eye-smirk.svg
fe05adbb1ff207b3c36cbad58df1585f31a1934d 2058 packages/avatars/assets/blocks/animated/snooze-drift.svg
2dd6ff7d32a92331f4f249081c98ca422d09dae4 2576 packages/avatars/assets/blocks/animated/squint-grumble.svg
f31de773c55769a5ecdfed2022e933a39bf493b6 2518 packages/avatars/assets/blocks/animated/starry-beam.svg
7794e7146bb3c7bcc4171488ee5fbbb5eb4950b6 2494 packages/avatars/assets/blocks/animated/sunny-grin.svg
d99b207c65fed0b886bf9279a2ab3fa43d3ad018 2949 packages/avatars/assets/blocks/animated/suspicious-glare.svg
436ce73a9d500b48930f946ba3ba8b2157bf11d9 2014 packages/avatars/assets/blocks/animated/tall-deadpan.svg
6efb393bf1bf5046a7452289c68ae6b1df43f7bd 2545 packages/avatars/assets/blocks/animated/thoughtful-hm.svg
38326e258e71aeeff68f69bda7d4019b8804c60c 2572 packages/avatars/assets/blocks/animated/unbothered-lids.svg
18853f0263a627f0967b380d98a7802f6906a435 2369 packages/avatars/assets/blocks/animated/wink-swagger.svg
a05b78f158e04e8f011b50548ffe4bd8f5e87036 2015 packages/avatars/assets/blocks/animated/zen-bliss.svg
b1b40a1c0db5e7e0f7d55f47b715982075a0c5c3 579 packages/avatars/assets/blocks/still/bright-eyed.svg
8861b840637c14c3726c5d4b28e1f4ac2452af09 588 packages/avatars/assets/blocks/still/bummed-stagger.svg
df2f752857d778da5b83b5af7013a1aac65759a8 659 packages/avatars/assets/blocks/still/cheeky-bleb.svg
c2acda88d74964ee229b7480acf54214f9f52b57 774 packages/avatars/assets/blocks/still/cozy-doze.svg
c0a7d62a5ac0399fca5d58a0d868add200229c72 779 packages/avatars/assets/blocks/still/curious-tilt.svg
af62075a14b28a811b85e0f0f293ecc4a9ccc9f7 593 packages/avatars/assets/blocks/still/dismayed-towers.svg
2aa08ac87254a62fe9d146c79028af894ad29b11 590 packages/avatars/assets/blocks/still/dizzy-scale.svg
fee48e78dc8d87909c7165d6f5e3f309aa72e22c 665 packages/avatars/assets/blocks/still/ecstatic-pop.svg
e7a3e6b285e43a8e0ea0b18491b6221e25b52765 577 packages/avatars/assets/blocks/still/existential-void.svg
6af7df0797105b7b8b0c4755b7f9384ef78fef83 932 packages/avatars/assets/blocks/still/furious-furnace.svg
3226e42dcf8517f3cdff47738bfbc9e6fef80028 579 packages/avatars/assets/blocks/still/gentle-calm.svg
e0bde53f0acd44b5d402c2941aee9a3976028829 544 packages/avatars/assets/blocks/still/manic-glee.svg
ad3df390bd7e0fae3f9c7eb261d8861f298ae94c 917 packages/avatars/assets/blocks/still/mischievous-plot.svg
126e15a88e5809e2c0829cfc45c65c351c9474a6 545 packages/avatars/assets/blocks/still/shocked-monolith.svg
ff347aec369154fdba1492bb3363243eda84d2b8 576 packages/avatars/assets/blocks/still/shy-glance.svg
912299ae7b3339102f0fe8a37d219e5f8cb76c51 1026 packages/avatars/assets/blocks/still/side-eye-smirk.svg
3e8f7fea7f734b7b9ea382e88defb45732efae7e 541 packages/avatars/assets/blocks/still/snooze-drift.svg
4f64eaad07edf94354443616df855b88ead52625 591 packages/avatars/assets/blocks/still/squint-grumble.svg
f9e326ec3cd11682efeb338590d9a54e805e03eb 930 packages/avatars/assets/blocks/still/starry-beam.svg
fd3f427cee91a56632187608fb3571b0004a9e24 737 packages/avatars/assets/blocks/still/sunny-grin.svg
57daffd23e7c6475464504c32c8c798d71189dd3 771 packages/avatars/assets/blocks/still/suspicious-glare.svg
524f2b0be78b4affa5ed3b2d80ddfefa7eab7159 473 packages/avatars/assets/blocks/still/tall-deadpan.svg
e975c7362748c7c2bce71ae02a64ef929caeaf9b 752 packages/avatars/assets/blocks/still/thoughtful-hm.svg
3be46f8c0db0abd5db7fd179582339377ffb04ce 789 packages/avatars/assets/blocks/still/unbothered-lids.svg
124d96a7edd6662ccd4e3e410a5db64c2448d455 577 packages/avatars/assets/blocks/still/wink-swagger.svg
ef74a100a23db71b63f9626f4183a4201c7e991f 662 packages/avatars/assets/blocks/still/zen-bliss.svg
9088e7e28bab48e4cb88729508210bdb64806f40 6030 packages/avatars/assets/bloom/animated/chuckle.svg
4053bf8c206688e78602f322262c7943b8ab9ac0 5666 packages/avatars/assets/bloom/animated/drowsy.svg
29420ca6df3bc9941198bd8c826d55c73b7915b6 5879 packages/avatars/assets/bloom/animated/giddy.svg
f9975ca63eb9b2d0ef5890fd2121c4c63cdef6d1 5305 packages/avatars/assets/bloom/animated/oops.svg
741bf01c96478041960a5d2f0790d4b298db3d46 5786 packages/avatars/assets/bloom/animated/peeking.svg
2b62f3537a6ddfbaaeed0eca331e7e1311567f53 5503 packages/avatars/assets/bloom/animated/pout.svg
43efb076932e8f9ea82395a48e4677ec972735ad 5858 packages/avatars/assets/bloom/animated/smirk.svg
5d273e90b29946439343da4ced28a0895eee30b5 6072 packages/avatars/assets/bloom/animated/wink.svg
cd87831c40a21bc5c9a1839508e253a483abeaa5 3259 packages/avatars/assets/bloom/still/chuckle.svg
d745596d1b389e62808deb2c29d34f4d1fb16dd0 3308 packages/avatars/assets/bloom/still/drowsy.svg
33243c13273e885b76bfd5ef3a4a4565162e87ac 3407 packages/avatars/assets/bloom/still/giddy.svg
e3f04fab0ca26f7def8c58a66c6b94e6b226a561 2777 packages/avatars/assets/bloom/still/oops.svg
28b54a854d53897adcbbccf7bbccdacc0177dc02 3260 packages/avatars/assets/bloom/still/peeking.svg
69baedcac1148b549dde33dd00ab3130189d7ee8 3169 packages/avatars/assets/bloom/still/pout.svg
5a3e5f2cd03f7c92d71198e358b38f131f95dd3e 3211 packages/avatars/assets/bloom/still/smirk.svg
2921674a8be5675808da9046d15592340a0655bd 3255 packages/avatars/assets/bloom/still/wink.svg
293143e02b604a20607f81240e2834041517341c 9714 packages/avatars/assets/doodles/animated/beaming.svg
fbebd398bc9027080e6a8f3156537bca9f18b98f 7664 packages/avatars/assets/doodles/animated/blissful.svg
e7607c9359b30c01545b7d0861dbe2fddf9204f0 10403 packages/avatars/assets/doodles/animated/frowning.svg
bc632efcf246d50cffaa22ffe3f4a56429bb04ac 6935 packages/avatars/assets/doodles/animated/frustrated.svg
affec02f11a10d1c75ade9c599d52e11de7f637b 7046 packages/avatars/assets/doodles/animated/grimacing.svg
a7c1deed7372fa55fb050f902ee183cb1e7faa3d 6778 packages/avatars/assets/doodles/animated/gritting-teeth.svg
4edc79525e39fcabff2843b3bec2bdb16327a52d 10636 packages/avatars/assets/doodles/animated/heart-eyes.svg
76ee50f181ed986983b3a3e6ddefbff6560ef946 9251 packages/avatars/assets/doodles/animated/laughing-tear.svg
33127e6fcbb77d09de63d80aa0cd2df77fa0d928 12443 packages/avatars/assets/doodles/animated/outraged.svg
35f432d3ebc467ba3377aebd33c88e214e8903b4 8158 packages/avatars/assets/doodles/animated/shy.svg
b95a4dc61f5fc24df095530f8187de82096fd7c0 11268 packages/avatars/assets/doodles/animated/side-eye.svg
54798c9b8302b46af89eb58b6244f97a4583f508 6060 packages/avatars/assets/doodles/animated/smirking.svg
c1ee1cd425e4f292c54ec53fb45c13d69683a3a2 11300 packages/avatars/assets/doodles/animated/sparkling.svg
9aac8314addd502868754f15095e602c53683a3b 6445 packages/avatars/assets/doodles/animated/squealing.svg
f3a88418e0004b74516442afa620f0eb6b5ce067 13243 packages/avatars/assets/doodles/animated/starry-grin.svg
dc1acd82a30c3b28bdd905d41b8627c791ce2388 6568 packages/avatars/assets/doodles/animated/sulking.svg
90b7551239b68f50a68608e5d9c2d4645999c91e 5506 packages/avatars/assets/doodles/animated/sunglasses.svg
78abfc7222334a6825b879b3e286cd54e8ce5512 10928 packages/avatars/assets/doodles/animated/tongue-out.svg
f4bcdd88410ce5547b06e8ec29527937810e186a 8912 packages/avatars/assets/doodles/animated/unimpressed.svg
bb271b2de96ed5d19827195a1d782f4c9c41bb35 11656 packages/avatars/assets/doodles/animated/winking.svg
a10cdbe524b300afdce2f5ffb835999dd2186c6f 3544 packages/avatars/assets/doodles/still/beaming.svg
b91360d432fbf7650c36dbe7f7d98b1fb73c1e9d 2468 packages/avatars/assets/doodles/still/blissful.svg
880c20971750ccd1704070149daebcfb3dd03aa0 3030 packages/avatars/assets/doodles/still/frowning.svg
d61855144df33a4e6f7a8062a701714f518e668e 1621 packages/avatars/assets/doodles/still/frustrated.svg
589153c8982057a9abd6614b76e332971d2a50e1 1986 packages/avatars/assets/doodles/still/grimacing.svg
e684fb5918d792a12082e39a2c35d8f7c07bb7f0 1498 packages/avatars/assets/doodles/still/gritting-teeth.svg
b22652befaeed2b3dd5e95de5f7398a2e872e68f 3476 packages/avatars/assets/doodles/still/heart-eyes.svg
e4fa5e730485a885d6b6d9ca79b02cdcd6a67b7d 2718 packages/avatars/assets/doodles/still/laughing-tear.svg
9f5e52245d44a97a11976f0e42a50ef47e12f8a7 4230 packages/avatars/assets/doodles/still/outraged.svg
5353b480eb5752bac648bf9b42200ddc04ed70f1 2351 packages/avatars/assets/doodles/still/shy.svg
6db049f6415ebe3904cdae628f010afc3ebb2c47 3315 packages/avatars/assets/doodles/still/side-eye.svg
00d0d2cff146f4bbd6ec322151862351b80f0d02 1287 packages/avatars/assets/doodles/still/smirking.svg
b8f9c8590936f4a2e1ea78e63d4cac750f80f21c 3897 packages/avatars/assets/doodles/still/sparkling.svg
58f7b2d338836697a83a0863dc4858c6e6adf486 1335 packages/avatars/assets/doodles/still/squealing.svg
c2a8f5982a03feac0d4ccd404bbaa94518101a0e 4772 packages/avatars/assets/doodles/still/starry-grin.svg
187bc5ee9491cfcdbdfe45f1ed9f1316580b7f69 1255 packages/avatars/assets/doodles/still/sulking.svg
bf879f466c82aef746f9596233ec985fa13a1aec 1376 packages/avatars/assets/doodles/still/sunglasses.svg
27662222a12acd1269daada664969e1d167d207c 3597 packages/avatars/assets/doodles/still/tongue-out.svg
157e410e9f47a9e3f23c6f139ddf5b5d0a2201a0 3006 packages/avatars/assets/doodles/still/unimpressed.svg
80548634434c7db5ab8907e52cc0a0cd28196f2e 3325 packages/avatars/assets/doodles/still/winking.svg
13914c1180d6d5496d8e662b5c7256af099a7e9e 3101 packages/avatars/assets/pixels/animated/ball-cap.svg
46f5c33df52f0edbe8dcb53ced8f9f7b46c6b45e 3258 packages/avatars/assets/pixels/animated/beanie.svg
1392944bb3c7bd67daedfd6214a50d350c4303cf 3475 packages/avatars/assets/pixels/animated/beret.svg
808bd807517353a8a686513e7fe7e95ddf555ef3 3980 packages/avatars/assets/pixels/animated/blossom.svg
7ffe0ac1bd9a98b181956b7dd2abdcea5d6701e9 3540 packages/avatars/assets/pixels/animated/bow.svg
12faf93532bc02aae1b652a39522f15280ea0c62 3148 packages/avatars/assets/pixels/animated/bucket-hat.svg
fa493c312756296c8c582c99d34828cddb3e9383 3717 packages/avatars/assets/pixels/animated/cat-ears.svg
01df06fb749a6de4674a698f0f0ffa64a01c60f0 3599 packages/avatars/assets/pixels/animated/crown.svg
e54d96c4209145cb1e211f6de8defbf0c82e140f 3250 packages/avatars/assets/pixels/animated/goggles.svg
7b6d704951149c69e982a245d6c40a56fa27cd56 3551 packages/avatars/assets/pixels/animated/grump.svg
33f803139741bd33f3e9fd107f6907b15de72a11 3628 packages/avatars/assets/pixels/animated/headphones.svg
b65c318546a69187a9bc78f58fd7eebb055ded8f 3334 packages/avatars/assets/pixels/animated/shades.svg
432f3305cd7eb4182a8c0a3032de1860b8f7e29b 3569 packages/avatars/assets/pixels/animated/side-sweep.svg
af8e19205b9263ed165edbb0996a4fb30c82d38e 3788 packages/avatars/assets/pixels/animated/spark.svg
6999538911c796ce2a44d46ac56beb417576510f 3646 packages/avatars/assets/pixels/animated/sprout.svg
22d936e73af67813a7e5d253c1532dd237fa8a35 3556 packages/avatars/assets/pixels/animated/tilted-nap.svg
bc85aa6d0d33fbb78c96b1c3fee97f7ed6877624 1611 packages/avatars/assets/pixels/still/ball-cap.svg
85aeeea62a9ddbce37089fc3fecab0b79e962466 1772 packages/avatars/assets/pixels/still/beanie.svg
e6f5a02dfd7e324d44fefebb4e9305b3cce8374c 1777 packages/avatars/assets/pixels/still/beret.svg
72de26cf0da6daa83ee5a1e2ec6ca53cba5c605a 2130 packages/avatars/assets/pixels/still/blossom.svg
29f734ed959707d22d17870077433496dc17ea02 1742 packages/avatars/assets/pixels/still/bow.svg
f1366b681e4428dd2c3bdbfb19e2fb7c999e7cf8 1547 packages/avatars/assets/pixels/still/bucket-hat.svg
feb443448d37ebfb992c59c3852f6c571b97ebd1 1928 packages/avatars/assets/pixels/still/cat-ears.svg
c9f307754a343bd5bd4502ac51538f96a4e4bfbf 1753 packages/avatars/assets/pixels/still/crown.svg
839cc0df80a85d46116bce0464d59136ff12a268 1718 packages/avatars/assets/pixels/still/goggles.svg
babff3ce913b26332813e4e8b3b385e9036a8bd4 1642 packages/avatars/assets/pixels/still/grump.svg
a5f8fcf0e7b0d1320341980b76b4a49960a34c56 2341 packages/avatars/assets/pixels/still/headphones.svg
633a8dba9640156ffbc5acf8ce54310045530894 1643 packages/avatars/assets/pixels/still/shades.svg
a1a32f4085d961550d571120162dbdaeedde592f 1839 packages/avatars/assets/pixels/still/side-sweep.svg
b4f112c03959754482bd121249b751caad9ddce6 1912 packages/avatars/assets/pixels/still/spark.svg
b36789a1202e1204e31d0d8b09518f2111882100 1851 packages/avatars/assets/pixels/still/sprout.svg
6fb2bdf362f53be8428488a0ec6137ce7e7dd541 1823 packages/avatars/assets/pixels/still/tilted-nap.svg
72f78a94d3919b00c03defd7564766e3a6ed037d 10650 packages/avatars/assets/profiles/animated/bald-moustache.svg
112ffe5a3d28e76d56d9a584509335e387de694a 10933 packages/avatars/assets/profiles/animated/blue-boater.svg
69d4848257a0bee097172ecd882a368a62f7528e 10614 packages/avatars/assets/profiles/animated/blue-visor.svg
e7741661513cb89f4ff33ba7419f051d586ac3b5 11141 packages/avatars/assets/profiles/animated/brush-pompadour.svg
6992383f56ec2b416a6fc4b1b7fa37ef2b799071 10533 packages/avatars/assets/profiles/animated/charcoal-fade.svg
35341ce8af935400b5a36f51256656c2bc2faeb1 11519 packages/avatars/assets/profiles/animated/chestnut-fringe.svg
81f2896e8804c37eb368ec06d04c58607216b65c 11213 packages/avatars/assets/profiles/animated/combed-side-part.svg
740e89355b22568db04c1c168071141b6fc410aa 10600 packages/avatars/assets/profiles/animated/copper-side-part.svg
02f4e8f13ea8ba5380f698fe2b689c07e0456bcd 10397 packages/avatars/assets/profiles/animated/crown-tuft.svg
b86ec45b0efc5c164405f0d3db21c1dd3e41a70c 11215 packages/avatars/assets/profiles/animated/felt-fedora.svg
e8b5d3851dc255797d2afef6938f4069eeafd5ad 10492 packages/avatars/assets/profiles/animated/first-curl.svg
f56912a62599d92cc8d7ceb238b420572c2e6c5e 10885 packages/avatars/assets/profiles/animated/flat-top.svg
d5f46df4c1d1f33c7a499c9bbf710c851b786c92 10608 packages/avatars/assets/profiles/animated/floppy-dog.svg
23d0f44587af198aec01d9007e10fa6fbf535f62 10624 packages/avatars/assets/profiles/animated/flower-bob.svg
cb8b40318869e1fa555512b3a064fc4dc82cc8f1 11448 packages/avatars/assets/profiles/animated/golden-quiff.svg
1b653422c2b3f3d9bab62f73ed8aa88e8001ed4d 11450 packages/avatars/assets/profiles/animated/green-helmet.svg
d728cbf6dbfc4c15b4049baaad954b81f3b5bfdd 10874 packages/avatars/assets/profiles/animated/grey-ball-cap.svg
86609a337002d3ee6ed06b1c09841fd347d2ab08 10356 packages/avatars/assets/profiles/animated/hero-side-part.svg
16f3665532c0eadd958f13d5af42ff0610ca1ab2 10740 packages/avatars/assets/profiles/animated/hero-yellow-band.svg
a1c0ad190d19132821e9c13dd24b740111b1b9fb 10579 packages/avatars/assets/profiles/animated/notched-fringe.svg
0c065b242595db4883fb375ba975d5415e468139 10513 packages/avatars/assets/profiles/animated/rolled-quiff.svg
a03b33e231c2d28d95aed587ef323cba8679d161 10946 packages/avatars/assets/profiles/animated/round-frames.svg
c41b195f72de05501d3ca38c294caaeb85a338e2 10419 packages/avatars/assets/profiles/animated/scalloped-bob.svg
2147a7665f8b76b4be8f7de72db2b73de108d5b5 10702 packages/avatars/assets/profiles/animated/silver-bun.svg
62fbe5ab4a095732c9b0c5e970862f32c823ee86 10815 packages/avatars/assets/profiles/animated/square-frames.svg
72da681e97225581e9a543d85ac78a699b7c0711 11168 packages/avatars/assets/profiles/animated/swept-bun.svg
b6b844631d6503b25d6dc93cf19d3c76b5f7e574 10488 packages/avatars/assets/profiles/animated/tabby-cat.svg
7e8a518cdc0a538e023c04862c5bd97eab3ef006 10964 packages/avatars/assets/profiles/animated/temple-comb.svg
b0ba081618a92baa7e29733a95e41c69e27d6481 10432 packages/avatars/assets/profiles/animated/victory-roll.svg
b70f26b2c8aa1c20b342a7a61851a6938e2484d1 10295 packages/avatars/assets/profiles/animated/warm-receding.svg
8c917ba2d74c5c54c2e5b0d57328ef947ac608f9 11259 packages/avatars/assets/profiles/animated/yellow-bow.svg
01b63cd2d0bbbb48b828c18d05c2c22b99dc570b 10758 packages/avatars/assets/profiles/animated/yellow-hard-hat.svg
a72bc2c47d0d98d38045371077e932a71ec5acfe 1674 packages/avatars/assets/profiles/still/bald-moustache.svg
b18705279da00696cefcd275bccfff593a8e8288 1831 packages/avatars/assets/profiles/still/blue-boater.svg
372e27e43b5fac39d9ca447729d78686c7105c13 1535 packages/avatars/assets/profiles/still/blue-visor.svg
b7876b5452c679cf064bf993f8f4c7a78ac18d52 1541 packages/avatars/assets/profiles/still/brush-pompadour.svg
6596c0074e00288ac8043255cc1c07c9e32ea4ff 1383 packages/avatars/assets/profiles/still/charcoal-fade.svg
b4d62a4af3135195cff20ec06f9d892c66a6ff34 2325 packages/avatars/assets/profiles/still/chestnut-fringe.svg
b5d1e3bb74a3bffb70223d8a9eaee91e7207ea2d 1763 packages/avatars/assets/profiles/still/combed-side-part.svg
d53ca0b07a3d1ce1fdd417b50c468f26d7885058 1381 packages/avatars/assets/profiles/still/copper-side-part.svg
165f4168dd7128506fabea28df9eb08786a6ca87 1483 packages/avatars/assets/profiles/still/crown-tuft.svg
ac20497b6b317cb8f1617a8cc4c34c96a1ab24de 1707 packages/avatars/assets/profiles/still/felt-fedora.svg
995ee3799c645b994b203bfd341b6bdf6b11b668 1411 packages/avatars/assets/profiles/still/first-curl.svg
2780de28e29bc4f3fa76e9cc55e3e8f2476c79ea 1446 packages/avatars/assets/profiles/still/flat-top.svg
f5fdbefc3a3813b4c09ff27e901f039fce2d93cb 1377 packages/avatars/assets/profiles/still/floppy-dog.svg
d50652e810bfa9acac2fa99740998196b135573d 1543 packages/avatars/assets/profiles/still/flower-bob.svg
a4ea63ac37ff208d2efc1c5b836951c1adcd94d7 2321 packages/avatars/assets/profiles/still/golden-quiff.svg
46881d029259718060a8a22034c5f6f93fd61e68 2323 packages/avatars/assets/profiles/still/green-helmet.svg
0c4f9f955053d67c9e258e40c962130da6fd4679 1726 packages/avatars/assets/profiles/still/grey-ball-cap.svg
37c35668aa126f27a21471331b1da321d1aa4942 1185 packages/avatars/assets/profiles/still/hero-side-part.svg
f3090308551513e22003ade72e6c5edc2ec2bf79 1521 packages/avatars/assets/profiles/still/hero-yellow-band.svg
45f84b9fee3f0cc77f9870fd899451408d220c12 1406 packages/avatars/assets/profiles/still/notched-fringe.svg
d757ad36005f259528dab92692a1a559efbcfbec 1386 packages/avatars/assets/profiles/still/rolled-quiff.svg
f3412a26d26328ba85567a554ce5c2bf17953040 1970 packages/avatars/assets/profiles/still/round-frames.svg
39ec8f01a3948fc616b2c7e918bcfe42621b254f 1271 packages/avatars/assets/profiles/still/scalloped-bob.svg
99ea9516968f61ebe8a1a9ebda42cf4567fa97e3 1832 packages/avatars/assets/profiles/still/silver-bun.svg
018fd75119860a3dd329f8645844def49d271e0a 1817 packages/avatars/assets/profiles/still/square-frames.svg
0560903777b6871205e96e0fc873b79a60115c01 2258 packages/avatars/assets/profiles/still/swept-bun.svg
f15f89530adbe58485f9c1a1ed1f42d048f358cc 1665 packages/avatars/assets/profiles/still/tabby-cat.svg
0566652dd4bdc38e2ee9a54d2d334c783e71c8cd 1624 packages/avatars/assets/profiles/still/temple-comb.svg
d4a55458764efbb41900d89cd7f26ebd485a4f69 1305 packages/avatars/assets/profiles/still/victory-roll.svg
806cd94bd1dd956a619b6ff63b47dc4ae3c75ce8 1341 packages/avatars/assets/profiles/still/warm-receding.svg
ea50f3278667f425c830216487f6f719cb4cd71b 1774 packages/avatars/assets/profiles/still/yellow-bow.svg
bd48b3f3adf1989d37b928a87bbcf688bc2dd1fe 1562 packages/avatars/assets/profiles/still/yellow-hard-hat.svg
f2869734614256f23d60b05997c955bc03d61b6c 2459 packages/avatars/assets/stamps/animated/beaming.svg
724b28a40a1aa4972168bd6271d19ea358c23955 2540 packages/avatars/assets/stamps/animated/bluffing.svg
0cf5d4187e231baeab953d2ce106f8d1dda6370a 2733 packages/avatars/assets/stamps/animated/deadpan.svg
967322c98b92223962890179e422820847241308 2961 packages/avatars/assets/stamps/animated/delighted.svg
a74ebcc2a976b7d9bc7e98a1b2d3b4e60382f064 2678 packages/avatars/assets/stamps/animated/dissociate.svg
4033ce0da67c95ff007ea0be5e6e6d2ea32692ff 2716 packages/avatars/assets/stamps/animated/drowsy.svg
c138b46289be8dcf31312535c2c555ee9223aed3 2448 packages/avatars/assets/stamps/animated/fuming.svg
bbe04d3b4a4dec405a18fefbcdae7ba363098261 3454 packages/avatars/assets/stamps/animated/processing.svg
d26d25357881ae7a275a9f667f097e03dbaeb71a 2303 packages/avatars/assets/stamps/animated/shades.svg
817c7d0249878f6051f3c7610042c870cef44771 2490 packages/avatars/assets/stamps/animated/side-eye.svg
19924cd56c0afe1e767e9bc5c5764948fee887c8 2840 packages/avatars/assets/stamps/animated/smirk.svg
a050ed93a89b25ea94e96c32527b72f467065772 2523 packages/avatars/assets/stamps/animated/startled.svg
f8d28b3ac66c0171b7586d0edff1d77b2f5f4dea 2524 packages/avatars/assets/stamps/animated/stifled-laugh.svg
6029da9bb63d6778dfd7dc57dde27cf8a570f89a 3277 packages/avatars/assets/stamps/animated/teary.svg
fe63cb92985ff8ead62231524586297eed2b607d 3097 packages/avatars/assets/stamps/animated/under-review.svg
884114a0637d1b3529554277cf9dd1f970058ea2 2713 packages/avatars/assets/stamps/animated/wink.svg
bcc1c6663d9f95265673f1f67e589dd48185e6d9 1369 packages/avatars/assets/stamps/still/beaming.svg
0651a9c03803b90e7f91e6ae72aae646b1a06283 1390 packages/avatars/assets/stamps/still/bluffing.svg
ab9c1081d59e1bc987de7ff0c711435d358536d3 1349 packages/avatars/assets/stamps/still/deadpan.svg
b96b3f38f5112734a1d23f2adf2216af0a7aa88b 1387 packages/avatars/assets/stamps/still/delighted.svg
9ece3977f78dbcdb61fd7a9e50a18ca6463391c5 1370 packages/avatars/assets/stamps/still/dissociate.svg
26ce9eacccaf86f07dad19f3af7792ce2d996bab 1367 packages/avatars/assets/stamps/still/drowsy.svg
e2a26b1f9a5c1374a061733c7efbd264a731ca95 1346 packages/avatars/assets/stamps/still/fuming.svg
05afce57e2e0472a687e0d16a678c37a84103b9b 1474 packages/avatars/assets/stamps/still/processing.svg
d42fd9c5ee39fa299e1982c989010ef44584ff08 1299 packages/avatars/assets/stamps/still/shades.svg
7345692436beb85527ca4c66d468930c925d0b63 1424 packages/avatars/assets/stamps/still/side-eye.svg
c588f57f7ae944171f0b0da4e6e279c14d053af3 1350 packages/avatars/assets/stamps/still/smirk.svg
20737bef1a162ebfb5c4a1106d7decbc6f6cd9de 1377 packages/avatars/assets/stamps/still/startled.svg
da97f43ff468540d25a7ad77ca3de6654e54f636 1387 packages/avatars/assets/stamps/still/stifled-laugh.svg
07f9a94082f0be4f844a8c208af92d92aeaa8e0f 1423 packages/avatars/assets/stamps/still/teary.svg
38e737368a42c494cffde0d6066eee31f3e676b8 1379 packages/avatars/assets/stamps/still/under-review.svg
e4f72341a3fccee48bb38735749de23481d1903b 1332 packages/avatars/assets/stamps/still/wink.svg
6b5d9aa799647680b46e8b5bec3ae9d7c7aa1b4f 28776 packages/avatars/catalog.json
04b11dabd98297f05e602cf111561df06b200ac0 3026 packages/avatars/package.json
d116f9155516bbfe393510c1be267f7111f706fd 1490 packages/avatars/scripts/build-styles.mjs
b0af1e1f425c7cf2295e8118bb2147ae47175bab 23311 packages/avatars/scripts/compile-art.mjs
97ed1fea7a53a7d47fbd514ab065405d288043e8 34460 packages/avatars/scripts/verify.mjs
ec9df6c71f06244e008473c3d0e5db5583d765c6 2154 packages/avatars/src/blocks.tsx
69205ccbc4b41bfc97688a92241b228fa3842577 2131 packages/avatars/src/bloom.tsx
405e71932a40b7a1b0a2a1efe13b4e24eda29392 2340 packages/avatars/src/core.ts
f347de06cdb97a223b521055074a0d5230ef3bfc 2180 packages/avatars/src/doodles.tsx
59158fffe0e7c7f3fb8f987b57a4d1446fb4ea7e 38160 packages/avatars/src/engine.ts
2a3dac110d2791a8897cd36b70d2f10680dc4f9d 51407 packages/avatars/src/generated/blocks.ts
c22e61e0198b370f06359981180ccb12bc774e9a 42564 packages/avatars/src/generated/bloom.ts
f98fa76cc9ab8e42c13f8f3382a0db2087c9e53d 107847 packages/avatars/src/generated/doodles.ts
b5f4197e639df4275bdc3bd181bb604e88624d73 856 packages/avatars/src/generated/index.ts
a4d530e713aefe1a31c2f404a8fee65796eea1f8 52608 packages/avatars/src/generated/pixels.ts
57ac5246881af995a287f36240ac6535e0a4e309 6302 packages/avatars/src/generated/profile-reactions.ts
98ed978da5a0e44b442671a616c4a4af10cbc0fb 120944 packages/avatars/src/generated/profiles.ts
3f4a39c51fc8d8280a3972513090cc7c0f37079f 31567 packages/avatars/src/generated/stamps.ts
79a7c27fdc9b1c0223db4ea04222a549a6a17935 4091 packages/avatars/src/generated/types.ts
52070e361b05499c23255fd3f9d0bebe7e872a7a 1839 packages/avatars/src/index.tsx
76baff29de020f6fc58e249e5761e021305ff579 7027 packages/avatars/src/palettes.ts
aea7179afe2f6242dbd1dd37e306f46461a6fbbf 1893 packages/avatars/src/pixels.tsx
0b482eeda1a53880eb046c66ea81b54e4123d2f5 2306 packages/avatars/src/profiles.tsx
555c95276b15fcf561aa76fae1291a3f473f1438 7115 packages/avatars/src/react/avatar-group.tsx
5cb433f7d2675b4778b9e9bb0c7ab9a3eb3f5bcc 12077 packages/avatars/src/react/avatar-renderer.tsx
3ae0b1e975c32aa3d41b257b81500759ae12451b 975 packages/avatars/src/react/config.tsx
a2b4bc70888350d294811dd118ac5a622034ff2b 4131 packages/avatars/src/react/shared.ts
173c32e7a54ff87dcad84eb6965fab27de615e11 6325 packages/avatars/src/react/static-avatar.tsx
c842812dde4ef185d07b38d3583ba38abb1200b0 1620 packages/avatars/src/react/style-registry.ts
1bd9eecaf2faeb0b1a75f51b1947986e6aaee371 1259 packages/avatars/src/seasons/art.ts
8f5e50afed1ecef2684f7388c0664f33b14da125 2281 packages/avatars/src/seasons/blocks.ts
8220e8ba2cb8ea616162ac8800f22d216041b567 1300 packages/avatars/src/seasons/bloom.ts
0d36a41873872ccfd99f4a627867d54b1f5281fa 647 packages/avatars/src/seasons/calendar.ts
c7ab67a500fcdd517fd07da84171e595fabccabd 1138 packages/avatars/src/seasons/clock.ts
0183f59aaa52c0c53341571ae8fc41d83dde7245 1390 packages/avatars/src/seasons/doodles.ts
9740b8251a4f8bbe90a235b21c4e5975bebee5a9 5341 packages/avatars/src/seasons/pixels.ts
9215782d734498bc06a0523d6c05bd5c29c4260e 1332 packages/avatars/src/seasons/profiles.ts
802742cadc4c521d4e94492d2e743811174efded 8140 packages/avatars/src/seasons/stamps.ts
cbcb1639ab672d09cbd6d84b28d1f8410729514b 4356 packages/avatars/src/server.tsx
9bf99d0ca6fe43302e889c149fa9022ad79ae352 1893 packages/avatars/src/stamps.tsx
4a9b7ff6b3e188581ea2281e9a99bf666356bc89 12987 packages/avatars/src/web.ts
1061cde5d72af4d67fef543b7ddcf3073cd84a10 169 packages/avatars/src/web/register.ts
d87558e25f01a5cf1fcaf1f22b8a31a3b7abbc2d 505 packages/avatars/tsconfig.json
fcf7142882c896747ded65a09c84a74b7b60f197 8719 public/library-kitchen-garden.svg
2fe7ac8f8903e0432b75c1456e69f4cf356cd779 11093 public/react-wildflowers.svg
20e5c44f29c462281e2d7d9ec30e37c848175aa3 52058 public/snow-left.webp
46e66e576a6d2837362f9977820300d1c644739c 26424 public/snow-right.webp
6eccabd3c18285fb7cc7796fd12c54bf43de9d62 1064 public/snowdrift.svg
7cfa6b9c8e49522db49bdbbe123780bd2a8c53e0 3177 public/sounds/copy-confirm.mp3
4bd887e687902780f7df35ac5130feb2813a76cf 8089 public/sounds/ice-crack.mp3
37000d555f49444071b4546ae0fdad0f52670a48 11029 public/sponsor-cottage-garden.svg
cdbe5dd7d797a12c1221ca9a895cfe121666b482 748 public/talvess-logo.svg
40c344afbfa52ca5729ed5447b3de41f378b0b5d 20125 public/wall-of-fame/alaymanguy.jpg
2e09a0838a9cd07f1692d2631d30f0e20139fe9d 13364 public/wall-of-fame/bhushan4work.jpg
444e88df3aa8ff2369a707b04f3cf6e56a6d7ee7 25361 public/wall-of-fame/codewarnab.jpg
502349d3aba5a2c5ca587d3f8d4b6818bf711683 28949 public/wall-of-fame/nil_phy_dreamer.jpg
fac737efd2263fb2cd3319817a82e52abb3f9def 40272 public/wall-of-fame/rachitthakur146.jpg
790efc7a9cccb0589f17cf089298711379ebccd2 30849 public/wall-of-fame/radiumcoders.jpg
a79d34ac5250d6960cc71840c771f67d30bff3ce 2654 public/wall-of-fame/subhanhq.jpg
e0bb88c00c459c23b3c4107892f3de61b41efb4d 4500 public/wall-of-fame/uiinspoo.jpg
e9d60cfa974d668db4713f5077c396f65a498fe7 4049 public/winkfold-logo.svg
c8ca61a95328073be3d77d0792eee49bcbbf5fb6 3625 scripts/prepare-art.mjs
59ae81acae9608f67818ed02676bd3f3eb0b33bb 54464 scripts/verify-library-session.mjs
9277ce088d4cec4d204361f83d7f254a88e3c11d 698 tsconfig.json

## Verification gates

- Import and blob comparison: PASS. Independent Git tree comparison: 400/400 matching original blob SHA, zero mismatches (three upstream .github paths relocated). Baseline commit d9682b8013df6d940f1331424f067d33f25a30b6.
- npm ci, production build, typecheck, lint, package tests, local browser test: PASS. Build compiled 118 avatars and generated 27/27 static pages; browser test verified session, inspector, PNG and ZIP. npm audit during install reported zero vulnerabilities.
- Production source map probe: executed; 14 adjacent maps HTTP 403, no maps recovered. Probe is bounded to initially linked assets. Deep parity workflow added for recursive chunk references and local build SHA-256 comparison.
- Visual and behavioral parity: HOLD.
- No guessed app modules were created.

## CI evidence

- https://github.com/amediateam/web_design_02/actions/runs/49255369804 — import, initial probe and verification all successful.
- https://github.com/amediateam/web_design_02/actions/runs/49255369804/artifacts/16735172242 — production probe artifact.
- Production visual equivalence remains HOLD; do not interpret 400/400 upstream blobs as deployed version parity.

## Deep production parity audit — completed

- Run: https://github.com/amediateam/web_design_02/actions/runs/49255732749
- Artifact: https://github.com/amediateam/web_design_02/actions/runs/49255732749/artifacts/16734884586
- 12 URL strings returned HTTP 200, representing 11 distinct paths (root listed with and without slash).
- 20 JS + 11 CSS unique public chunks recovered by bounded static-reference traversal; queue exhausted. This is not proof of full runtime lazy-chunk coverage.
- 24/31 chunks match a locally rebuilt asset byte-for-byte (SHA-256); 7 have no exact local match. 36 local JS/CSS assets total. Difference causes are unverified.
- 31 adjacent source maps returned HTTP 403 across both runs, no valid source maps or inline references found. No access control bypass attempted.
- Visual parity and exact production deployment revision remain HOLD. Checkout routes and live payments were not tested.

### Exact production chunk to local build matches

| Production file | Local build file |
|---|---|
| `3p2bg0blx7h5j.js` | `.next/static/chunks/1oyrxi90x4jw8.js` |
| `26vkgdozy02_c.js` | `.next/static/chunks/0fradza86icui.js` |
| `1q2sde2rvc0la.css` | `.next/static/chunks/1m83lge7xp4u6.css` |
| `turbopack-19dr8k-3m82lf.js` | `.next/static/chunks/turbopack-2lihmh2pdnr2x.js` |
| `36myozxih_714.js` | `.next/static/chunks/12zzghlqdi8c5.js` |
| `0aqzghdjnw_3v.css` | `.next/static/chunks/0jbcc6q85ixyw.css` |
| `2z6n81chw9yez.js` | `.next/static/chunks/2mq-pu4_mzyzw.js` |
| `0c0hxoamwjsbw.js` | `.next/static/chunks/0cz1d0mv5g_q7.js` |
| `148w8ed_3yn85.css` | `.next/static/chunks/2mib0c9zkcx2d.css` |
| `0q8gq7-x7qz6u.js` | `.next/static/chunks/3znbas9haog-x.js` |
| `3u92gy5ck8eg0.js` | `.next/static/chunks/3mu-3zq9bwfi-.js` |
| `3qc0hjy2vkxxd.js` | `.next/static/chunks/2x6hy3he2-4nq.js` |
| `264-smbhlaim0.css` | `.next/static/chunks/44a4mc5pai7vb.css` |
| `2db8mn5bwrsoj.css` | `.next/static/chunks/0cflo0big_55d.css` |
| `33w4ooi5dipgr.js` | `.next/static/chunks/37xbc2w_72td8.js` |
| `31gd1ypngn4g2.js` | `.next/static/chunks/1pz_nkrobr9w3.js` |
| `16rf4mjerobou.css` | `.next/static/chunks/43pqgmj2huqhv.css` |
| `0wwj_0--1ypus.css` | `.next/static/chunks/1_-s_wsi8b2yb.css` |
| `39pbp-nsimtb_.js` | `.next/static/chunks/2e-70u0y7ath3.js` |
| `3q_kgnaq8n4o3.js` | `.next/static/chunks/0fom8odsqe2g6.js` |
| `0m6w_kq7f35rs.css` | `.next/static/chunks/2s19defq0tcs5.css` |
| `3efif-2v4gmb-.css` | `.next/static/chunks/1of3gnsk4w5oe.css` |
| `2bj6xx01x9yl6.js` | `.next/static/chunks/1x_7407rscsbm.js` |
| `3wtm4ms0c036w.js` | `.next/static/chunks/1r-g0n03izg6r.js` |
