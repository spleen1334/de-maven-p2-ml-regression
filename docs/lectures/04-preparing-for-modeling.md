# 04 · From target distribution to modeling table

## Read the target before changing it

The two plots below show the same diamond prices. The histogram reveals a long
right tail and a smaller bump around $4,000. The boxplot makes the median and
the high-end points easier to spot, but does not show the bump. Neither chart
explains why the pattern exists: break the data into groups to investigate it.

![Annotated histogram and boxplot of diamond prices, showing right skew, a secondary bump, the median, and high-price observations.](figures/target-distribution.png)

An outlier marker is not a reason to delete a row. First ask whether it is a
data problem or a valid, uncommon value.

## Decide what one model row means

The table you explore can mix text labels, formatted prices, and blanks.
Before fitting a model, decide **what one row represents**, identify the
target, and prepare the columns you intend to use as predictors.

![Side-by-side diamond tables: one has labeled categories, a blank color, and formatted prices; the other has numeric features, a missingness indicator, and a numeric price target.](figures/modeling-table.png)

In this example, one row is one diamond and `Price ($)` is what we want to
predict. The table on the right removes currency formatting, encodes category
values, and shows how a missing color can be recorded separately instead of
being silently treated as another known color. The `Index` identifies rows;
it is not a predictor.

These are example choices, not universal defaults. In particular, coding
`Cut` as `0, 1, 2, 3` makes a linear model treat one step between grades as
having the same effect everywhere. Separate indicator columns avoid that
assumption. When a preparation step learns from the data, fit it on the
training rows and apply the same rule to validation or test rows.

*Figures: Maven Analytics, Data Science in Python: Regression, PDF pages 44 and 58.*

**Try it:** In the [EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb), one row
is one insurance record. Compare the `charges` histogram and boxplot, then
decide how you would represent `smoker` in a model that predicts `charges`.
