# Illustrated regression lectures

Start with the Section 2 and 3 foundations, then read the Section 4 supplement
alongside the EDA demo. The cropped course figures appear inline in Markdown Preview.

| Course section | Lecture |
| --- | --- |
| 2 | [Intro to Data Science](02-intro-to-data-science.md) |
| 3 | [Regression 101](03-regression-101.md) |
| 4 | [Linear Relationships & Correlation](04-linear-relationships-and-correlation.md) |

Practice starts in Section 4 with the [Pre-modeling Data Prep & EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb).
See the [course learning map](../../README.md) for the rest of the sequence.

## Regenerating the figures (optional)

The original Maven Analytics regression PDF is not needed to read the notes.
To regenerate the crops, keep your copy at `docs/lectures/lecture.pdf`. From
the course root, after `make setup` and installing Poppler (`pdftoppm`), run:

```sh
.venv/bin/python scripts/build_illustrated_lectures.py
```

This refreshes `docs/lectures/figures/` and builds an optional browser version
at `artifacts/illustrated-lectures/index.html`. The source deck and browser
output are excluded from Git.
