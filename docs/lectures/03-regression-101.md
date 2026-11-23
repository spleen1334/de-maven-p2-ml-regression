# 03 · Regression 101

Regression answers questions like **“How much will this diamond sell for?”** It estimates a numeric outcome from information we already have. If the question is instead **“Will it sell for more than $10,000?”**, the outcome is yes or no: that’s classification.

## From diamonds to predictions

![A fitted line slopes upward through observed diamond prices as carat weight increases.](figures/diamond-fit.png)

Imagine plotting one dot per diamond, with carat weight along the bottom and sale price up the side. A fitted line summarizes the pattern. Find 1.5 carats on the horizontal axis, go up to the line, and read an estimate of roughly $10,000. The dots don’t all sit on the line: heavier diamonds tend to cost more, but weight alone doesn’t determine price. As statistician George Box pointed out, a model can be useful without capturing reality exactly.

| Term | In the diamond example |
| --- | --- |
| **Observation** | One diamond sale, usually one row |
| **Target (`y`)** · response, dependent variable, model output | Actual sale price |
| **Features (`X`)** · predictors, independent variables, model inputs | Carat (weight); cut, color and clarity grades; depth and table percentages; length, width and depth in millimeters (`x`, `y`, `z` in the data) |
| **Prediction (`ŷ`)** | The price the model estimates |

Depth percentage describes how deep the stone is relative to its width; table percentage describes how wide the flat top facet is relative to the stone. The feature column named `y` is a width measurement, not the price target.

![Known prices appear in training rows; the new diamond has measurements but no known price.](figures/diamond-training.png)

This is **supervised learning** because the past sales used for training include known prices. To price a new 0.90-carat diamond, we give the fitted model its measurements and grades. The unknown price is what the model supplies, not an input it needs.

## A worked example: how far off was the price?

Suppose an illustrative model predicts **$500 + $6,000 × carat**. At 1.5 carats it predicts $9,500, and at 2 carats it predicts $12,500.

| Carat | Actual price | Predicted price | Residual (actual − predicted) |
| ---: | ---: | ---: | ---: |
| 1.5 | $10,200 | $9,500 | +$700 |
| 2.0 | $12,000 | $12,500 | −$500 |

The first prediction is too low; the second is too high. **Mean absolute error (MAE)** ignores the signs before averaging: `($700 + $500) / 2 = $600`. Two sales show the arithmetic, not how well the model generalizes.

## Prediction and inference ask different questions

| Goal | Question | What to check |
| --- | --- | --- |
| **Prediction** | What price should we estimate for this diamond? | Error on unseen sales versus a baseline, such as always predicting the training-set median |
| **Inference** | How does price relate to carat when cut, color and clarity are held fixed in the model? | The estimated association, its uncertainty and the assumptions behind it |

A flexible tree can be worth using if it predicts better on new sales. A simpler model may make a relationship easier to explain. These goals can help each other: studying price patterns can suggest useful features, and checking fit can reveal a pattern the model misses. Low prediction error alone does not show that carat causes a change in price.

## Four regression approaches

![Examples of linear, regularized, time-series, and tree-based regression.](figures/regression-families.png)

| Approach | When to try it |
| --- | --- |
| **Linear regression** | Start with an intercept plus weighted features. This is the main approach in the course. |
| **Regularized regression** | Penalize large coefficients when you have many or overlapping predictors, such as related size measurements. |
| **Time-series forecasting** | Use trends or seasonality to forecast a future value, such as next month’s average price. Evaluate on later periods. |
| **Tree-based regression** | Split diamonds into groups by feature values when thresholds or combinations of features matter. |

Despite its name, **logistic regression** estimates class probabilities, not dollar prices.

## From question to model

![Four steps in modeling: prepare the data, apply algorithms, evaluate models, and select a model.](figures/modeling-workflow.png)

1. **Scope:** Define the target, what the model should do and how you’ll judge success.
2. **Gather:** Collect known sale prices and features that will be available before a new sale.
3. **Clean and split:** Fix known issues such as mixed units. Set aside validation and test data before making data-driven development choices.
4. **Explore:** Use training data to spot patterns and decide which features or transformations to try.
5. **Model:** Prepare one table with the inputs each algorithm requires; learn any missing-value rules or transformations on training data. Fit candidates and evaluate training and validation performance using MAE or R² (a comparison with a constant-mean prediction). Check residuals and assumptions. Select for accuracy and interpretability as the goal requires, then use the untouched test set for a final check.
6. **Share:** Explain how to use the model, where it performs poorly, and whether the necessary inputs will be available at deployment.

**Next:** [Hands-on: Exploratory Data Analysis demos](../../notebooks/demos/01_EDA_Demos.ipynb).
