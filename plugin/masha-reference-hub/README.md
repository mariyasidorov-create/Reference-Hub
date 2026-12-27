# Masha's Reference Hub

A Claude plugin that turns the [Awesome Design References](https://github.com/mariyasidorov-create/Reference-Hub) hub into a guide Claude can read. Ask Claude for references for a brief, and it picks from about 2,000 hand-checked links in 50 topics, then answers with direct links, one line on why each fits, and whether the resource is free, paid or something in between.

## What it covers

Web and mobile galleries, libraries of real product screens and flows, colour and type (including independent Cyrillic and Latin foundries), icons, motion and micro-interactions, component libraries, design systems and design tokens, design to code and Figma tools, UX research and writing, product management and metrics, accessibility, art and graphic design history, early web history, photo archives, museums, design schools, awards, cinema, magazines, publishers, courses and books. Topics also cover regions such as Portugal, Brazil, right-to-left writing and ancient Egypt.

## How it works

The plugin is a set of Markdown files: a short guide and one file per topic. When a request is about design references, Claude uses the topic index to pick the topics that fit and answers only with links from those files. Each link carries one tag: Free, Freemium, Paid, Open source, Public domain, Open licence, Book, Visit or View only. Links added in the last 30 days are marked New.

## Examples

Ask in plain words, in English or Russian:

- "References for a calm fintech onboarding on mobile"
- "Where can I find Swiss-style posters and the type behind them?"
- "Free icon sets I can use in a commercial app"
- "What's new in the hub this month?"
- "Public domain archives with old botanical illustrations"
- "Подбери галереи сайтов с тёмной темой"

## What it contains

Text only: the guide and the topic files. It collects and stores no data. See the [privacy policy](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/plugin/masha-reference-hub/PRIVACY.md).

## Troubleshooting

- **Claude answers without the hub:** mention Masha's Reference Hub by name in the request.
- **A link is broken or has moved:** sites change. Report it on the [hub issues page](https://github.com/mariyasidorov-create/Reference-Hub/issues), and it is fixed in the next version.
- **Nothing fits your request:** Claude says so and names the closest topic. You can suggest a resource on the same page.
- **You want the newest links:** the plugin is a snapshot of the public hub at release time. The [hub on GitHub](https://github.com/mariyasidorov-create/Reference-Hub) always has the latest list.

## Sources and rules

Every link was checked by hand before it was added. Only legal sources are listed: no pirated books. Original names are kept, with an English translation where needed. The plugin files are generated from the same source as the public hub, so the two match.

## License

[CC0 1.0](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/LICENSE). Curated by [Masha Sidorova](https://qua-design.com). Each listed site belongs to its owner.
