---
this_file: DEPENDENCIES.md
---

The docs builder is an installable Python 3.13+ package declared in `pyproject.toml`. `uv sync --locked` uses `uv.lock` to install Fire 0.7.1 for the build command and fly-january 0.4.0 for the remote theme and FontLab menu and footer. The declared fly-january minimum is 0.4.0. ProperDocs 1.6.7, MkDocs 1.6.1, MaterialX 10.1.8 and pymdown-extensions 11.0.1 render the book. The documentation-only recipe in `src_docs/requirements.in` and the hashed `src_docs/requirements.txt` omit the Fire CLI.
