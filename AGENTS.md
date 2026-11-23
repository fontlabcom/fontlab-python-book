---
this_file: AGENTS.md
---

# Book site

Configure fly-january and its FontLab chrome in `src_docs/mkdocs.yml`. Keep the menu and footer in the theme.

After editing the site, run `uv sync --locked --python 3.13`, `uv run python -m unittest discover -s tests_build -v` and `uv run fontlab-python-book`. The strict build regenerates the tracked site in `docs/`.
