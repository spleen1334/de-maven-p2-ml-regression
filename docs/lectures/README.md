# Regression foundations

Start with these two short lessons before opening a notebook. The course
diagrams and charts appear inline in the Markdown when the local figures
are available.

| Course section | Lecture |
| --- | --- |
| 2 | [Intro to Data Science](02-intro-to-data-science.md) |
| 3 | [Regression 101](03-regression-101.md) |

Practice starts in Section 4 with the [Pre-modeling Data Prep & EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb).
See the [course learning map](../../README.md) for the rest of the sequence.

## Local figures

If you have the original Maven Analytics regression PDF, keep it locally as
`docs/lectures/lecture.pdf`. From the course root, after `make setup` and
installing Poppler (`pdftoppm`), run:

```sh
.venv/bin/python scripts/build_illustrated_lectures.py
```

This crops the visuals into `docs/lectures/figures/`. Open either lesson above
in a Markdown preview to see the images in context. The command also builds
an optional browser version at `artifacts/illustrated-lectures/index.html`.

The deck and crops stay local and are excluded from Git. Without the crops,
the notes are still readable and the image descriptions remain in the source.
