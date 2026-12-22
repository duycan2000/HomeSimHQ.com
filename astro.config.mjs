// @ts-check
import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";
import pendingLinks from "./src/integrations/pending-links.mjs";

export default defineConfig({
  site: "https://www.homesimhq.com",
  trailingSlash: "always",
  build: { format: "directory" },
  integrations: [sitemap(), pendingLinks()],
});
