# Maki's Wiki

Source for https://a2zchocolate.github.io — a personal wiki built with GitHub Pages (Jekyll, no plugins).

**Add an article:** create `wiki/<name>.md` with this at the top, then write in Markdown:

```
---
title: Article title
category: Projects
summary: One line shown on the All articles page.
infobox:            # optional
  - [Label, Value]
---
```

**Languages:** English pages are at the top level, 简体 in `zh-hans/`, 繁體 in `zh-hant/`, with the same file names. Every article needs all three. Write the English and 简体 versions by hand, then run `python3 build_hant.py` to rebuild 繁體 (never edit `zh-hant/` directly). Menu text is in `_data/ui.yml`.
First-time visitors to an English address are sent to the language their browser prefers. The picker in the sidebar overrides that.

Sections (`## Heading`) build the Contents box automatically once there are three or more.
`python3 preview.py` builds a rough local preview in `_preview/` (needs `pip install python-liquid markdown pyyaml`).
