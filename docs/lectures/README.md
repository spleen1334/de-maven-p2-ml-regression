# Illustrated regression lectures

The Section 2 and 3 notes introduce the foundations. From Section 4 on, the
notebooks are the main learning path; use these supplements for optional
review. Numbers follow the
[Udemy video appendix](../video-appendix.md). The cropped course figures appear
inline in Markdown Preview.

| Course section | Lecture |
| --- | --- |
| 2 | [Intro to Data Science](02-intro-to-data-science.md) |
| 3 | [Regression 101](03-regression-101.md) |
| 4 | [Linear Relationships & Correlation](04-linear-relationships-and-correlation.md) · [From Target Distribution to Modeling Table](04-preparing-for-modeling.md) |
| 8 | [Validation, Refitting & Test Scoring](08-validation-and-test-scoring.md) |
| 11 | [Read a Ridge Coefficient Path](11-ridge-coefficient-paths.md) |
| 13 | [Split Data at the Forecast Cutoff](13-forecasting-cutoff.md) |

Practice starts in Section 4 with the [Pre-modeling Data Prep & EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb).
See the [course learning map](../../README.md) for the rest of the sequence.

## Regenerating the figures (optional)

The original Maven Analytics regression PDF is not needed to read the notes or
view the notebook figures.
To regenerate the crops, keep your copy at `docs/lectures/lecture.pdf`. From
the course root, after `make setup` and installing Poppler (`pdftoppm`), run:

```sh
.venv/bin/python scripts/build_illustrated_lectures.py
```

This refreshes the shared notebook and lecture PNGs in `docs/lectures/figures/`
and builds an optional browser version of the lectures
at `artifacts/illustrated-lectures/index.html`. The source deck and browser
output are excluded from Git.
