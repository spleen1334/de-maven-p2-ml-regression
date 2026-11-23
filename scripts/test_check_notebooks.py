import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import nbformat

import check_notebooks as checker


class CheckerTests(unittest.TestCase):
    def test_csv_targets(self):
        source = '''%matplotlib inline
# pd.read_csv("ignored.csv")
pd.read_csv(
    "../../data/AirPassengers.csv", parse_dates=["Month"]
)
read_csv(filepath_or_buffer="../../data/Has Spaces.csv")
other("ignored.csv")
'''
        self.assertCountEqual(checker.csv_targets(source),
                              ["../../data/AirPassengers.csv", "../../data/Has Spaces.csv"])

    def test_markdown_and_url_targets(self):
        source = '''![map][asset]
[local](../README.md#example) and [web](https://example.org)
`[not a link](example.md)`

[asset]: <figures/Map Name.png>

<img src="figures/other.png">
'''
        self.assertEqual(list(checker.markdown_targets(source, images_only=True)),
                         ["figures/Map%20Name.png", "figures/other.png"])
        self.assertEqual(checker.local_path("figures/Map%20Name.png#example"),
                         Path("figures/Map Name.png"))
        self.assertIsNone(checker.local_path("#example"))
        self.assertIsNone(checker.local_path("https://example.org"))

    def test_exact_case_each_component(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "Data").mkdir()
            base = root / "notebooks"
            base.mkdir()
            (root / "Data" / "File.csv").touch()
            self.assertIsNone(checker.check_path(base, Path("../Data/File.csv"), file_only=True))
            for spelling in ("../data/File.csv", "../Data/file.csv"):
                self.assertIn("incorrect case", checker.check_path(base, Path(spelling)))
            self.assertIn("missing path component", checker.check_path(base, Path("../nope")))
            self.assertIn("existing file", checker.check_path(base, Path("../Data"), file_only=True))

    def test_generated_lecture_figures(self):
        cases = [
            ("![Skills](figures/skills.png)", None, None),
            ("![Skills](figures/skills.png)", "figures", "missing path component"),
            ("![Skills](figures/skills.png)", "Figures", "incorrect case"),
            ("![Skills](figures/skills.png)", "figures/skills.png", "existing file"),
            ("![Other](figures/other.png)", None, "missing path component"),
            ("[Skills](figures/skills.png)", None, "missing path component"),
            ("![Diamond](figures/diamond-fit.png)", None, "missing path component"),
        ]
        for source, folder, error in cases:
            with self.subTest(source=source, folder=folder), TemporaryDirectory() as directory:
                root = Path(directory)
                lectures = root / "docs" / "lectures"
                lectures.mkdir(parents=True)
                (lectures / "02-intro-to-data-science.md").write_text(source, encoding="utf-8")
                if folder:
                    (lectures / folder).mkdir(parents=True)
                with (patch.object(checker, "ROOT", root),
                      patch.object(checker, "EXPECTED_NOTEBOOKS", 0),
                      redirect_stdout(StringIO()) as output):
                    self.assertEqual(checker.main(), error is not None)
                if error:
                    self.assertIn(error, output.getvalue())

    def test_checker_integration_and_invalid_schema(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            base = root / "notebooks" / "projects"
            base.mkdir(parents=True)
            for folder in (root / "data", base / "figures", root / "docs",
                           root / "archive", root / "artifacts", base / ".ipynb_checkpoints"):
                folder.mkdir()
            (root / "data" / "Data.csv").touch()
            (base / "figures" / "Map.png").touch()
            notebook = base / "project.ipynb"
            nbformat.write(nbformat.v4.new_notebook(cells=[
                nbformat.v4.new_code_cell('pd.read_csv("../../data/Data.csv")'),
                nbformat.v4.new_markdown_cell("![Map](figures/Map.png)"),
            ]), notebook)
            (root / "README.md").write_text("[Guide](docs/guide.md)", encoding="utf-8")
            (root / "docs" / "guide.md").write_text(
                "[Project](../notebooks/projects/project.ipynb)", encoding="utf-8")
            for relative in ("archive", "artifacts", "notebooks/projects/.ipynb_checkpoints"):
                (root / relative / "invalid.ipynb").touch()
            with patch.object(checker, "ROOT", root), patch.object(checker, "EXPECTED_NOTEBOOKS", 1):
                with redirect_stdout(StringIO()) as output:
                    self.assertFalse(checker.main())
                self.assertIn("1 CSV references, 1 notebook image links, and 2 documentation links",
                              output.getvalue())
                (root / "README.md").write_text("[Bad](docs/Guide.md)", encoding="utf-8")
                raw = json.loads(notebook.read_text(encoding="utf-8"))
                raw["cells"][0]["cell_type"] = "not-a-cell-type"
                notebook.write_text(json.dumps(raw), encoding="utf-8")
                with redirect_stdout(StringIO()) as output:
                    self.assertTrue(checker.main())
                self.assertIn("invalid notebook", output.getvalue())
                self.assertIn("incorrect case", output.getvalue())
