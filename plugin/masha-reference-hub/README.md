# Masha's Reference Hub

A Claude plugin that turns the [Awesome Design References](https://github.com/mariyasidorov-create/Reference-Hub) hub into a guide Claude can read. Ask Claude for references for a brief, and it picks from about 2,000 hand-checked links in 50 topics, then answers with direct links, one line on why each fits, and whether the resource is free, paid or something in between.

## What it covers

Web and mobile galleries, libraries of real product screens and flows, colour and type (including independent Cyrillic and Latin foundries), icons, motion and micro-interactions, component libraries, design systems and design tokens, design to code and Figma tools, UX research and writing, product management and metrics, accessibility, art and graphic design history, early web history, photo archives, museums, design schools, awards, cinema, magazines, publishers, courses and books. Topics also cover regions such as Portugal, Brazil, right-to-left writing and ancient Egypt.

## How it works

The plugin holds short instructions for Claude and a folder of Markdown files, one per topic. When a request is about design references, Claude reads the topic index, opens the topics that fit, and answers only with links from those files. Each link carries one tag: Free, Freemium, Paid, Open source, Public domain, Open licence, Book, Visit or View only. Links added in the last 30 days are marked New.

## Examples

Ask in plain words, in English or Russian:

- "References for a calm fintech onboarding on mobile"
- "Where can I find Swiss-style posters and the type behind them?"
- "Free icon sets I can use in a commercial app"
- "What's new in the hub this month?"
- "Public domain archives with old botanical illustrations"
- "Подбери галереи сайтов с тёмной темой"

## What it contains and sends

Text only: the instructions and the topic files. It collects and stores no data and connects to nothing. Claude reads the topic files and answers from them. Opening a link is up to the person who gets it. See the [privacy policy](PRIVACY.md).

## Troubleshooting

- **Claude answers without the hub:** name it in the request, for example "use Masha's Reference Hub", or check that the plugin is turned on in your Claude settings.
- **A link is broken or has moved:** sites change. Report it with the [Suggest a resource form](https://github.com/mariyasidorov-create/Reference-Hub/issues/new?template=suggest-resource.yml) or an [issue](https://github.com/mariyasidorov-create/Reference-Hub/issues), and it is fixed in the next version.
- **Nothing fits your request:** Claude says so and names the closest topic. You can suggest a resource with the same form.
- **You want the newest links:** the plugin is a snapshot of the public hub at release time. The [hub on GitHub](https://github.com/mariyasidorov-create/Reference-Hub) always has the latest list, and a few developer pages live only there.

## Sources and rules

Every link was opened and checked before it was added. Only legal sources are listed: no pirated books. Original names are kept, with an English translation where needed. The plugin files are generated from the same source as the public hub, so the two match.

## License

[CC0 1.0](LICENSE). Curated by [Masha Sidorova](https://qua-design.com). The linked sites belong to their owners.
