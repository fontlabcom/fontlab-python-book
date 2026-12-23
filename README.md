---
this_file: README.md
---

# FontLab Python book

Learn to script FontLab 9.1 or later in 140 chapters. Start with a single `print` in the Output panel and finish with tools you can package and share.

The Markdown source is in `src_docs/md`. ProperDocs builds the site in `docs` with fly-january 0.4.0 or later (remote theme assets) and the FontLab menu and footer.

## Build

```sh
uv sync --python 3.13
uv run fontlab-python-book
```

`./build.sh` does the same from any directory. To preview without touching `docs`, pass `--site-dir /tmp/book-preview`. Details, test commands and dependency pins are in [src_docs/README.md](src_docs/README.md) and [DEPENDENCIES.md](DEPENDENCIES.md).

Each chapter explains how its examples were checked. Try scripts on the practice font first. Some examples have only been tested outside FontLab.
