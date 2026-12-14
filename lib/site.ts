const configuredOrigin = process.env.NEXT_PUBLIC_SITE_URL?.trim();
function resolveSiteOrigin(value: string | undefined): string {
  if (!value) return "http://localhost:3000";
  const url = new URL(value);
  if (url.username || url.password || url.pathname !== "/" || url.search || url.hash ||
      (url.protocol !== "https:" && !(url.protocol === "http:" && ["localhost", "127.0.0.1"].includes(url.hostname)))) {
    throw new Error("NEXT_PUBLIC_SITE_URL must be an HTTPS origin (or local HTTP origin)");
  }
  return url.origin;
}
export const SITE_URL = resolveSiteOrigin(configuredOrigin);
export const SITE_INDEXABLE = SITE_URL.startsWith("https://") && process.env.NEXT_PUBLIC_SITE_INDEXABLE === "true";
export const SITE_NAME = "Winkfold";
export const GITHUB_URL = "https://github.com/adityakodez/winkfold";
export const NPM_URL = "https://www.npmjs.com/package/@winkfold/avatars";
export const X_HANDLE = "@AdiKodez";
export const X_URL = "https://x.com/AdiKodez";
export const AUTHOR_NAME = "Aditya";
export const AUTHOR_URL = "https://github.com/adityakodez";
export const LAST_CONTENT_UPDATE = "2026-12-14";
