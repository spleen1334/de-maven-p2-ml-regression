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
    "02-intro-to-data-science": ("02 · Intro to Data Science", range(16, 31)),
    "03-regression-101": ("03 · Regression 101", range(31, 41)),
}
# Illustration bounds (left, top, right, bottom) in PDF points at 72 dpi.
# Keep the relevant material, not the slide titles, navigation, or footers.
ILLUSTRATIONS = {
    19: ((188, 168, 569, 518), "Overlap between coding, mathematics, and domain expertise"),
    21: ((198, 176, 656, 506), "Tree of supervised and unsupervised algorithms"),
    22: ((190, 227, 922, 509), "Six workflow stages with arrows that loop backward"),
    25: ((538, 355, 920, 511), "Iceberg comparing visible modeling with the larger cleaning effort"),
    29: ((191, 92, 924, 365), "Preparation and EDA precede regression and sharing"),
    33: ((200, 251, 931, 507), "Diamond prices against carat weight with a fitted line and a 1.5-carat estimate"),
    35: ((196, 199, 924, 421), "Diamond table annotated to distinguish feature columns from price"),
    36: ((192, 201, 934, 428), "Priced training rows above a new diamond row with an unknown price"),
    38: ((191, 171, 936, 420), "Plots for linear, regularized, time-series, and tree-based approaches"),
    39: ((196, 94, 921, 508), "Model preparation, application, evaluation, and selection workflow"),
}
PAGE_HEADING = re.compile(r"^(#{2,3}) PDF page (\d+) · (.+)$", re.MULTILINE)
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
    def insert_slide(match):
        page = int(match.group(2))
        if page not in ILLUSTRATIONS:
            return match[0]
        _, label = ILLUSTRATIONS[page]
        return f"{match[0]}\n\n![{label}](figures/page-{page}.png)"

    tokens = MARKDOWN.parse(PAGE_HEADING.sub(insert_slide, text))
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
    for slug, (_, pages) in LESSONS.items():
        text = (LECTURES / f"{slug}.md").read_text(encoding="utf-8")
        if [int(match.group(2)) for match in PAGE_HEADING.finditer(text)] != list(pages):
            raise SystemExit(f"Unexpected page headings in {slug}.md; no slides rendered.")
        notes[slug] = text

    figures = OUTPUT / "figures"
    figures.mkdir(parents=True, exist_ok=True)
    dpi = 120
    for page, (bounds, _) in ILLUSTRATIONS.items():
        left, top, right, bottom = (round(point * dpi / 72) for point in bounds)
        subprocess.run(
            ["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(dpi),
             "-x", str(left), "-y", str(top), "-W", str(right - left),
             "-H", str(bottom - top), "-singlefile", "-png", str(pdf),
             str(figures / f"page-{page}")],
            check=True,
        )
        if not (figures / f"page-{page}.png").is_file():
            raise SystemExit(f"Illustration on PDF page {page} was not rendered.")
    entries = []
    for slug, (title, _) in LESSONS.items():
        write_html(OUTPUT / f"{slug}.html", title,
                   '<nav><a href="index.html">All lectures</a></nav>\n'
                   + render_lesson(notes[slug]))
        entries.append(f'<li><a href="{slug}.html">{escape(title)}</a></li>')
    write_html(OUTPUT / "index.html", "Illustrated regression foundations",
               "<h1>Illustrated regression foundations</h1>"
               "<p>Local study copies. The images are from the proprietary course PDF.</p>"
               f"<ul>{''.join(entries)}</ul>")
    print(f"Rendered {len(ILLUSTRATIONS)} illustrations. Open {OUTPUT.relative_to(ROOT) / 'index.html'}.")


if __name__ == "__main__":
    main()
