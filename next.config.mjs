import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

// Type generation can run before the app's prepare-art step.
const versionFile = new URL("./public/art/version.txt", import.meta.url);
const artVersion = existsSync(versionFile) ? readFileSync(versionFile, "utf8").trim() : "";

const nextConfig = {
  devIndicators: false,
  poweredByHeader: false,
  serverExternalPackages: ["@resvg/resvg-js"],
  turbopack: { root: fileURLToPath(new URL(".", import.meta.url)) },
  env: { WINKFOLD_ART_QUERY: artVersion ? `?v=${artVersion}` : "" },
  async headers() {
    const securityHeaders = [
      { key: "X-Content-Type-Options", value: "nosniff" },
      { key: "X-Frame-Options", value: "DENY" },
      { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
      { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=(), payment=()" },
    ];
    if (process.env.NODE_ENV === "production") securityHeaders.push({ key: "Content-Security-Policy", value: "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self' https://api.github.com; worker-src 'self' blob:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'" });
    if (process.env.NEXT_PUBLIC_SITE_URL?.startsWith("https://")) securityHeaders.push({ key: "Strict-Transport-Security", value: "max-age=31536000" });
    const rules = [{ source: "/((?!api/avatar|art/).*)", headers: securityHeaders }];
    if (!artVersion) return rules;
    return [...rules, {
      source: "/art/:pack/:edition/:slug.svg",
      has: [{ type: "query", key: "v", value: artVersion }],
      headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }],
    }];
  },
  async redirects() {
    return [{ source: "/react", destination: "/docs", permanent: true }];
  },
};

export default nextConfig;
