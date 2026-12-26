# Contribution Guidelines

Thank you for suggesting a reference.

The easiest way: open an issue with the **Suggest a resource** form (Issues → New issue). You do not need to edit any files. Spotted a dead link? Use **Report a broken or outdated link**.

If you prefer a pull request, edit `build/data_en.json`, the single source of truth, not the generated files. `README.md`, `all-resources.md`, `knowledge-map.md`, `topics/*.md`, `recently-added.md`, `references.json` and the plugin's reference files are rebuilt from it with the commands in [build/README.md](build/README.md). Please make sure the pull request meets these rules.

- Add one link per pull request, and say in the description why it belongs here.
- Check that the link opens and is not behind a paywall you cannot describe honestly.
- Put the link in the most specific topic file and section. Create a new section only if three or more links need it.
- Add the link to the topic and section in `build/data_en.json` as `["Name", "https://link", "Description.", "Access"]`.
  - Keep the original name. If it is not in English, add an English translation in brackets, for example `MUDE: Museu do Design (Design Museum, Lisbon)`.
  - Write the description in English, start with a capital letter and end with a full stop.
  - State access honestly and briefly, for example: Free, Free + paid, Freemium, Paid, Paid course, Book, Shop, Paid entry, Paid tuition, Partly paywalled, View only, Public domain, Mixed licences.
- Legal sources only. No pirated PDFs of books that are sold. Publisher previews, library loans and public domain scans are welcome.
- Prefer English-language sources. Use another language when the source is about that region or no English edition exists.
- Prefer precise, specialised books and well-designed editions over general encyclopedias.
- No AI-generated image galleries in the photo and archive sections.
- To add a new topic, add it to `build/data_en.json` and give it a title, description, tags, related topics and English and Russian aliases in `build/render.py`; the topic file, its front matter and its node in [knowledge-map.md](knowledge-map.md) are generated.

By contributing you agree to release your contribution under [CC0](LICENSE).
