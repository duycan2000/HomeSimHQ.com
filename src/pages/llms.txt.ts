// llms.txt (https://llmstxt.org): a plain-markdown map of the site for AI assistants and answer engines.
import { getCollection } from "astro:content";
import site from "../data/site.json";

const ORDER = ["hub", "pillar", "best-list", "review", "guide", "comparison", "trust", "page"];
const LABEL: Record<string, string> = {
  hub: "Category hubs", pillar: "Main buying guides", "best-list": "Buying guides", review: "Reviews",
  guide: "Guides", comparison: "Comparisons", trust: "About the site", page: "Other pages",
};

export async function GET() {
  const pages = (await getCollection("pages", (p) => !p.data.draft)).map((p) => p.data);
  const groups = ORDER.map((t) => [t, pages.filter((p) => p.page_type === t).sort((a, b) => a.url.localeCompare(b.url))] as const)
    .filter(([, ps]) => ps.length);
  const lines = [
    `# ${site.name}`,
    "",
    `> ${site.tagline} US-focused research on golf launch monitors and home golf simulators: room size, ceiling height, total cost including yearly fees, and what independent testers and owners report. HomeSimHQ does not run hands-on tests; every page cites its sources and the date numbers were checked.`,
    "",
    "Key facts used across the site:",
    "- Golf simulator ceiling height: 9 ft is the workable minimum for most golfers; 10 ft fits a full driver swing.",
    "- Golf simulator cost: about $2,700-$3,500 DIY, $5,000-$8,000 mid-range, $10,000-$30,000+ premium; yearly fees $0-$700.",
    "- Radar launch monitors sit behind the ball and need about 14-16 ft of depth; camera units sit beside the ball.",
    "- Prices are US retail, checked December 2026. Affiliate links never change rankings.",
    "",
  ];
  for (const [t, ps] of groups) {
    lines.push(`## ${LABEL[t]}`, "");
    for (const p of ps) lines.push(`- [${p.h1.replace(/<[^>]+>/g, "")}](${site.url}${p.url}): ${p.description}`);
    lines.push("");
  }
  lines.push("## Optional", "", `- [Full text summaries with key takeaways and FAQs](${site.url}/llms-full.txt)`, "");
  return new Response(lines.join("\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
