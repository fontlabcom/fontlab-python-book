---
this_file: AGENTS.md
---

# Guide for changing the book

This repository holds a book of 140 chapters about scripting FontLab 9.1 or later, and a
small Python package that builds its site.

## Layout

| Path | Content |
| --- | --- |
| `src_docs/md/` | The chapters, in seven part folders |
| `src_docs/md-old/` | The earlier manuscript; not part of the site |
| `src_docs/mkdocs.yml` | Navigation and theme |
| `src/fontlab_python_book/` | The build command |
| `tests_build/` | Tests of the build command and of version numbers in the chapters |
| `docs/` | The generated site, committed |

## Commands

```sh
uv sync --locked --python 3.13
uv run python -m unittest discover -s tests_build -v
uv run fontlab-python-book
```

The last command is the strict build. It replaces the contents of `docs/`. Run it after
every change in `src_docs/` and commit the result: the Book build workflow only reads the
repository and fails when `docs/` differs from a new build. It runs on pushes to `main`
and on pull requests for `main`.

## Rules

- Do not edit `docs/` by hand and do not run a formatter over it. The 1.0.7 release reformatted it and the build check failed.
- Use the `fly-january-remote` theme with `extra.fly.chrome` set to `fontlab`. The menu and footer belong to the theme.
- Each script in the book must run by itself after the installation in chapter 4. Check every name against the source of Fly, App and the other packages. A chapter says how its example was checked; do not claim a FontLab run that did not happen.
- When the Instamix minimum changes, change chapters 4, 133 and 134 and the test in `tests_build/test_cli.py` together.
- Keep pictures original and record how they were made in `src_docs/md/assets/PROVENANCE.md`.
- Never force-push and never use `--no-verify`.
- CHANGELOG holds finished work, TODO the open checks, PLAN the larger remaining work.

## Release

Run `./publish.sh`. It runs `./release.sh`, which builds the site, commits all pending
changes (untracked files included), makes the next tag with `uvx gitnextver` and pushes.
GitHub Pages serves `docs/` from `main`. There is no PyPI package.
