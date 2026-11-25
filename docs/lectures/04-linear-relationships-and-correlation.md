# 04 · Linear Relationships & Correlation

## Read the direction in a scatterplot

- **Positive:** Higher values of one variable tend to go with higher values of the other.
- **Negative:** Higher values of one variable tend to go with lower values of the other.
- **No clear linear relationship:** There is no consistent upward or downward straight-line trend. A curved pattern can still be present.

![Three scatterplots comparing an upward trend, a downward trend, and a cloud with no clear trend.](figures/linear-relationships.png)

## Read the strength in the correlation

Pearson’s correlation, *r*, ranges from −1 to +1. The **sign** tells you the
direction; the **distance from zero** tells you how strong the linear relationship
is. In the slide examples, `0.858` is strongly positive, `−0.499` is moderately
negative, and `0.008` is close to zero. The slide’s strength bands are a reading
guide, not universal cutoffs.

![Three scatterplots labeled 0.858, −0.499, and 0.008, above a scale from −1 to +1 showing strength increasing away from zero.](figures/correlation-strength.png)

In pandas, calculate Pearson’s correlation for two numeric columns with
`df["col1"].corr(df["col2"])`. Look at the scatterplot too: a single number
can hide curves, clusters, or influential points.

## Use the same color scale for every pair

A correlation matrix repeats each pair on either side of the diagonal. In
the diamonds example, `carat` and `price` have a correlation of `0.92`: that’s a
pair worth looking at in a scatterplot. Skip the `1` on the diagonal: a
variable is perfectly correlated with itself. Also check features against
one another: the `0.98` for `carat` and length (`x`) suggests they may provide
overlapping information.

![Diamonds correlation heatmap using a fixed diverging scale, with positive and negative associations on different sides of zero.](figures/correlation-heatmap.png)

`vmin=-1` and `vmax=1` keep the colors tied to the full correlation range.
With `cmap="coolwarm"`, values near zero are pale, negatives are blue, and
positives are red. That way, a weak correlation won’t look strong just
because it is the largest one in the table.

*Figures: Maven Analytics, Data Science in Python: Regression, PDF pages 48–49 and 52.*

**Try it:** In the [EDA demo](../../notebooks/demos/01_EDA_Demos.ipynb), go to **Read linear relationships** for a simulated scatterplot and an insurance-data heatmap.
