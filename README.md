---
this_file: README.md
---

# FontLab Python book

Learn to script FontLab 9.1 or later in 140 chapters. Run your first `print` in the Scripting panel, see the result in Output, and work up to tools you can package and share.

The Markdown source is in `src_docs/md`. ProperDocs builds the site in `docs` with the `fly-january-remote` theme (fly-january 0.4.0 or later) and the FontLab menu and footer.

## Build

The builder requires Python 3.13 or later. Run these uv commands from the checkout root.

```sh
uv sync --locked --python 3.13
uv run fontlab-python-book
```

`./build.sh` runs the same strict build and forwards ProperDocs options. From another directory, invoke the script by its path. For a separate preview, run `uv run fontlab-python-book --site-dir book-preview`. The build replaces the contents of its output directory. Details, test commands and dependency pins are in [src_docs/README.md](src_docs/README.md) and [DEPENDENCIES.md](DEPENDENCIES.md).

The chapters describe how their examples were checked. Some checks ran only in plain Python. Try scripts on the practice font from [chapter 1](src_docs/md/part1-first-words/001-the-list-oskar-left.md).
