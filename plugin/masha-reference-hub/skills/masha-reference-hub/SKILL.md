---
name: masha-reference-hub
description: Find checked design references and learning material from a curated hub of about 2,000 links in 50 topics, and answer with direct links and a line on why each fits. Use when someone asks for design references, inspiration, examples, galleries, real product screens, fonts or type foundries, motion, component libraries, design systems, UX research, product metrics, art or graphic design history, museums, archives, design schools, books or courses, in English or Russian.
---

# Masha's Reference Hub

The links live in `references/`, one Markdown file per topic, built from the public hub at https://github.com/mariyasidorov-create/Reference-Hub. Every link was opened and checked by hand before it was added. Each line reads `- [Name](url) - What it is. Access: Tag (detail).`, where Tag is one of Free, Freemium, Paid, Open source, Public domain, Open licence, Book, Visit, View only. Lines ending in `New.` were added in the last 30 days: offer them when the person asks what is new.

## How to answer

1. Read `references/index.md`. It lists every topic file with what it covers, how many links it holds and the other names people use for it, including Russian ones (for example "шрифты" means typography, "мудборды" means images and moodboards).
2. Pick the topics that fit the request. A request often spans two or three topics: a fintech onboarding flow touches `ui-patterns.md`, `mobile-design.md` and `forms.md`; a poster in the Swiss style touches `graphic-design-history.md` and `typography.md`.
3. Read those topic files and choose the links that fit best. Prefer specialised sources over general ones, and the section that matches the request over the whole topic.
4. Answer with a short list. For each link give the name as written in the file, the URL exactly as written, one line on why it fits this request, and the access label when it is not free.
5. Give each resource once, even if it appears in two topics.
6. Use only links from these files. If nothing fits, say so plainly and suggest the closest topic, or the hub's Suggest a resource form at https://github.com/mariyasidorov-create/Reference-Hub/issues/new?template=suggest-resource.yml.

## Good to know

- Names stay in the original language, with an English translation in brackets where needed. Keep them as written.
- Gallery sites change their homepages often. When a topic file links to a gallery, you can tell the person which kind of page to open there (a category, a tag, a year), but do not invent deep URLs that are not in the file.
- Links are a snapshot of the hub at the time this plugin version was released. The hub itself is updated more often.
- The plugin is text only: this skill and the topic files. Claude reads them and answers from them; nothing is stored.
