// Demo builds (no PUBLIC_INDEXABLE=true) block all crawlers so the workers.dev preview is never indexed.
// When the real domain is live, set PUBLIC_INDEXABLE=true in the Cloudflare build variables.
const indexable = import.meta.env.PUBLIC_INDEXABLE === "true";
export function GET() {
  const body = indexable
    ? `User-agent: *\nAllow: /\n\n# AI crawlers are allowed on purpose (GEO): GPTBot, ClaudeBot, PerplexityBot, Google-Extended\nSitemap: https://www.homesimhq.com/sitemap-index.xml\n`
    : `User-agent: *\nDisallow: /\n`;
  return new Response(body, { headers: { "Content-Type": "text/plain" } });
}
