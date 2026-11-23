# 03 · Regression 101

Regression is supervised learning for a **numeric target**. For example, to estimate a diamond's price, we fit a model using past diamonds whose characteristics and prices are both known. We then give the fitted model the characteristics of a new diamond and ask it to estimate the price.

| Term | Meaning | Diamond example |
| --- | --- | --- |
| Observation | One record or case, typically one row in a table | One diamond |
| Target (`y`) | The value to predict, also called the response or dependent variable | Price in dollars |
| Features (`X`) | The inputs to the model, also called predictors or independent variables | Carat, cut, color, and clarity |
| Model | A rule learned from training observations that maps features to a predicted target (`ŷ`) | A fitted equation that estimates price from carat |

When training, we have both `X` and `y`. When predicting, we need only `X`. Keep the **observed** price `y` distinct from the **predicted** price `ŷ`.

## Prediction vs. inference

- **Prediction:** “What price should we estimate for this diamond?” Judge success by how close the predictions are to observed prices on data the model hasn't seen.
- **Inference:** “How is carat associated with price after accounting for cut and clarity?” Focus on interpretable estimates, their uncertainty, and the assumptions behind them. An association in observational data does not show that changing carat would cause the estimated change in price.

The goal affects model choice. A more complex model might predict better on new data, while a simpler model may make relationships easier to describe. Neither a low prediction error nor an easy-to-read coefficient is enough to establish causality.

## Common approaches

| Approach | What it does | When to try it |
| --- | --- | --- |
| Linear regression | Predicts with a weighted sum of features plus an intercept | Start here for an interpretable baseline when an approximately linear relationship is plausible. It is the main focus of this course. |
| Regularized regression | In its linear form, penalizes large coefficients to limit model complexity | Try it when you have many or correlated predictors, or when ordinary linear regression overfits. |
| Time-series forecasting | Uses patterns in time-ordered data, such as trends or seasonality, to predict future values | Use it for targets such as next month's sales. Validate on later periods than the ones used for training. |
| Tree-based regression | Splits observations into groups based on feature values and learns predictions within those groups | Try it when thresholds, nonlinear relationships, or interactions may matter. |

Despite its name, **logistic regression** is used for classification: it estimates class probabilities, not a numeric target such as price.

## From question to model

1. **Scope the project.** Define the target, the prediction or inference goal, and what would count as a useful result.
2. **Gather data.** Collect observations with known targets and features that would also be available when making predictions.
3. **Clean and prepare.** Build a modeling table with one row per observation. Check units, handle missing values, and split the data before fitting preprocessing steps such as imputation or scaling.
4. **Explore.** Use training data to examine distributions, unusual values, and relationships. Decide whether to create features, such as grouping rare cut categories.
5. **Fit, evaluate, and select.** Fit candidate models on the training set and use validation data to compare them. For price, mean absolute error (MAE) gives the average size of a prediction error in dollars; R² compares squared error with a constant-mean baseline. Check model assumptions when interpreting results. Choose a model based on the project's goal, balancing performance and interpretability as appropriate, and use the held-out test set for a final performance check.
6. **Share results.** Explain the model's intended use, performance, and limitations so readers know when to trust its estimates.

## Worked example: estimating a diamond's price

Suppose a fitted line for a sample of diamonds is `predicted price = $500 + $6,000 × carat`. These numbers are illustrative, not actual pricing guidance.

- For a 1.5-carat diamond, the prediction is `$500 + $6,000 × 1.5 = $9,500`.
- If the observed price is $10,200, the model underpredicts by $700. That observation contributes an absolute error of $700 to the MAE.
- A 0.1-carat increase corresponds to a $600 increase **in this model's prediction**. It does not prove a causal effect or tell us how two diamonds with different cuts or clarity grades will compare.

## Self-check

1. You want to predict a home's sale price before it sells. Is the final sale price a target or a feature?
2. Your diamond model has low test MAE. Does that prove increasing carat causes a price increase?
3. Why should you avoid using the test set to choose between two candidate models?

**Answers:** 1. The target. 2. No; low error measures predictive accuracy, not causality. 3. Choosing based on test results uses the test set for tuning, so it no longer provides an independent final check.

**Next:** [Hands-on: Exploratory Data Analysis demos](../../notebooks/demos/01_EDA_Demos.ipynb).
