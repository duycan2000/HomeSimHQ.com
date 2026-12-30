// Every non-home page (hubs, buying guides, reviews, guides, trust pages) is one JSON file in src/content/pages.
// Files are generated from the research pipeline; see README.md. Body fields hold trusted HTML written by us.
import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const pages = defineCollection({
  loader: glob({ pattern: "*.json", base: "./src/content/pages" }),
  schema: z.object({
    url: z.string().regex(/^\/.+\/$/),
    title: z.string().max(65),
    description: z.string().min(120).max(165),
    h1: z.string(),
    lede: z.string(),
    page_type: z.string(),
    primary_keyword: z.string().default(""),
    crumbs: z.array(z.object({ name: z.string(), href: z.string() })),
    hero_side: z.string().default(""),
    body: z.string(),
    tail: z.string().default(""),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    toc: z.array(z.object({ id: z.string(), label: z.string() })).default([]),
    schema: z.array(z.record(z.any())).default([]),
    related: z.string().default(""),
    extra_js: z.string().default(""),
    extra_css: z.string().default(""),
    author: z.boolean().default(true),
    image: z.string().optional(),
    takeaways: z.array(z.string()).default([]),
    published: z.coerce.date(),
    updated: z.coerce.date(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { pages };
