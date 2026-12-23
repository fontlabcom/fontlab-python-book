---
this_file: AGENTS.md
---

# Book site

Edit the book in `src_docs/md/`. Configure `fly-january-remote` and set `extra.fly.chrome` to `fontlab` in `src_docs/mkdocs.yml`. Keep the menu and footer in the theme.

After editing the site, run `uv sync --locked --python 3.13`, `uv run python -m unittest discover -s tests_build -v` and `uv run fontlab-python-book`. The strict build regenerates the tracked site in `docs/`.

The read-only Book build workflow checks the generated site against `docs/` on pushes to `main` and pull requests targeting `main`.
