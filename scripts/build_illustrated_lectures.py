"""Render notebook and lecture figures from the slide deck and build lecture HTML."""

from html import escape
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import quote, unquote, urlsplit

from markdown_it import MarkdownIt
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
LECTURES = ROOT / "docs" / "lectures"
FIGURES = LECTURES / "figures"
OUTPUT = ROOT / "artifacts" / "illustrated-lectures"
LESSONS = {
    "02-intro-to-data-science": "02 · Intro to Data Science",
    "03-regression-101": "03 · Regression 101",
    "04-linear-relationships-and-correlation": "04 · Linear Relationships and Correlation",
    "04-preparing-for-modeling": "04 · From Target Distribution to Modeling Table",
    "08-validation-and-test-scoring": "08 · Validation, Refitting and Test Scoring",
    "11-ridge-coefficient-paths": "11 · Read a Ridge Coefficient Path",
    "13-forecasting-cutoff": "13 · Split Data at the Forecast Cutoff",
}
# Each source has a page number and bounds (left, top, right, bottom) in PDF points.
# Keep the relevant material, not the slide titles, navigation, or footers.
ILLUSTRATIONS = {
    "skills": (19, (198, 170, 568, 519)),
    "algorithms": (21, (198, 186, 656, 452)),
    "workflow": (22, (200, 223, 915, 387)),
    "cleaning": (25, (536, 356, 788, 510)),
    "diamond-fit": (33, (204, 252, 582, 508)),
    "diamond-training": (36, (199, 201, 640, 395)),
    "regression-families": (38, (191, 171, 923, 420)),
    "modeling-workflow": (39, (198, 246, 917, 494)),
    "target-distribution": (44, (212, 294, 799, 500)),
    "linear-relationships": (48, (190, 195, 930, 450)),
    "correlation-strength": (49, (190, 195, 930, 490)),
    "correlation-heatmap": (52, (212, 250, 535, 503)),
    "modeling-table": (58, (215, 232, 896, 450)),
    "eda-diamond-price-by-cut": (53, (544, 224, 825, 411)),
    "eda-diamond-carat-by-cut": (54, (502, 224, 791, 412)),
    "early-simple-regression": (62, (240, 273, 725, 510)),
    "early-linear-regression-model": (63, (207, 174, 953, 490)),
    "early-least-squares-mean": (65, (203, 220, 904, 514)),
    "early-least-squares-candidate": (66, (203, 220, 904, 514)),
    "early-least-squares": (67, (203, 220, 904, 514)),
    "early-regression-in-statsmodels": (69, (200, 180, 925, 327)),
    "early-statsmodels-summary": (70, (572, 177, 925, 457)),
    "early-interpreting-model": (71, (200, 180, 911, 320)),
    "early-r-squared": (75, (175, 210, 925, 427)),
    "early-f-statistic": (78, (768, 325, 904, 365)),
    "early-t-statistics": (80, (573, 239, 910, 312)),
    "early-residual-example": (81, (199, 206, 880, 503)),
    "early-diamond-residuals": (82, (497, 262, 940, 480)),
    "early-regression-plane": (89, (204, 170, 946, 448)),
    "multiple-diamond-coefficients": (91, (199, 193, 910, 328)),
    "multiple-variable-selection": (92, (203, 255, 830, 512)),
    "multiple-adjusted-r-squared": (93, (203, 224, 904, 498)),
    "assumptions-carat-square-comparison": (103, (211, 200, 894, 512)),
    "assumptions-normal-qq": (107, (206, 210, 741, 451)),
    "assumptions-log-qq-comparison": (108, (204, 189, 947, 510)),
    "mid-log-target-residual-spread": (113, (210, 297, 854, 517)),
    "assumptions-outlier-influence": (114, (226, 205, 878, 418)),
    "assumptions-recap": (117, (35, 86, 939, 513)),
    "validation-random-split": (126, (201, 230, 872, 505)),
    "validation-model-fit-training": (130, (201, 225, 901, 455)),
    "validation-model-fit": (131, (201, 225, 901, 474)),
    "validation-bias-variance": (132, (377, 241, 728, 468)),
    "validation-split": (133, (197, 218, 920, 506)),
    "validation-tuning-comparison": (135, (213, 230, 902, 473)),
    "model-refit": (137, (197, 250, 913, 500)),
    "validation-folds": (139, (202, 207, 882, 512)),
    "feature-polynomial-fit": (149, (201, 254, 895, 502)),
    "mid-interaction-slopes": (152, (205, 248, 908, 514)),
    "mid-categorical-binning": (160, (247, 265, 771, 473)),
    "feature-before-after": (146, (202, 260, 918, 400)),
    "feature-techniques": (147, (207, 183, 918, 405)),
    "feature-polynomial-linear": (148, (200, 255, 892, 505)),
    "feature-combining-correlations": (150, (199, 333, 915, 496)),
    "feature-combining-scores": (151, (201, 233, 491, 496)),
    "feature-binary-encoding": (154, (201, 211, 865, 505)),
    "feature-binary-effect": (155, (200, 214, 872, 500)),
    "feature-dummies-full": (156, (202, 271, 912, 471)),
    "feature-dummies-reference": (157, (195, 221, 873, 369)),
    "feature-dummies-coefficients": (158, (200, 225, 902, 511)),
    "feature-categorical-groups": (159, (200, 248, 926, 526)),
    "feature-numeric-cut": (161, (200, 216, 879, 505)),
    "feature-numeric-steps": (162, (200, 228, 894, 505)),
    "regularization-bias-variance": (170, (188, 226, 914, 504)),
    "regularization-carat-scaling": (176, (201, 265, 831, 455)),
    "ridge-alpha-scores": (178, (625, 224, 916, 441)),
    "ridge-coefficient-paths": (179, (613, 222, 914, 447)),
    "lasso-tuning-paths": (183, (200, 158, 914, 505)),
    "elastic-net-alpha-paths": (187, (203, 337, 886, 513)),
    "elastic-net-mix-scores": (188, (675, 214, 920, 388)),
    "rental-project-penalty-comparison": (191, (50, 152, 925, 486)),
    "time-series-granularity": (198, (195, 186, 922, 410)),
    "time-series-moving-average": (201, (207, 207, 938, 438)),
    "time-series-rolling-windows": (204, (205, 271, 468, 502)),
    "time-series-exponential-smoothing": (205, (602, 269, 900, 495)),
    "time-series-trend-and-season": (207, (240, 247, 841, 466)),
    "time-series-decomposition-types": (209, (202, 215, 847, 511)),
    "late-decomposition-comparison": (210, (186, 213, 924, 516)),
    "time-series-autocorrelation-lag-0": (211, (228, 246, 834, 506)),
    "time-series-autocorrelation-lag-1": (212, (228, 246, 834, 506)),
    "time-series-autocorrelation-lag-3": (214, (228, 246, 834, 506)),
    "time-series-autocorrelation-lag-7": (218, (228, 246, 834, 506)),
    "time-series-weekly-autocorrelation": (219, (228, 246, 834, 506)),
    "time-series-autocorrelation": (220, (529, 281, 924, 492)),
    "time-series-forecasting": (222, (580, 209, 842, 405)),
    "time-series-split": (223, (231, 241, 880, 512)),
    "time-series-hourly-design": (224, (596, 261, 913, 462)),
    "time-series-hourly-forecasts": (229, (210, 110, 888, 477)),
    "electricity-project-first-week": (233, (423, 96, 798, 398)),
}
# The labels and plot overlap other callouts vertically, so cropping alone
# would either leave fragments or cut away relevant material.
CALLOUT_MASKS = {
    "cleaning": ((674, 395, 788, 412), (674, 449, 788, 510)),
    "diamond-fit": ((568, 252, 582, 296), (498, 404, 582, 457)),
    "assumptions-normal-qq": ((565, 348, 741, 451),),
    "validation-random-split": ((650, 340, 872, 475),),
    "feature-binary-effect": ((209, 410, 510, 458),),
}
FIGURE_PATH = re.compile(r"figures/([a-z-]+)\.png")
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


def inline_tokens(tokens):
    for token in tokens:
        yield from token.children or ()


def notebook_figure_names(paths):
    """Find registered slide crops referenced by active notebook Markdown."""
    gallery = (LECTURES / "figures").resolve()
    names = set()
    for path in paths:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        for cell in notebook["cells"]:
            if cell["cell_type"] != "markdown":
                continue
            for token in inline_tokens(MARKDOWN.parse("".join(cell["source"]))):
                if token.type != "image":
                    continue
                url = urlsplit(token.attrGet("src"))
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (path.parent / unquote(url.path)).resolve()
                if target.parent != gallery or target.suffix != ".png":
                    continue
                if target.stem not in ILLUSTRATIONS:
                    raise SystemExit(f"Unknown figure {url.path} in {path.name}.")
                names.add(target.stem)
    return names


def render_lesson(tokens):
    for token in inline_tokens(tokens):
        if token.type == "image":
            attr = "src"
        elif token.type == "link_open":
            attr = "href"
        else:
            continue
        url = urlsplit(token.attrGet(attr))
        if url.scheme or url.netloc or not url.path:
            continue
        target = (LECTURES / unquote(url.path)).resolve()
        if attr == "href" and target.parent == LECTURES and target.stem in LESSONS:
            path = f"{target.stem}.html"
        else:
            path = quote(os.path.relpath(target, OUTPUT))
        token.attrSet(attr, url._replace(path=path).geturl())
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def render_figure(pdf, directory, name):
    page, bounds = ILLUSTRATIONS[name]
    dpi = 120

    def pixels(rectangle):
        return tuple(round(point * dpi / 72) for point in rectangle)

    left, top, right, bottom = pixels(bounds)
    subprocess.run(
        ["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(dpi),
         "-x", str(left), "-y", str(top), "-W", str(right - left),
         "-H", str(bottom - top), "-singlefile", "-png", str(pdf),
         str(directory / name)],
        check=True,
    )
    image_path = directory / f"{name}.png"
    if not image_path.is_file():
        raise SystemExit(f"Illustration {name} was not rendered.")
    if name in CALLOUT_MASKS:
        with Image.open(image_path) as original:
            image = original.convert("RGB")
        draw = ImageDraw.Draw(image)
        for rectangle in CALLOUT_MASKS[name]:
            x1, y1, x2, y2 = pixels(rectangle)
            draw.rectangle((x1 - left, y1 - top, x2 - left, y2 - top), fill="white")
        image.save(image_path, dpi=(dpi, dpi))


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
        tokens = MARKDOWN.parse(text)
        names = set()
        for token in inline_tokens(tokens):
            if token.type != "image":
                continue
            src = token.attrGet("src")
            if not src.startswith("figures/"):
                continue
            match = FIGURE_PATH.fullmatch(src)
            if not match or match[1] not in ILLUSTRATIONS:
                raise SystemExit(f"Unknown figure {src} in {slug}.md.")
            if match[1] in names:
                raise SystemExit(f"Duplicate figure {src} in {slug}.md.")
            names.add(match[1])
        if not names:
            raise SystemExit(f"No Markdown figures found in {slug}.md.")
        figure_names.update(names)
        notes[slug] = tokens
    notebooks = (path for folder in ("demos", "projects")
                 for path in sorted((ROOT / "notebooks" / folder).glob("*.ipynb"))
                 if not path.name.startswith("."))
    figure_names.update(notebook_figure_names(notebooks))
    missing = ILLUSTRATIONS.keys() - figure_names
    if missing:
        raise SystemExit(f"No notebook or lecture references: {', '.join(sorted(missing))}.")

    FIGURES.mkdir(parents=True, exist_ok=True)
    names = sorted(figure_names)
    with TemporaryDirectory(dir=FIGURES.parent) as directory:
        staging = Path(directory)
        for name in names:
            render_figure(pdf, staging, name)
        for name in names:
            filename = f"{name}.png"
            (staging / filename).replace(FIGURES / filename)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    entries = []
    for slug, title in LESSONS.items():
        write_html(OUTPUT / f"{slug}.html", title,
                   '<nav><a href="index.html">All lectures</a></nav>\n'
                   + render_lesson(notes[slug]))
        entries.append(f'<li><a href="{slug}.html">{escape(title)}</a></li>')
    write_html(OUTPUT / "index.html", "Illustrated regression lectures",
               "<h1>Illustrated regression lectures</h1>"
               "<p>Local study copies. The images are from the proprietary course PDF.</p>"
               f"<ul>{''.join(entries)}</ul>")
    print(f"Rendered {len(figure_names)} illustrations. Open {OUTPUT.relative_to(ROOT) / 'index.html'}.")


if __name__ == "__main__":
    main()
