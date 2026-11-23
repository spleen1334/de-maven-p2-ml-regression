# Regression foundations

Start with these two short lessons before opening a notebook. For the original
course diagrams and charts alongside the explanations, use the illustrated
edition below. The Markdown lessons also work on their own.

| Course section | Lecture |
| --- | --- |
| 2 | [Intro to Data Science](02-intro-to-data-science.md) |
| 3 | [Regression 101](03-regression-101.md) |

Practice starts in Section 4 with the [Pre-modeling Data Prep & EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb).
See the [course learning map](../../README.md) for the rest of the sequence.

## Local illustrated edition

If you have the original Maven Analytics regression PDF, keep it locally as
`docs/lectures/lecture.pdf`. From the course root, after `make setup` and
installing Poppler (`pdftoppm`), run:

```sh
.venv/bin/python scripts/build_illustrated_lectures.py
```

Open `artifacts/illustrated-lectures/index.html` in a browser. Both lessons
include the course visuals where they help explain a concept. The deck and
extracted illustrations stay local and are excluded from Git. Rerun the command
after updating the notes.
