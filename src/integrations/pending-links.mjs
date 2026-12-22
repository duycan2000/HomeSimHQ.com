// After build: internal links to pages that are not built yet become plain text (<span class="soon">),
// so nothing 404s. When the target page is published, the next build turns them back into links.
import { readdir, readFile, writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import path from "node:path";
import go from "../data/go.json" with { type: "json" };

async function walk(dir) {
  const out = [];
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...(await walk(p)));
    else if (e.name.endsWith(".html")) out.push(p);
  }
  return out;
}

export default function pendingLinks() {
  return {
    name: "pending-links",
    hooks: {
      "astro:build:done": async ({ dir, logger }) => {
        const root = fileURLToPath(dir);
        const files = await walk(root);
        const live = new Set(
          files.map((f) => "/" + path.relative(root, f).replace(/\\/g, "/").replace(/index\.html$/, "").replace(/\.html$/, "/"))
        );
        const pending = new Map();
        let verify = 0;
        const re = /<a\b([^>]*?)\shref="(\/[^"#?]*)([#?][^"]*)?"([^>]*)>([\s\S]*?)<\/a>/g;
        for (const f of files) {
          const html = await readFile(f, "utf8");
          verify += (html.match(/class="verify"/g) || []).length;
          const next = html.replace(re, (m, a1, href, frag, a2, inner) => {
            const target = href.endsWith("/") ? href : href + "/";
            if (live.has(target) || href.startsWith("/go/") || /\.[a-z0-9]+$/i.test(href)) return m;
            pending.set(target, (pending.get(target) || 0) + 1);
            let attrs = (a1 + a2).replace(/\s(rel|target)="[^"]*"/g, "");
            attrs = /\sclass="/.test(attrs) ? attrs.replace(/\sclass="([^"]*)"/, ' class="$1 soon"') : attrs + ' class="soon"';
            return `<span${attrs}>${inner}</span>`;
          });
          if (next !== html) await writeFile(f, next);
        }
        // Cloudflare static-assets redirects for buy buttons: /go/<slug>/ -> product page (302)
        const lines = Object.entries(go).filter(([k]) => !k.startsWith("_")).flatMap(([k, v]) => [`/go/${k}/ ${v} 302`, `/go/${k} ${v} 302`]);
        await writeFile(path.join(root, "_redirects"), lines.join("\n") + "\n");
        logger.info(`${live.size} pages built; ${pending.size} linked pages not published yet (rendered as text).`);
        if (verify) logger.warn(`${verify} "CẦN XÁC NHẬN" flags still on built pages. Resolve before going live.`);
      },
    },
  };
}
