---
name: masha-reference-hub
description: Find checked design references and learning material from a curated hub of about 2,000 links in 50 topics, and answer with direct links and a line on why each fits. Use when someone asks for design references, inspiration, examples, galleries, real product screens, fonts or type foundries, icons, colour, motion, component libraries, design systems, Figma plugins and design-to-code tools, UX research, accessibility, product metrics, art or graphic design history, museums, archives, design schools, books or courses, or what is new in the hub. Works in English and Russian (референсы, вдохновение, шрифты, галереи сайтов, дизайн-системы).
---

# Masha's Reference Hub

The links live in `references/`, one Markdown file per topic, built from the public hub at https://github.com/mariyasidorov-create/Reference-Hub. Every link was opened and checked by hand before it was added.

Each line in a topic file reads:

`- [Name](url) - What it is. Access: Tag (detail).`

- **Tag** is one of: Free, Freemium, Paid, Open source, Public domain, Open licence, Book, Visit (a place, usually with paid entry), View only (free to look at, not to reuse). The detail in brackets, when present, says more, such as a price or a licence.
- A line that ends in `New.` was added in the last 30 days.

## How to answer

1. Read `references/index.md`. It lists every topic file with what it covers, how many links it holds and the other names people use for it, including Russian ones (for example "шрифты" means typography, "мудборды" means images and moodboards).
2. Pick the topics that fit the request. A request often spans two or three topics: a fintech onboarding flow touches `ui-patterns.md`, `mobile-design.md` and `forms.md`; a poster in the Swiss style touches `graphic-design-history.md` and `typography.md`.
3. Read those topic files and choose the links that fit best. Prefer specialised sources over general ones, and the section that matches the request over the whole topic.
4. Answer with a short list, 5 to 10 links unless the person asks for more. For each link give the name as written in the file, the URL exactly as written, one line on why it fits this request, and the tag when it is not Free.
5. Give each resource once, even if it appears in two topics.
6. Answer in the language the person writes in. Keep resource names as written in the file.
7. Use only links from these files. If nothing fits, say so plainly and name the closest topic, or point to the hub's Suggest a resource form at https://github.com/mariyasidorov-create/Reference-Hub/issues/new?template=suggest-resource.yml.

## Common requests

- **Only free, open source or public domain:** keep the lines whose tag matches. "Free to reuse" means Public domain, Open licence or Open source; View only is free to look at but not to reuse.
- **What is new:** collect the lines that end in `New.` across the topics the person cares about, or across all topics when they don't say.
- **One specific resource:** search the topic files for its name and give the line as written, with the topic it sits in.
- **A whole topic:** give the sections of that topic file with two or three of the strongest links in each, not the full list.

## Good to know

- Names stay in the original language, with an English translation in brackets where needed. Keep them as written.
- Gallery sites change their homepages often. When a topic file links to a gallery, you can tell the person which kind of page to open there (a category, a tag, a year), but do not invent deep URLs that are not in the file.
- Links are a snapshot of the hub at the time this plugin version was released. The hub itself is updated more often, and a few developer pages stay in the public hub only.
- The plugin is text only: these instructions and the topic files. Claude reads them and answers from them; nothing is stored or sent anywhere.
