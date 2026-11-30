import json
from pathlib import Path
from subprocess import CalledProcessError
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import build_illustrated_lectures as builder


class NotebookFigureTests(unittest.TestCase):
    def test_finds_only_slide_gallery_images_in_markdown(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            notebook = root / "notebooks" / "demos" / "demo.ipynb"
            notebook.parent.mkdir(parents=True)
            lectures = root / "docs" / "lectures"
            prefix = "../../docs/lectures/figures/"
            notebook.write_text(json.dumps({"cells": [
                {"cell_type": "code", "source": [f"![Ignored]({prefix}unknown.png)"]},
                {"cell_type": "markdown", "source": [
                    f"![Skills]({prefix}skills.png)\n",
                    "![Local](/figures/example.png)\n",
                    "![Online](https://example.org/skills.png)",
                ]},
            ]}), encoding="utf-8")
            with patch.object(builder, "LECTURES", lectures):
                self.assertEqual(builder.notebook_figure_names([notebook]), {"skills"})
                with patch.dict(builder.ILLUSTRATIONS, clear=True):
                    with self.assertRaisesRegex(SystemExit, "Unknown figure .*skills.png"):
                        builder.notebook_figure_names([notebook])


class BuilderTests(unittest.TestCase):
    def test_failed_later_crop_preserves_existing_figure(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            figures = root / "figures"
            figures.mkdir()
            existing = figures / "first.png"
            existing.write_bytes(b"old crop")
            (root / "lecture.pdf").touch()
            (root / "lesson.md").write_text(
                "![First](figures/first.png)\n![Second](figures/second.png)\n",
                encoding="utf-8",
            )
            rendered = []

            def run(command, *, check):
                prefix = Path(command[-1])
                rendered.append(prefix.name)
                if prefix.name == "second":
                    raise CalledProcessError(1, command)
                prefix.with_suffix(".png").write_bytes(b"new crop")

            with (
                patch.multiple(builder, ROOT=root, LECTURES=root, FIGURES=figures,
                               OUTPUT=root / "html", LESSONS={"lesson": "Lesson"},
                               ILLUSTRATIONS=dict.fromkeys(("first", "second"),
                                                           (1, (0, 0, 10, 10)))),
                patch.object(builder.shutil, "which", return_value="pdftoppm"),
                patch.object(builder.subprocess, "run", side_effect=run),
            ):
                with self.assertRaises(CalledProcessError):
                    builder.main()

            self.assertEqual(rendered, ["first", "second"])
            self.assertEqual(existing.read_bytes(), b"old crop")
            self.assertEqual({path.name for path in root.iterdir()},
                             {"figures", "lecture.pdf", "lesson.md"})
