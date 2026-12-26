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
