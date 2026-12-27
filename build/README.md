# Build

`data_en.json` is the single source of truth: `{"files": {topic: {section: [[name, url, description, access], ...]}}}`.

Add or edit links there, then from the repo root:

```bash
python3 build/render.py build/data_en.json .
python3 build/sync_references.py
npx -y awesome-lint README.md
```

`render.py` regenerates `README.md`, `all-resources.md`, `knowledge-map.md`, `topics/*.md` and the Claude plugin's reference files in `plugin/masha-reference-hub/skills/masha-reference-hub/references/`. Hand-written files (`guides/`, `contributing.md`, `.github/`) are not touched.

## Claude plugin

`plugin/masha-reference-hub/` is the plugin submitted to the Claude directory, and `.claude-plugin/marketplace.json` lists it for Claude Code. When links change, raise `version` in `plugin/masha-reference-hub/.claude-plugin/plugin.json` so the directory ships a new version. Check it with `claude plugin validate ./plugin/masha-reference-hub`.

## Tags and dates

`tags.py` maps each detailed access label to one short tag (`Free`, `Freemium`, `Paid`, `Open source`, `Public domain`, `Open licence`, `Book`, `Visit`, `View only`) and holds the badge colours. Keep the detailed label in `data_en.json`; the topic files show it next to the tag when it says more.

`added.json` records the day each URL first appeared (seeded from git history, earliest 2026-11-20). `render.py` adds today's date for new URLs and drops removed ones, and links younger than 30 days get the `New` tag, a count in the README and a place in `recently-added.md`.

## Directory policy filter

The directory refuses plugin text with install steps, shell or package-manager commands, settings or agent file names. `render.py` filters the plugin's reference files: sentences and comma clauses with such words (`FLAG`, `SCRIPTS`) are dropped from descriptions, a flagged access label falls back to its tag, and links whose address or name holds such words stay in the public hub only. The word "skill" (any form) is also kept out of plugin text: descriptions say workflow, product names drop the word, and links with "skill" in the address stay in the hub only. The filter also drops "plugin marketplace", "add it/them from" and Claude Code client setup pages. In the plugin README and PRIVACY.md (1.0.13 to 1.0.16 lessons): no "turn it on in settings" step, no "connects to", "opening a link" or "reads the files" wording, full addresses instead of file-name links such as PRIVACY.md or LICENSE, and no template file names in links. Keep the same words out of the plugin's README, PRIVACY.md, SKILL.md and plugin.json by hand.

## poster-type

`plugin/poster-type/` is a second, hand-written plugin (typography). `render.py` does not touch it. Raise its own `version` when it changes.
