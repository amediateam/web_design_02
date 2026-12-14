# Independent deployment runbook (V4, no deployment executed)

## Release authorization

This is an MIT-derived recovery branch. Preserve LICENSE, NOTICE and author attribution. The original source baseline is pinned to d9682b8013df6d940f1331424f067d33f25a30b6. Do not represent this fork as the original service. Independent public release requires approval of domain, brand, photos/third-party artwork, sponsor content, privacy notices, and an accountable operator. No approval or deployment credentials are assumed.

## Local preview

Use Node.js 22, npm and the committed lockfile:
```sh
npm ci
cp .env.example .env.local
npm run build
npm run start -- --hostname 127.0.0.1
```

Local preview is noindex; robots disallow all and sitemap is empty. Do not rely on robots for access control: require authentication or network restrictions for externally reachable previews. The app uses the chosen canonical origin at build time, not the HTTP Host header. Do not use the upstream domain.

## Independent HTTPS production (instructions only)

1. Provision a separately owned domain and TLS termination. Set NEXT_PUBLIC_SITE_URL to its HTTPS origin (no path/query/credentials). Keep NEXT_PUBLIC_SITE_INDEXABLE=false during preview; set true only after approval, rebuild, and verify canonical, robots, sitemap and checkout noindex.
2. Use a Node 22 runtime and a reproducible npm ci + npm run build. Serve npm run start behind the TLS reverse proxy. The generated art is materialized at build time. Keep immutable assets cacheable and do not cache payment responses.
3. Verify CSP, frame denial, nosniff, referrer, permissions and HSTS at the actual HTTPS edge. The current CSP allows inline script/style for Next.js hydration and theme/style attributes; it does not permit unsafe-eval in production. This is a pragmatic compatibility policy, not nonce-based strict CSP. Test a stronger policy separately. HSTS is enabled for configured HTTPS origins; do not enable includeSubDomains/preload until independently approved.
4. Set environment variables via the hosting secret store, not Git or NEXT_PUBLIC_* (except the two nonsecret site settings). Do not reuse original analytics tracking IDs, payment product IDs or tokens. V4 removes upstream analytics scripts; add consent-aware independent analytics only after review.
5. Payment stays unavailable without separately owned credentials and a valid independent SPONSOR_GITHUB_REPOSITORY. Provision a private, owned booking repo with sponsor-bookings branch and appropriate schema after review, and a least-privileged token limited to that repository. Match SPONSOR_SITE_URL to the chosen origin. Use test-mode product IDs for all seven placements and sandbox webhook credentials; never populate original product IDs. Verify signature rejection, replay/idempotency, collision/refund cases and data retention using a sandbox/mock provider before any live approval. No payment or booking operations have been performed here.
6. Add deployment-level rate limiting, monitoring, backup and rollback; document the accountable operator. Verify accessibility manually (keyboard, screen reader, touch) and actual Safari/iOS. Complete release gate review before public access or merging.

## Rollback and evidence

Use immutable release SHA and keep prior build artifacts. V1-V3 are untouched; V4 is an explicit maintenance fork with intentional differences in accessibility, metadata, header/security and performance behavior. See RECOVERY_V4.md and recovery/acceptance-gates-v4.json for measured gates. No workflow in V4 deploys or publishes packages.
