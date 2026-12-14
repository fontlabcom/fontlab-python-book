# this_file: tests_docs/test_build.py
"""Build the draft book in isolation and check strict content failures."""

import hashlib
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DocumentationBuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / "src_docs", self.root / "src_docs")
        self.env = dict(os.environ, SOURCE_DATE_EPOCH="1794528000")

    def build(self, name):
        output = self.root / name
        result = subprocess.run(
            ["sh", "src_docs/build.sh", "--site-dir", str(output)],
            cwd=self.root,
            env=self.env,
            check=False,
            capture_output=True,
            text=True,
            timeout=120,
        )
        return result, output

    def test_build_is_repeatable_and_loads_requested_theme(self):
        first, output = self.build("first")
        self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
        html = (output / "index.html").read_text()
        self.assertIn("manuscript has not been written", html)
        self.assertIn("01-fonts-fontlab-and-python/", html)
        chapter = (output / "01-fonts-fontlab-and-python/index.html").read_text()
        self.assertIn("My first FontLab script", chapter)
        self.assertIn("has not yet been independently tested", chapter)
        self.assertIn(
            "confirm that the saved copy contains your existing work", chapter
        )
        self.assertIn("only code in the editor", chapter)
        self.assertLess(chapter.index("Save Script As..."), chapter.index("New Script"))
        self.assertLess(chapter.index("New Script"), chapter.index("Click <strong>Run"))
        self.assertIn("02-python-basics/", html)
        basics = (output / "02-python-basics/index.html").read_text()
        self.assertIn("pending semantic map", basics)
        self.assertIn("Native panel testing remains pending", basics)
        self.assertIn("03-understand-font-data/", html)
        font_data = (output / "03-understand-font-data/index.html").read_text()
        self.assertIn("No native operation is tested or prescribed here", font_data)
        self.assertIn("ordinary upright, horizontal measurement", font_data)
        self.assertIn("conceptual diagram", font_data)
        self.assertIn("04-work-in-the-scripting-panel/", html)
        panel = (output / "04-work-in-the-scripting-panel/index.html").read_text()
        self.assertIn("Native panel testing remains pending", panel)
        self.assertIn("sample is the only code in the editor", panel)
        self.assertIn("confirm that the file contains the complete script", panel)
        self.assertIn("If the editor is empty, continue with step 3", panel)
        self.assertIn("If you saved existing code in step 1", panel)
        self.assertIn("05-inspect-the-current-font/", html)
        inspection = (output / "05-inspect-the-current-font/index.html").read_text()
        self.assertIn("Scripting panel UI verification remains pending", inspection)
        self.assertIn(
            "FontLab 9.0.9809, build 9809, with embedded Python 3.11.6", inspection
        )
        self.assertIn("No before-run dirty-state capture succeeded", inspection)
        self.assertIn("not a before/after preservation comparison", inspection)
        self.assertIn("test doubles", inspection)
        self.assertIn("fontgate.fgFont", inspection)
        self.assertIn("06-find-the-glyph-you-mean/", html)
        lookup = (output / "06-find-the-glyph-you-mean/index.html").read_text()
        self.assertIn(
            "FontLab 9.0.9809, build 9809, with embedded Python 3.11.6", lookup
        )
        self.assertIn("not a Scripting panel UI test", lookup)
        self.assertIn("Glyph index: 34", lookup)
        self.assertIn("Before and after the reports", lookup)
        self.assertIn(
            "they do not prove that every internal or view state remained unchanged",
            lookup,
        )
        self.assertIn("Project: find unencoded and shared assignments", lookup)
        self.assertIn("Encoding report: bounded native test recorded below", lookup)
        self.assertIn("one 101-glyph, single-master fixture", lookup)
        self.assertIn("after the report", lookup)
        self.assertIn("remain offline-only cases", lookup)
        self.assertIn(
            "5 stored glyphs, 2 unencoded glyphs, 2 distinct codepoints and 1 shared codepoint",
            lookup,
        )
        self.assertIn("after fixture creation", lookup)
        self.assertIn("source/copy file hashes do not apply", lookup)
        self.assertIn("index 65", lookup)
        self.assertIn("can initialize internal data", lookup)
        self.assertIn("07-choose-the-drawing/", html)
        drawing = (output / "07-choose-the-drawing/index.html").read_text()
        self.assertIn("fictional Python data", drawing)
        self.assertIn(
            "A complete native geometry-inspection recipe remains unverified", drawing
        )
        self.assertIn(
            "FontLab 9.0.9809, build 9809, with embedded Python 3.11.6", drawing
        )
        self.assertIn(
            "No history-state baseline was captured for the first layer access", drawing
        )
        self.assertIn(
            "The pre-probe native snapshot itself traversed glyph data", drawing
        )
        self.assertIn("No missing-layer case was tested", drawing)
        self.assertIn("08-keep-a-recoverable-source/", html)
        safety = (output / "08-keep-a-recoverable-source/index.html").read_text()
        self.assertIn("proposal-only", safety)
        self.assertIn("Native writer acceptance remains pending", safety)
        self.assertIn(
            "This setter-only procedure did not persist the increase in this fixture and runtime",
            safety,
        )
        self.assertIn(
            "FontLab 9.0.9809, build 9809, with embedded Python 3.11.6", safety
        )
        self.assertIn(
            "Saving reported success, but the intended increase was absent", safety
        )
        self.assertIn("Undo/Redo was not invoked", safety)

        self.assertIn("09-report-selected-glyphs/", html)
        selection = (output / "09-report-selected-glyphs/index.html").read_text()
        self.assertIn("fictional Python data", selection)
        self.assertIn("Native selection access remains unverified", selection)
        self.assertIn("not observations of FontLab with no font open", selection)
        self.assertIn("10-organize-reusable-scripts/", html)
        modules = (output / "10-organize-reusable-scripts/index.html").read_text()
        self.assertIn(
            "The exercise runs in external Python 3.11, outside FontLab", modules
        )
        self.assertIn(
            "Native installation and menu behavior remain unverified", modules
        )
        self.assertIn(
            "Some documentation still describes the compatibility startup route",
            modules,
        )
        self.assertIn("11-choose-a-ui-approach/", html)
        ui = (output / "11-choose-a-ui-approach/index.html").read_text()
        self.assertIn("No native UI behavior was tested for this chapter", ui)
        self.assertIn("The code imports no UI library", ui)
        self.assertIn("fontlab_glyport.ui.session", ui)
        self.assertIn("12-transform-a-recording/", html)
        transforms = (output / "12-transform-a-recording/index.html").read_text()
        self.assertIn("fictional Python data and imports no library", transforms)
        self.assertIn(
            "Native drawing, Undo/Redo and save/reopen behavior remain unverified",
            transforms,
        )
        self.assertIn(
            "does not roll back contours written before an exception", transforms
        )
        self.assertIn("13-report-kerning-proposals/", html)
        kerning = (output / "13-report-kerning-proposals/index.html").read_text()
        self.assertIn("fictional, proposal-only Python exercise", kerning)
        self.assertIn(
            "Native spacing edits, kerning edits, Undo/Redo and save/reopen behavior remain unverified",
            kerning,
        )
        self.assertIn("does not prove that the exact glyph pair is stored", kerning)
        self.assertIn("14-plan-an-attachment/", html)
        attachments = (output / "14-plan-an-attachment/index.html").read_text()
        self.assertIn(
            "Native component construction, interpolation, Undo/Redo and save/reopen behavior remain unverified",
            attachments,
        )
        self.assertIn(
            "exercise runs in external Python 3.11 and imports no library", attachments
        )
        self.assertIn("success flag alone does not establish", attachments)
        self.assertIn("15-identify-the-location/", html)
        variation = (output / "15-identify-the-location/index.html").read_text()
        self.assertIn(
            "Native interpolation, master creation, variable-font export and save/reopen behavior remain unverified",
            variation,
        )
        self.assertIn("not an OpenType normalized coordinate", variation)
        self.assertIn("does not test the glyph outlines for compatibility", variation)
        self.assertIn("16-check-output-records/", html)
        names = (output / "16-check-output-records/index.html").read_text()
        self.assertIn(
            "Native metadata editing, feature compilation, export and save/reopen behavior remain unverified",
            names,
        )
        self.assertIn("name_id, platform_id, encoding_id, language_id", names)
        self.assertIn("It runs in external Python 3.11 and imports no library", names)
        self.assertIn("illustrative and has not been compiled", names)
        self.assertIn("17-test-the-promise/", html)
        testing = (output / "17-test-the-promise/index.html").read_text()
        self.assertIn(
            "Native UI behavior, dirty-state tracking, Undo/Redo and save/reopen remain unverified",
            testing,
        )
        self.assertIn("fictional width records in external Python 3.11", testing)
        self.assertIn("these tests do not prove native Undo/Redo", testing)
        self.assertIn("cached wrappers can refer to closed native objects", testing)
        self.assertIn("18-choose-the-typerig-layer/", html)
        ecosystem = (output / "18-choose-the-typerig-layer/index.html").read_text()
        self.assertIn(
            "No TypeRig package installation, native proxy operation or GUI behavior was tested",
            ecosystem,
        )
        self.assertIn("FontLab 9 has not been tested systematically", ecosystem)
        self.assertIn("compatibility untested", ecosystem)
        self.assertIn(
            "No release artifact was downloaded, installed or tested", ecosystem
        )
        self.assertIn("19-know-where-automation-runs/", html)
        automation = (output / "19-know-where-automation-runs/index.html").read_text()
        self.assertIn(
            "No remote connection, authentication, cancellation or capture operation was tested",
            automation,
        )
        self.assertIn(
            "exercise runs in external Python 3.11 and imports no library", automation
        )
        self.assertIn("unknown outcome", automation)
        self.assertIn("end-to-end exactly-once", automation)
        self.assertIn("20-share-the-files-and-conditions/", html)
        delivery = (output / "20-share-the-files-and-conditions/index.html").read_text()
        self.assertIn(
            "No package, installer or Extensions bundle was installed or run", delivery
        )
        self.assertIn(
            "exercise runs in external Python 3.11 and imports only", delivery
        )
        self.assertIn(
            "a digest supplied alongside altered data cannot authenticate the sender",
            delivery,
        )
        self.assertIn("No required artifacts recorded; nothing verified", delivery)
        self.assertIn("21-make-the-report-reproducible/", html)
        formats = (output / "21-make-the-report-reproducible/index.html").read_text()
        self.assertIn("it writes no files and reads no FontLab document", formats)
        self.assertIn("The CSV table contains only observation columns", formats)
        self.assertIn(
            "does not establish an all-or-nothing result after process termination",
            formats,
        )
        self.assertIn("not that the report captured the intended master", formats)
        self.assertIn("22-measure-space-and-drawing/", html)
        measurements = (output / "22-measure-space-and-drawing/index.html").read_text()
        self.assertIn("it reads no FontLab document and changes no files", measurements)
        self.assertIn(
            "It does not calculate bounds from nodes or validate native geometry",
            measurements,
        )
        self.assertIn("first-access history was not captured correctly", measurements)
        self.assertIn(
            "no-argument contour bounding-box path encloses stored nodes", measurements
        )
        self.assertIn("23-name-the-batch-targets/", html)
        batches = (output / "23-name-the-batch-targets/index.html").read_text()
        self.assertIn(
            "it invokes no action, reads no FontLab document and writes no files",
            batches,
        )
        self.assertIn("A missing result is not evidence that no work happened", batches)
        self.assertIn(
            "ordinary action that appeared earlier in the submitted list", batches
        )
        self.assertIn("24-keep-values-separate-from-handles/", html)
        ownership = (
            output / "24-keep-values-separate-from-handles/index.html"
        ).read_text()
        self.assertIn("That result does not establish the cause", ownership)
        self.assertIn(
            "The explicit update did not resolve the mismatch in these measured conditions",
            ownership,
        )
        self.assertIn("all 101 glyphs matched", ownership)
        self.assertIn("Frozen does not mean detached", ownership)
        self.assertIn(
            "No native copying or update procedure is offered here", ownership
        )
        self.assertIn("25-mapping-is-not-shaping/", html)
        text_report = (output / "25-mapping-is-not-shaping/index.html").read_text()
        self.assertIn(
            "Text assignment report: bounded native test recorded below", text_report
        )
        self.assertIn(
            "one owned fixture with the unchanged default sample", text_report
        )
        self.assertIn("remain untested natively for this report", text_report)
        self.assertIn(
            "6 text occurrences, 4 distinct codepoints, 0 unique, 1 shared and 3 unassigned",
            text_report,
        )
        self.assertIn("test U+0000 in sample text", text_report)
        self.assertIn("Text codepoints: 6", text_report)
        text_mapping = (output / "25-mapping-is-not-shaping/index.html").read_text()
        self.assertIn(
            "Neither example performs shaping or file operations", text_mapping
        )
        self.assertIn("Multiple assignments do not spell a ligature", text_mapping)
        self.assertIn(
            "it does not prove every requested feature survived compilation",
            text_mapping,
        )
        self.assertIn(
            "https://fontlab.dev/fontlab-www-docstheme/fly/latest/fly.css", html
        )
        self.assertIn(
            "https://fontlab.dev/fontlab-www-docstheme/fly/latest/fly.js", html
        )
        self.assertEqual(chapter.count('id="__toc"'), 1)
        self.assertIn('data-md-toggle="toc"', chapter)
        self.assertIn('data-fly-links="accent"', html)
        self.assertIn("assets/book.js", html)
        self.assertFalse((output / "assets/fly").exists())
        self.assertIn(
            "addEventListener('input'", (output / "assets/book.js").read_text()
        )
        self.assertTrue((output / "search/search_index.json").is_file())
        second, again = self.build("second")
        self.assertEqual(second.returncode, 0, second.stdout + second.stderr)

        def hashes(folder):
            return {
                str(path.relative_to(folder)): hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
                for path in folder.rglob("*")
                if path.is_file()
            }

        self.assertEqual(hashes(output), hashes(again))

    def test_missing_navigation_content_fails_strict_build(self):
        config = self.root / "src_docs/mkdocs.yml"
        config.write_text(config.read_text().replace("index.md", "missing.md"))
        result, _ = self.build("missing")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing.md", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
