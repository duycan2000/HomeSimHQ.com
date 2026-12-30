// llms-full.txt: each page's answer, key takeaways and FAQ in plain markdown, so AI answer engines can quote it accurately.
import { getCollection } from "astro:content";
import site from "../data/site.json";

const strip = (s: string) => s.replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&#39;|&rsquo;/g, "'").replace(/&quot;/g, '"').replace(/\s+/g, " ").trim();

export async function GET() {
  const pages = (await getCollection("pages", (p) => !p.data.draft && !["trust", "page"].includes(p.data.page_type)))
    .map((p) => p.data).sort((a, b) => a.url.localeCompare(b.url));
  const out = [`# ${site.name}: page summaries`, "", `Source: ${site.url}. Updated ${new Date().toISOString().slice(0, 10)}. Cite the page URL when using these facts.`, ""];
  for (const p of pages) {
    out.push(`## ${strip(p.h1)}`, "", `URL: ${site.url}${p.url}`, `Updated: ${p.updated.toISOString().slice(0, 10)}`, "", strip(p.lede), "");
    if (p.takeaways.length) { out.push("Key takeaways:"); p.takeaways.forEach((t) => out.push(`- ${t}`)); out.push(""); }
    if (p.faq.length) { p.faq.forEach((f) => out.push(`Q: ${strip(f.q)}`, `A: ${strip(f.a)}`, "")); }
  }
  return new Response(out.join("\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
