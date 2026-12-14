# Masha's Reference Hub

A Claude plugin that turns the [Awesome Design References](https://github.com/mariyasidorov-create/Reference-Hub) hub into a skill. Ask Claude for references for a brief, and it picks from about 2,000 hand-checked links in 50 topics, then answers with direct links, one line on why each fits, and whether the resource is free or paid.

## What it covers

Web and mobile galleries, libraries of real product screens and flows, colour and type (including independent Cyrillic and Latin foundries), motion and micro-interactions, component libraries, design systems, design to code, UX research and writing, product management and metrics, accessibility, art and graphic design history, early web history, photo archives, museums, design schools, awards, cinema, magazines, publishers, courses and books. Topics also cover regions such as Portugal, Brazil, right-to-left scripts and ancient Egypt.

## How to use it

In Claude Code, install it with:

```
/plugin install masha-reference-hub --marketplace mariyasidorov-create/Reference-Hub
```

Then ask in plain words, in English or Russian, for example:

- "References for a calm fintech onboarding on mobile"
- "Where can I find Swiss-style posters and the type behind them?"
- "Подбери галереи сайтов с тёмной темой"

## What it runs and sends

Nothing. The plugin is one skill and a folder of Markdown files with the links. It runs no scripts or hooks, connects to no servers, makes no network requests of its own and collects or stores no data. Claude reads the bundled files and answers from them. Opening a link is up to the person who gets it.

## Sources and rules

Every link was opened and checked before it was added. Only legal sources are listed: no pirated books. Original names are kept, with an English translation where needed. The files are rebuilt from `build/data_en.json` in the hub repository with `build/render.py`, so the plugin and the public list always match.

## Contributing

Suggest a link with the [Suggest a resource form](https://github.com/mariyasidorov-create/Reference-Hub/issues/new?template=suggest-resource.yml), or follow the [contribution guidelines](https://github.com/mariyasidorov-create/Reference-Hub/blob/main/contributing.md).

## License

[CC0 1.0](LICENSE). Curated by [Masha Sidorova](https://qua-design.com). The linked sites belong to their owners.
