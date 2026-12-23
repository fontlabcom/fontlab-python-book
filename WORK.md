---
this_file: WORK.md
---

# Current work

## 2026-12-23 — Release 1.0.8 documentation

Grouped changes since `v1.0.7`, corrected the build guide and chapter references, and closed the recorded Instamix review.
All 10 builder tests passed with the existing Python 3.13 environment, including a strict build to a temporary directory.

The tracked site needs a rebuild from the release Markdown before the pull-request parity check. Native Instamix and F1,
Windows, the light theme and the published release still need verification.

## 2026-12-23 — Book cleanup

Independent review of chapters 4, 133 and 134 checked Fly’s `install.vfpy`
minimum, Instamix’s `bootstrap.py` sibling selection and uv fallback, install
messages, stub and wrap commands, project metadata and reporter manifest.
The new chapter test failed on the old minimum and passed after correction.

All 9 original tests passed before the edits and all 10 passed after with Python 3.13,
including the strict build in a temporary directory. Chapter 122's two
buttons received distinct status tips and handled clicks with stand-in
widgets. F1 display in FontLab remains untested.

Only the historical changelog referenced `tests_docs-old/`. The Book build
workflow runs `tests_build/`. The earlier main-branch run does not establish
pull-request parity. The released Instamix workflow still needs a native run.

## 2026-11-24 — Book theme update

The book now uses fly-january 0.2.1. The strict build completed without warnings
and all 9 active builder tests passed.

The housekeeping check passed all 9 builder tests and a strict preview build.
The preview matched the tracked site byte for byte. The installer download and
main-branch CI checks are recorded in CHANGELOG.md.
