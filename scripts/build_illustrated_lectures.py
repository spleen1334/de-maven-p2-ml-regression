"""Build local HTML lecture notes with images from the proprietary slide deck."""

from html import escape
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import quote, unquote, urlsplit

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
LECTURES = ROOT / "docs" / "lectures"
OUTPUT = ROOT / "artifacts" / "illustrated-lectures"
LESSONS = {
    "02-intro-to-data-science": "02 · Intro to Data Science",
    "03-regression-101": "03 · Regression 101",
}
# Each source has a page number and bounds (left, top, right, bottom) in PDF points.
# Keep the relevant material, not the slide titles, navigation, or footers.
ILLUSTRATIONS = {
    "skills": (19, (188, 168, 569, 518), "Overlap between coding, mathematics, and domain expertise"),
    "algorithms": (21, (198, 176, 656, 506), "Tree of supervised and unsupervised algorithms"),
    "workflow": (22, (190, 227, 922, 509), "Six workflow stages with arrows that loop backward"),
    "cleaning": (25, (538, 355, 920, 511), "Iceberg comparing visible modeling with the larger cleaning effort"),
    "diamond-fit": (33, (200, 251, 931, 507), "Diamond prices against carat weight with a fitted line and a 1.5-carat estimate"),
    "diamond-features": (35, (196, 199, 924, 421), "Diamond table annotated to distinguish feature columns from price"),
    "diamond-training": (36, (192, 201, 934, 428), "Priced training rows above a new diamond row with an unknown price"),
    "regression-families": (38, (191, 171, 936, 420), "Plots for linear, regularized, time-series, and tree-based approaches"),
    "modeling-workflow": (39, (196, 94, 921, 508), "Model preparation, application, evaluation, and selection workflow"),
}
FIGURE_MARKER = re.compile(r"^<!-- figure: ([a-z-]+) -->$", re.MULTILINE)
MARKDOWN = MarkdownIt("commonmark").enable("table")
STYLE = """
body{max-width:54rem;margin:2rem auto;padding:0 1.25rem 2rem;
font:1rem/1.6 system-ui,sans-serif}
h2,h3{line-height:1.25}
img{display:block;max-width:100%;height:auto;margin:1rem 0;border:1px solid #a0a0a0}
table{border-collapse:collapse}th,td{border:1px solid #a0a0a0;padding:.35rem .7rem}
pre{white-space:pre-wrap;background:#8882;padding:1rem}
"""


def write_html(path, title, body):
    path.write_text(
        "<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n"
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{escape(title)}</title><style>{STYLE}</style></head>\n<body>\n{body}</body></html>\n",
        encoding="utf-8",
    )


def render_lesson(text):
    def insert_figure(match):
        name = match.group(1)
        _, _, label = ILLUSTRATIONS[name]
        return f"![{label}](figures/{name}.png)"

    tokens = MARKDOWN.parse(FIGURE_MARKER.sub(insert_figure, text))
    for token in tokens:
        for child in token.children or ():
            if child.type != "link_open":
                continue
            url = urlsplit(child.attrGet("href"))
            if url.scheme or url.netloc or not url.path:
                continue
            target = (LECTURES / unquote(url.path)).resolve()
            if target.parent == LECTURES and target.stem in LESSONS:
                href = f"{target.stem}.html"
            else:
                href = quote(os.path.relpath(target, OUTPUT))
            child.attrSet("href", url._replace(path=href).geturl())
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def main():
    pdf = LECTURES / "lecture.pdf"
    if not pdf.is_file():
        raise SystemExit("Place your local PDF at docs/lectures/lecture.pdf first.")
    if not shutil.which("pdftoppm"):
        raise SystemExit("Install Poppler (pdftoppm) to render the local slides.")

    notes = {}
    figure_names = set()
    for slug in LESSONS:
        text = (LECTURES / f"{slug}.md").read_text(encoding="utf-8")
        names = FIGURE_MARKER.findall(text)
        if not names or len(set(names)) != len(names) or set(names) - ILLUSTRATIONS.keys():
            raise SystemExit(f"Missing, duplicate, or unknown figure marker in {slug}.md.")
        figure_names.update(names)
        notes[slug] = text

    figures = OUTPUT / "figures"
    figures.mkdir(parents=True, exist_ok=True)
    dpi = 120
    for name in sorted(figure_names):
        page, bounds, _ = ILLUSTRATIONS[name]
        left, top, right, bottom = (round(point * dpi / 72) for point in bounds)
        subprocess.run(
            ["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(dpi),
             "-x", str(left), "-y", str(top), "-W", str(right - left),
             "-H", str(bottom - top), "-singlefile", "-png", str(pdf),
             str(figures / name)],
            check=True,
        )
        if not (figures / f"{name}.png").is_file():
            raise SystemExit(f"Illustration {name} was not rendered.")
    entries = []
    for slug, title in LESSONS.items():
        write_html(OUTPUT / f"{slug}.html", title,
                   '<nav><a href="index.html">All lectures</a></nav>\n'
                   + render_lesson(notes[slug]))
        entries.append(f'<li><a href="{slug}.html">{escape(title)}</a></li>')
    write_html(OUTPUT / "index.html", "Illustrated regression foundations",
               "<h1>Illustrated regression foundations</h1>"
               "<p>Local study copies. The images are from the proprietary course PDF.</p>"
               f"<ul>{''.join(entries)}</ul>")
    print(f"Rendered {len(figure_names)} illustrations. Open {OUTPUT.relative_to(ROOT) / 'index.html'}.")


if __name__ == "__main__":
    main()
