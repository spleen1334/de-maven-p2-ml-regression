# Regression foundations

Start with these two theory sections before opening a notebook. Each set of
notes follows the original deck page by page and adds worked examples and
self-checks. The notes can also be read without the deck.

| Course section | Lecture | PDF pages |
| --- | --- | --- |
| 2 | [Intro to Data Science](02-intro-to-data-science.md) | 16–30 |
| 3 | [Regression 101](03-regression-101.md) | 31–40 |

Practice starts in Section 4 with the [Pre-modeling Data Prep & EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb).
See the [course learning map](../../README.md) for the rest of the sequence.

## Local illustrated edition

If you have the original Maven Analytics regression PDF, keep it locally as
`docs/lectures/lecture.pdf`. From the course root, after `make setup` and
installing Poppler (`pdftoppm`), run:

```sh
.venv/bin/python scripts/build_illustrated_lectures.py
```

Open `artifacts/illustrated-lectures/index.html` in a browser. The text covers
all 25 pages; selected diagrams, charts, and tables from the deck appear next
to their explanations. The proprietary PDF and extracted illustrations are
excluded from Git. Rerun the command after updating the notes.
