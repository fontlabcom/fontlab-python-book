---
this_file: CHANGELOG.md
---

## 1.0.12 — 2026-12-30

- `publish.py` waits for a documentation run that GitHub lists after the release run, and says so when it found none. Before, it could report success while that run failed.

## 1.0.11 — 2026-12-30

- Every pushed `vX.Y.Z` tag now makes the GitHub release.
- `build.py`, `release.py` and `publish.py` replace the shell scripts in the root folder. `publish.py` waits for the documentation build and the release.

## 1.0.10 — 2026-12-24

- Chapter 140 points to the ready-made Fly windows in App.
- Rewrote AGENTS as a guide for contributors and removed finished checks from TODO and
  PLAN. The Book build passed on `main` at `63faa3e`, so the committed site matches the
  chapters. The search index and 22 sampled pages of the published book are
  identical to the committed site, and the chapter 4 installer link answers with the file.

## 1.0.9 — 2026-12-23

- The chapter test expects the Instamix 1.0.21 minimum that the chapters state.

## 1.0.8 — 2026-12-23

### Book

- Updated chapters 4, 133 and 134 to require Instamix 1.0.21 or later. Corrected dependency setup and `uvx` commands, clarified the FontLab 9.1 minimum, added F1 help in chapter 122 and removed obsolete manuscript tests.
- Recorded the independent review of the Instamix setup, package checker and reporter delivery instructions.
- Updated chapter 140 and the archived notes for the reorganized Scriptmix menu and F1 help. The chapter lists 47 tools in 14 categories.
- Aligned the build instructions with the lockfile and theme configuration. Corrected the setup reference in chapter 140 and the FontLab instructions in chapters 1 and 133.

### Build

- Rebuilt the site from the current chapters. The commit for 1.0.7 had reformatted the generated scripts and pages, so the committed output no longer matched the build.
- Added a chapter test for the Instamix version and command examples. Ignored `coverage.json` and compiled `.vfpyc` files.

## 1.0.7 — 2026-12-14

- Use fly-january 0.4.0 or later (remote theme assets) for the book.
- Require fly-january 0.3.0 or later and rebuild the book with 0.3.0.

Site now uses the fly-january 0.2.1 theme (chrome: fontlab)

- Verified the public chapter 4 installer download. The canonical URL served a valid `install.vfpy` (HTTP 200), and the linked source and generated page from `6fe34d2` are on `main`.
- Confirmed the Instamix updates to chapters 4, 133 and 134 reached `main` in `6fe34d2` with their generated pages. [Book build 44033149162](https://github.com/fontlabcom/fontlab-python-book/actions/runs/44033149162)
- Verified the read-only Book build on `main` at `9c93737`, including the tests, strict build and committed-output parity. [Book build 44402490135](https://github.com/fontlabcom/fontlab-python-book/actions/runs/44402490135)

## 2026-11-17 — Read-only build workflow

Added a pinned GitHub Actions build for main pushes and pull requests. It uses
uv 0.13.7 and Python 3.13, checks the lock, runs the 8 existing builder tests,
builds the complete site strictly and requires committed generated output parity.
The exact local build commands pass; all generated files retain their frozen
candidate bytes. Actionlint passes. The workflow has read-only permissions and
no publication step. Actual GitHub CI remains unverified until delivery.

## 2026-11-17 — Public installer link

Chapter 4 points to the canonical standalone installer download. The strict book
build passed in 3.21 seconds and regenerated that chapter and search output.
The linked file is generated from the canonical installer by its own project;
live URL verification and reviewed delivery remain separate gates.

## 2026-11-17 — Instamix teaching update

Revised chapters 4, 133 and 134 for the corrected Instamix bootstrap, declared
project versions, current installer generation, extension manifests/archives and
canonical lowercase plugin suffixes. The package-checking example reads the
actual Instamix project contract instead of maintaining a second id parser.
App's lowercase bundle floor is 1.2.31. Native manuscript examples remain
unverified; source checks do not establish a running FontLab workflow.

The existing 8 build-command tests pass. The complete strict book build passes
in 2.89 seconds. Focused fixture checks validate the printed project checker,
negative metadata/files, the reporter draft wrap, manifest and CLI examples;
all Python fences on the affected teaching pages compile. The check used an
ordinary installed fixed candidate wheel; publication/native acceptance is
separate. No dependencies, builders or archived chapters changed.

## Unreleased: new book

- Moved the earlier manuscript to `src_docs/md-old/` and its tests to `tests_docs-old/`.
- Started the new tutorial book in `src_docs/md/`: start page, seven part folders, Part 1 chapters 1 to 7.
- Parts 1 and 2 (chapters 1 to 40) written and revised.
- Part 3, Shapes (chapters 41 to 60), written: contours, pens, transforms, components, anchors, accent building with a problem report. Revised.
- Part 4, Space (chapters 61 to 80), written: sidebearings, spacing groups, metrics rules, tabular figures, kerning pairs and classes, kerning proof, spreadsheet round trip, scaling, spacing audit.
- Opening pages for Parts 2, 3 and 4.
- Part 5, Words (chapters 81 to 100), written and revised: glyph names and Unicode, OpenType feature text, Font Info, pre-flight.
- Part 6, Families (chapters 101 to 120), written and revised: masters, compatibility, interpolation, export, inspection of exported files, the Friday build, the release folder.
- Part 7, Tools (chapters 121 to 140), written: windows and widgets, a panel with Undo, menus, packaging, a reporter plugin, Glyphs scripts through Glyport, fontParts through Fontport, Remopy, GrabLab, pytest, and the closing chapter. Opening pages for Parts 5, 6 and 7.
- Part 7 corrected: Glyport's run handle, pytest in the package folder, Remopy's two time limits, the progress dialog's Cancel, Fly's partial-write message, and 37 smaller points.
- Chapters 21 to 80 revised for Fly's refusal to edit bases of automatic glyphs (`allow_bases=True`) and its refusal to write automatic glyphs at all.
- Continuity: Oskar returns from leave in chapter 93; stated there and in the Part 5 opener.
- Media: seven pencil illustrations on the part openers and two SVG diagrams (chapters 41 and 119), each with alt text and a caption; how they were made is in `src_docs/md/assets/PROVENANCE.md`. The site leaves that file out.
- Continuity pass over the whole book: back-references to named functions checked (fixed in 007 and 082), calendar read end to end (fixed in 060), unparseable blocks confirmed deliberate.
- Examples no longer import a shared `halfmoon` module. Every script calls Fly, TypeRig and FontLab directly and writes out the small helpers it uses, so each one runs by itself after chapter 4's install. Chapter 33 teaches modules with real ones; the packaging chapters build `spacing_tools` with all of its source on the page.
- All 140 chapters are in the nav; about 243,000 words of prose outside code listings.
- No sample has been run in FontLab 9 yet.

## Unreleased: root build launcher

- Add executable `build.sh` forwarding arguments to the strict site build from any working directory.
- Default build timestamps to the Unix epoch without invoking Git; retain explicit `SOURCE_DATE_EPOCH` overrides.
- Update build instructions; shell syntax, 8 documentation tests and a strict scratch build pass.

## Unreleased: installable docs builder

- Add `fontlab-python-book` package, dependency lock and default Fire docs build function with config/output/verbose options.
- Use the package environment in shell builds while retaining direct ProperDocs flags.
- Document installation and limit distribution archives to the builder and its tests.
- Verify 16 tests, fresh wheel installation, archive contents and strict full-book preview builds.
