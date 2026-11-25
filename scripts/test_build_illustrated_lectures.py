import json
from pathlib import Path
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
