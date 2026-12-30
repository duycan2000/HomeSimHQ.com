// @ts-check
import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";
import { readdirSync, readFileSync } from "node:fs";
import pendingLinks from "./src/integrations/pending-links.mjs";

// lastmod per page from the content JSON, so crawlers and AI engines see real update dates
const DIR = "./src/content/pages";
const LASTMOD = Object.fromEntries(
  readdirSync(DIR).filter((f) => f.endsWith(".json")).map((f) => {
    const d = JSON.parse(readFileSync(`${DIR}/${f}`, "utf8"));
    return [d.url, d.updated];
  })
);

export default defineConfig({
  site: "https://www.homesimhq.com",
  trailingSlash: "always",
  build: { format: "directory" },
  integrations: [
    sitemap({
      filter: (page) => !page.includes("/404"),
      serialize(item) {
        const path = new URL(item.url).pathname;
        if (LASTMOD[path]) item.lastmod = new Date(LASTMOD[path]).toISOString();
        return item;
      },
    }),
    pendingLinks(),
  ],
});
