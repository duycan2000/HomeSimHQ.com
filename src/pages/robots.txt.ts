// Demo builds (no PUBLIC_INDEXABLE=true) block all crawlers so the workers.dev preview is never indexed.
// When the real domain is live, set PUBLIC_INDEXABLE=true in the Cloudflare build variables.
// GEO: search and AI answer crawlers are allowed by name so AI platforms can read and cite the site.
const indexable = import.meta.env.PUBLIC_INDEXABLE === "true";
const AI_BOTS = [
  "Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User",
  "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
  "Applebot", "Applebot-Extended", "DuckAssistBot", "Amazonbot", "meta-externalagent",
];
export function GET() {
  const allow = AI_BOTS.map((b) => `User-agent: ${b}\nAllow: /\nDisallow: /go/\n`).join("\n");
  const body = indexable
    ? `${allow}\nUser-agent: *\nAllow: /\nDisallow: /go/\n\nSitemap: https://www.homesimhq.com/sitemap-index.xml\n# AI summary of the site: https://www.homesimhq.com/llms.txt\n`
    : `User-agent: *\nDisallow: /\n`;
  return new Response(body, { headers: { "Content-Type": "text/plain" } });
}
