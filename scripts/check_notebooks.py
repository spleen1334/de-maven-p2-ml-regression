"""Check active notebook schemas and local data/image/documentation paths."""

import ast
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
import nbformat


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_NOTEBOOKS = 31
MARKDOWN = MarkdownIt("commonmark", {"html": True})
HTML_TARGET = re.compile(r"""<(img|a)\b[^>]*?\s(src|href)\s*=\s*(["'])(.*?)\3""",
                          re.IGNORECASE | re.DOTALL)
GENERATED_FIGURES = {
    Path("docs/lectures/02-intro-to-data-science.md"): {
        "figures/skills.png", "figures/algorithms.png",
        "figures/workflow.png", "figures/cleaning.png",
    },
    Path("docs/lectures/03-regression-101.md"): {
        "figures/diamond-fit.png", "figures/diamond-training.png",
        "figures/regression-families.png", "figures/modeling-workflow.png",
    },
}


def local_path(target):
    parts = urlsplit(target)
    if not parts.scheme and not parts.netloc and parts.path:
        return Path(unquote(parts.path))
    return None


def check_path(base, relative, file_only=False):
    """Check spelled components before traversing them, even on casefolded disks."""
    if relative.is_absolute():
        return "expected a relative path"
    current = base
    for part in relative.parts:
        if part == "..":
            current = current.parent
            continue
        try:
            names = {entry.name for entry in current.iterdir()}
        except (FileNotFoundError, NotADirectoryError):
            return f"not a directory: {current.name!r}"
        if part not in names:
            matches = sorted(name for name in names if name.casefold() == part.casefold())
            return (f"incorrect case: {part!r} (on disk: {', '.join(matches)})" if matches
                    else f"missing path component: {part!r}")
        current /= part
    if not (current.is_file() if file_only else current.exists()):
        return "expected an existing file" if file_only else "target does not exist"
    return None


def csv_targets(source):
    # Standalone IPython shell commands and line magics are not Python syntax.
    source = "\n".join("" if line.lstrip().startswith(("%", "!")) else line
                       for line in source.splitlines())
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        function = node.func
        name = getattr(function, "attr", getattr(function, "id", None))
        if name != "read_csv":
            continue
        args = node.args[:1] or [kw.value for kw in node.keywords
                                 if kw.arg == "filepath_or_buffer"]
        for arg in args:
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                yield arg.value


def markdown_references(source):
    for block in MARKDOWN.parse(source):
        for token in [block, *(block.children or [])]:
            if token.type == "image":
                yield token.attrGet("src"), True
            elif token.type == "link_open":
                yield token.attrGet("href"), False
            elif token.type in {"html_block", "html_inline"}:
                for tag, attribute, _, target in HTML_TARGET.findall(token.content):
                    pair = tag.lower(), attribute.lower()
                    if pair in {("img", "src"), ("a", "href")}:
                        yield target, pair == ("img", "src")


def markdown_targets(source, images_only=False):
    for target, is_image in markdown_references(source):
        if is_image or not images_only:
            yield target


def active_files(root, pattern):
    return sorted(path for path in root.rglob(pattern)
                  if not any(part.startswith(".") or part in {"archive", "artifacts"}
                             for part in path.relative_to(root).parts))


def main():
    notebooks = active_files(ROOT / "notebooks", "*.ipynb")
    errors = []
    counts = {"CSV": 0, "notebook image": 0, "documentation": 0}
    if len(notebooks) != EXPECTED_NOTEBOOKS:
        errors.append(f"expected {EXPECTED_NOTEBOOKS} active notebooks, found {len(notebooks)}")

    def check_targets(path, references, location, kind):
        try:
            for target, is_image in references:
                # CSV literals are filesystem paths, not Markdown URLs.
                local = Path(target) if kind == "CSV" else local_path(target)
                if local is None:
                    continue
                counts[kind] += 1
                if (kind == "documentation" and is_image
                        and target in GENERATED_FIGURES.get(location, ())
                        and not any(entry.name.casefold() == "figures"
                                    for entry in path.parent.iterdir())):
                    continue
                problem = check_path(path.parent, local,
                                     file_only=is_image or kind == "CSV")
                if problem:
                    errors.append(f"{location}: {kind} target {target!r}: {problem}")
        except (SyntaxError, ValueError, OSError) as exc:
            errors.append(f"{location}: could not check {kind} targets: {exc}")

    for path in notebooks:
        relative = path.relative_to(ROOT)
        try:
            notebook = json.loads(path.read_text(encoding="utf-8"))
            nbformat.validate(notebook)
        except (ValueError, TypeError, OSError, nbformat.ValidationError) as exc:
            errors.append(f"{relative}: invalid notebook: {exc}")
            continue
        for index, cell in enumerate(notebook["cells"], 1):
            source = "".join(cell["source"])
            if cell["cell_type"] == "code":
                check_targets(path, ((target, False) for target in csv_targets(source)),
                              f"{relative}: cell {index}", "CSV")
            elif cell["cell_type"] == "markdown":
                check_targets(path, ((target, True) for target in
                                     markdown_targets(source, images_only=True)),
                              f"{relative}: cell {index}", "notebook image")

    for path in [ROOT / "README.md", *active_files(ROOT / "docs", "*.md")]:
        if path.is_file():
            check_targets(path, markdown_references(path.read_text(encoding="utf-8")),
                          path.relative_to(ROOT), "documentation")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"Checked {len(notebooks)} notebooks, {counts['CSV']} CSV references, "
          f"{counts['notebook image']} notebook image links, and "
          f"{counts['documentation']} documentation links; {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
