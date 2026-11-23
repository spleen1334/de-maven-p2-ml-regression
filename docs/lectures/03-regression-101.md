# 03 · Regression 101

A study companion to PDF pages 31–40. Follow one example throughout: estimating the price of a diamond from characteristics such as carat weight and cut.

## PDF page 31 · Regression 101

Imagine you need to price a diamond you haven't sold yet. You know its weight and grades, but not what it will sell for. Past sales give you examples of how those characteristics and prices go together. Regression turns those examples into a rule for estimating a **numeric** outcome.

The question defines the task. “How much will it sell for?” calls for regression. “Will it sell for more than $10,000?” asks for a yes/no outcome and calls for classification, even though the cutoff itself is a number.

## PDF page 32 · What you’ll learn

The section answers four practical questions in sequence. First, what goes into a regression model and what comes out? Second, do we want accurate estimates for new diamonds or an explanation of how their characteristics relate to price? Third, what kinds of models could serve that goal? Finally, how do we tell whether the result is good enough to use?

As you read, keep a reference point in mind: a rule that predicts the median training price for **every** diamond. A more elaborate model is not automatically better. If our goal is prediction, we want to know whether it improves on this simple rule for diamonds it hasn't seen.

## PDF page 33 · A line through the price data

Picture a scatterplot with carat weight on the horizontal axis and observed sale price on the vertical axis. Each point is a diamond. A fitted line summarizes the tendency for heavier diamonds to sell for more in the example. To estimate the price of a 1.5-carat diamond, find 1.5 on the horizontal axis, go up to the line, and read the predicted price on the vertical axis. The slide’s line gives an estimate around $10,000.

```text
Price
  ^                         •
  |                    /
  |                ×        × prediction at 1.5 carats
  |            /   | •      • observed sale
  |        • /     |
  |        /       |
  +----------------+-------> Carat weight
                  1.5
```

The sketch is schematic, not a reproduction of the slide data. A rising line shows a positive relationship, not a rule that every heavier diamond costs more. Diamonds of similar weight can have different prices. This illustrates statistician George Box’s point: a model can be a useful approximation without describing reality exactly. Be wary of extending the line beyond the weights in the data: the fitted pattern may not hold there.

## PDF page 34 · Targets, features, and predictions

| Term | What it means | Diamond example |
| --- | --- | --- |
| Observation | One case, typically one row in the modeling table | One diamond sale |
| Target (`y` or `Y`) | The outcome to predict; also called the model output, response, or dependent variable | Actual sale price in dollars |
| Features (`x` for one feature, `X` for the set) | The model inputs, also called predictors or independent variables | Carat, cut, color, and clarity |
| Prediction (`ŷ`) | The estimate the fitted model produces from its inputs | Estimated sale price in dollars |

For one diamond, `y` is what it actually sold for and `ŷ` is what the model says it would sell for. The term *independent variables* does not mean that the features are statistically independent of one another, nor does it mean they cause the target.

## PDF page 35 · Turning diamond characteristics into a modeling table

The slide moves from a one-feature example to a table with nine possible predictors. **Carat** measures weight; **cut**, **color**, and **clarity** describe cut quality, color grade, and the visibility of inclusions or blemishes. **Depth** is the diamond's total depth as a percentage of its average width, and **table** describes the width of its flat top facet relative to the diamond's widest part. **`x`, `y`, and `z`** record length, width, and depth in millimeters. The dataset column named `y` is a dimension, not the target symbol `y` used in the model notation. **Price** is the numeric target. Some algorithms require the three categorical grades to be encoded before fitting.

| Diamond | Carat | Cut | Color | Clarity | Sale price (`y`) |
| --- | ---: | --- | --- | --- | ---: |
| A | 1.00 | Excellent | G | VS2 | $6,200 |
| B | 1.50 | Very Good | H | SI1 | $10,200 |
| C | 2.00 | Excellent | F | VS1 | $12,000 |

These rows are made up. A sale table may include other columns that should **not** become predictors. For example, if you are estimating the price before a sale, the final receipt total isn't available yet and may directly reveal the outcome. Decide what the model could actually know at the moment it is used, not just what is present in the historical table.

## PDF page 36 · Why the learning is supervised

Historical examples supply both inputs (`X`) and known answers (`y`). During training, the algorithm uses those known prices to learn a rule that makes better estimates. That feedback is what makes the learning **supervised**. After fitting, the rule can estimate a price for a new diamond using only its features. If the actual sale price later becomes available, we can compare it with the prediction.

The slide shows this distinction with a **0.90-carat** diamond graded **Ideal**, **E** color, and **SI2** clarity. Its depth and table are 62.1% and 56.0%, and its dimensions are 6.25 × 6.19 × 3.86 mm. The price is marked unknown: it is the value to predict, not a missing input that prevents a prediction.

```text
Training:   past characteristics + known prices -> fit the pricing rule
Prediction: new characteristics -> fitted pricing rule -> estimated price
Evaluation: actual price and estimated price -> measure the error
```

**Worked example.** Suppose a different illustrative line from the slide's is `predicted price = $500 + $6,000 × carat`. For a 1.5-carat diamond, it predicts `$500 + $6,000 × 1.5 = $9,500`. Define the residual as `observed − predicted`. If the observed price is $10,200, the residual is **+$700**: the model underpredicted by $700. If a 2-carat diamond sells for $12,000, the same line predicts $12,500, giving a residual of **−$500**. The mean absolute error (MAE) across the two examples is `($700 + $500) / 2 = $600`. Taking absolute values before averaging prevents underpredictions and overpredictions from canceling out. Two diamonds are enough to demonstrate the arithmetic, not to assess the model's reliability.

## PDF page 37 · Prediction versus inference

| Goal | Question to ask | How to judge the result |
| --- | --- | --- |
| Prediction | “Given this diamond's characteristics, what price should we estimate?” | Compare error on unseen sales with a baseline, using a metric such as MAE. Check whether errors are acceptable in the price ranges that matter. |
| Inference | “How much higher is the estimated price for an extra 0.1 carat when cut, color, and clarity are held fixed in the model?” | Examine the estimated association, its uncertainty, and whether the data and model assumptions justify the interpretation. |

In the carat-only line above, another 0.1 carat changes the **prediction** by $600. Because the line has no other predictors, that is not an estimate adjusted for cut, color, or clarity. To ask the adjusted question, you would need a model that includes those features and enough comparable diamonds to support the comparison. Even a good adjusted estimate is not automatically causal. Likewise, low test MAE does not show that any one coefficient is reliable.

The goal shapes both the algorithm and the level of complexity worth accepting. For prediction, a more flexible tree-based model might capture differences across cut grades that a plain line misses, but it earns its place only if it improves validation performance. For inference, a simpler regression with explicitly chosen terms can make the comparison easier to interpret and quantify. The goals can reinforce each other: examining relationships can reveal useful features or interactions, and checking fit can expose patterns a model misses before its estimates are interpreted. Neither is a substitute for the other's checks.

## PDF page 38 · Four common regression approaches

| Approach | How it works | When it might help |
| --- | --- | --- |
| Linear regression | Adds an intercept and weighted feature terms. Ordinary least squares fits those weights by minimizing squared residuals. | Try it as an interpretable baseline for diamond prices. A carat-only line assumes each additional 0.1 carat adds the same amount everywhere. |
| Regularized regression | Adds a penalty to the fitting objective to discourage overly large coefficients. Ridge shrinks coefficients; lasso can shrink some all the way to zero. | Try it when there are many predictors or several size measurements carry similar information. Select the penalty using validation, not test data. |
| Time-series forecasting | Predicts a future value from time-ordered information, potentially including trends or seasonality. | Forecast next month's average diamond sale price, rather than the price of one diamond from its grades. Train on earlier periods and validate on later ones. |
| Tree-based regression | Splits records at feature thresholds into groups with more similar target values. A single tree commonly predicts the average training target in the final group. | Try it when a weight threshold matters or the relationship between weight and price differs by cut. A deep tree can overfit, so compare it on validation data. |

These approaches are not mutually exclusive: a time-series forecast can use a linear model, for example. Despite its name, **logistic regression** is used for classification. It could estimate the probability that a diamond will sell above $10,000, but it would not estimate the dollar price itself.

## PDF page 39 · From question to model

1. **Scope the project.** Decide whether you're estimating a sale price or studying associations. Define which sales the model should cover, what information is available before sale, and what error would be useful in practice.
2. **Gather data.** Collect past sales with comparable price units and consistent feature definitions. Decide on the unit of observation. If one diamond can appear repeatedly, keep records for the same diamond together when splitting, so it cannot appear in both training and evaluation data.
3. **Clean and split.** Correct known structural problems, such as mixed weight units. Reserve the test set before using patterns in the data to choose features, cleaning rules, or models. For data-dependent preprocessing, such as imputing missing values with a median, learn that median on training data and reuse it unchanged on validation and test data.
4. **Explore and engineer features on training data.** Plot price against carat, compare prices across cut grades, and investigate unusual observations rather than removing them by default. If training plots suggest a curved relationship, try a transformed carat term and evaluate whether the change helps.
5. **Model the data.** This stage has four subphases:
   - **Preparation:** Build one modeling table with consistent columns, labeled training records, and complete inputs where the algorithm requires them. Handle nulls by a documented rule or choose a method that can accept them. Use the splits and train-only feature decisions from the preceding steps.
   - **Applying algorithms:** Fit candidates on training data, starting with a baseline and a linear model. Consider regularized regression for many predictors, or a forecasting method if the task is future prices. In cross-validation, refit preprocessing inside each training fold.
   - **Model evaluation:** Compare fit on training data with performance on validation data or validation folds; a large gap can signal overfitting. MAE reports error in dollars. R² measures improvement in squared error relative to a constant mean benchmark for the data being scored and can be negative on held-out data. Examine residual patterns and check the assumptions that support the model's estimates and intervals.
   - **Model selection:** Compare validation performance and interpretability against the project goal. Once choices are settled, use the untouched test set for a final check, not another tuning round. Before deploying, verify that the necessary inputs can be collected in practice and that both the test performance and the model's explanations are adequate for its intended use.
6. **Share results.** Report what the model is for, how it was evaluated, and where it may fail. For example, if very large diamonds were rare in training, qualify estimates in that range even if the overall test error looks acceptable.

## PDF page 40 · Takeaways and self-check

Regression estimates a numeric target from features. A prediction project asks how well the estimates generalize; an inference project asks what relationships the data support and how uncertain those conclusions are. Linear regression is the course's main starting point. Whatever method you choose, the split and evaluation design determine how much you can trust the reported performance.

1. **Can cut grade be a feature even though it isn't numeric?** Yes. Regression requires a numeric target, not necessarily numeric raw inputs. Encode categories as needed by the algorithm.
2. **If the residual is −$500, did the model predict too low or too high?** Too high by $500, because the residual here is observed minus predicted.
3. **The model beats the baseline on unseen examples. Does that establish that carat causes higher prices?** No. That result supports predictive usefulness, not causality.
4. **Why not fill missing carat values with the median of the entire table before splitting?** The median would use information from the evaluation records. Estimate it from the training partition and apply it unchanged to the others.
5. **Which four families did the slides introduce, and which one is a natural fit for next month's average price?** Linear regression, regularized regression, time-series forecasting, and tree-based regression. The monthly question is a forecasting task because the target comes from a future period.

**Next:** [Hands-on: Exploratory Data Analysis demos](../../notebooks/demos/01_EDA_Demos.ipynb).
