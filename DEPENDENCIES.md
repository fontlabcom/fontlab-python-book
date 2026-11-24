---
this_file: DEPENDENCIES.md
---

The docs builder is an installable Python 3.13+ package declared in `pyproject.toml`. `uv sync` installs Fire 0.7.1 for the build command and fly-january 0.4.0 or later (remote theme assets) for the theme and FontLab chrome. ProperDocs 1.6.7, MkDocs 1.6.1, MaterialX 10.1.8 and pymdown-extensions 11.0.1 render the book. `uv.lock` records transitive dependencies. The legacy `src_docs/requirements.in` and hashed `src_docs/requirements.txt` remain available as the documentation-only recipe.
