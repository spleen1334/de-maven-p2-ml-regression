# 08 · Validation, refitting & test scoring

## Give each split one job

- **Train** to estimate model parameters such as regression coefficients.
- **Validate** to choose features, settings, or a model. Validation can be a
  separate split or the held-out folds of cross-validation.
- **Test** after those choices are fixed. If the test results guide your next
  choice, that test set is no longer an untouched estimate of performance.

![A simple train–test split beside a three-way split with separate training, validation, and test rows.](figures/validation-split.png)

The percentages are illustrative, not rules. The distinction is what decisions
each set of rows can influence.

## Refit after selection

Once you choose a model and its settings, refit the model and any learned
preprocessing on the combined training and validation data. Then score the
refitted model on the untouched test rows. In the diagram, the validation
R² of 0.79 helps with selection; the test R² of 0.81 is the final result.
Their difference does not imply that refitting always improves the score.

![The tuning stage uses training and validation separately; the final scoring stage combines them for the refit and evaluates on a separate test set.](figures/model-refit.png)

*Figures: Maven Analytics, Data Science in Python: Regression, PDF pages 133 and 137.*

**Try it:** In the [validation demo](../../notebooks/demos/05_Validating_Testing_Demos.ipynb),
trace the roles of the training, validation, and test rows.
