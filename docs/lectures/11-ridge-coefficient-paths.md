# 11 · Read a Ridge coefficient path

Each colored line tracks a fitted coefficient as `alpha`, the Ridge penalty
strength, increases. The large positive `carat` coefficient drops, and the large
negative `z` coefficient becomes less negative. Individual paths need not move
steadily toward zero: related features can trade off as the model is refit.
Ridge generally does not set coefficients to exactly zero.

![Ridge coefficient paths moving toward zero as the regularization strength alpha increases.](figures/ridge-coefficient-paths.png)

This shows **what changes in the fitted model**, not **which model predicts
best**. To choose `alpha`, compare validation scores. Scale predictors inside
each training fold when their units differ, so validation data does not help
estimate the scaling.

*Figure: Maven Analytics, Data Science in Python: Regression, PDF page 179.*

**Try it:** The Ridge sweep in the [regularized regression demo](../../notebooks/demos/07_regularized_regression_demos.ipynb)
plots performance instead of coefficients. What question does each plot answer?
