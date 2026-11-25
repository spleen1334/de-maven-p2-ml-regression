# Regression lecture index

**New to regression?** Read *Intro to Data Science* and then *Regression 101*.
They take you from a question worth answering to a numeric prediction you can
evaluate. Then start the [EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb).

**Coming back to review?** From Section 4 on, the notebooks teach the main path.
Use the table to pick the note that answers your question; you don’t need to
read all five refreshers in order.

| Udemy section | Note | What it explains | Read when you want to… |
| --- | --- | --- | --- |
| 2 | [Intro to Data Science](02-intro-to-data-science.md) | What models learn from, how supervised and unsupervised learning differ, and how an insurance question becomes a modeling task. | Decide whether a question calls for a prediction model at all. |
| 3 | [Regression 101](03-regression-101.md) | Numeric prediction vs. classification, dollar error in a diamond-price example, and prediction vs. inference. | Decide what a regression should answer and what a good result would look like. |
| 4 | [From Target Distribution to Modeling Table](04-preparing-for-modeling.md) | How to read skew and outliers, define what one row means, and represent categories and missing values. | Go from inspecting a dataset to deciding what the model will take as input and predict. |
| 4 | [Linear Relationships & Correlation](04-linear-relationships-and-correlation.md) | How to read direction and strength in scatterplots, Pearson correlations, and heatmaps. | Check which variables move together and what a single correlation score might miss. |
| 8 | [Validation, Refitting & Test Scoring](08-validation-and-test-scoring.md) | Which rows are for fitting, choosing, and testing a model, and why you refit after selection. | Keep the final test data from influencing your modeling choices. |
| 11 | [Read a Ridge Coefficient Path](11-ridge-coefficient-paths.md) | How changing the Ridge penalty moves coefficients and why those paths don’t tell you which penalty predicts best. | Connect what the penalty does to the model with the validation step that chooses its strength. |
| 13 | [Split Data at the Forecast Cutoff](13-forecasting-cutoff.md) | How a cutoff separates data available at forecast time from future observations and why the holdout should match the forecast horizon. | Apply the same holdout principle when the order of observations matters. |

## How the notes fit together

- **Frame the problem, then inspect the data.** The foundations help you choose
  what to predict and how to judge errors. The two EDA notes answer different
  questions about the same data: what belongs in the modeling table, and how
  its variables relate to one another.
- **Separate model choices from the final test.** The validation note gives the
  general rule. Ridge applies it to a specific choice: coefficient paths show
  what changes as the penalty varies; validation scores help pick the penalty.
- **Carry that rule into forecasting.** A forecast cutoff adds a time constraint:
  the model can use only information available when the forecast is issued.
  Later observations are for scoring, not for making the forecast.

Section numbers follow the [Udemy video appendix](../video-appendix.md).
For notebook and project order, use the [course learning map](../../README.md).
The course figures appear inline in Markdown Preview.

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
