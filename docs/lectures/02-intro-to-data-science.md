# 02 · Intro to Data Science

## Start with the decision

Data science, data analysis, and business intelligence all use data to support
decisions. Start with the question, not the tool.

| What do you need? | Start here |
| --- | --- |
| What were typical charges in our records? | **Descriptive analysis:** Compare medians and distributions. |
| How can we track those charges regularly? | **Business intelligence:** Define metrics and build a report. |
| What charge should we expect for a new case? | **Predictive analytics:** Fit and test a model. |
| Which customer profiles recur in our data? | **Data mining:** Look for patterns worth investigating. |

## The skills behind the work

![Coding, mathematics, and domain knowledge overlap in data science.](figures/skills.png)

**Code** makes the work repeatable. **Math and statistics** help you judge
error and uncertainty. **Domain knowledge** tells you whether a charge means
an amount billed or an amount paid. Coding and math help you build a model;
math and domain knowledge support research; code and domain knowledge alone
can leave you with a plausible tool whose reliability you haven't checked.

Data scientists may work with larger, more complex data and methods than
analysts. Both need communication, curiosity, creativity, persistence, and
the ability to find and check documentation.

## What machines learn from

**Supervised learning** learns from examples with known outcomes. Predicting a
charge or forecasting house prices for the next 12 months gives a **number**;
flagging spam gives a **class**. The outcome doesn't have to be in the future:
you can classify an email that has already arrived.

**Unsupervised learning** looks for structure without a supplied answer. It
can group similar customer profiles or find viewing patterns to recommend TV
shows. A pattern still needs to be checked for usefulness.

![A diagram groups algorithms into supervised and unsupervised learning.](figures/algorithms.png)

| Task | Common approaches |
| --- | --- |
| Predict a number | Linear or regularized regression; time-series methods for forecasts |
| Predict a class | Logistic regression, k-nearest neighbors, tree-based models, Naïve Bayes |
| Find groups or unusual cases | K-means, hierarchical clustering, DBSCAN, anomaly detection |
| Summarize many variables | Principal component analysis, factor analysis, t-SNE for visualization |
| Find patterns in behavior or text | Recommender systems and matrix factorization, association rules, topic modeling |

Support vector machines and neural networks can tackle both regression and
classification. Deep learning and natural language processing use both
supervised and unsupervised techniques. **Reinforcement learning** is
different: an agent learns which actions to take from rewards, as in games
or robotics.

## The workflow: estimating insurance charges

![Scope, gather, clean, explore, model, and share; earlier steps can be revisited.](figures/workflow.png)

**Scope → Gather → Clean → Explore → Model → Share.** If exploration reveals
missing cases or unclear fields, go back before you model.

Use the [course insurance data](../data_guide.md) to ask: **How well can we
estimate `charges` using only information known before billing?** This is
practice, not a pricing recommendation or a claim about what causes charges.

| Stage | What to do |
| --- | --- |
| **Scope** | Agree on who needs the estimate, which cases it covers, and how much error they can tolerate. Skip the model if a summary will do. |
| **Gather** | Check what each row and field means and who the data covers. Sources can include files, databases, websites, and APIs. |
| **Clean** | Fix formats and types, standardize categories, handle missing values, and reshape when needed. Investigate unusual charges before removing them. |
| **Explore** | Reserve test data first. On the rest, plot charges and compare group sizes and distributions. A difference can be useful without being causal. |
| **Model** | Select or transform inputs such as age and BMI. Fit the model and preprocessing on training data, compare options on validation data, and test the final choice once. |
| **Share** | Restate the question, explain errors and limits in plain language, and recommend a next step. If deployed, monitor errors as outcomes arrive. |

![An iceberg represents modeling as the visible tip and data cleaning as the larger effort underneath.](figures/cleaning.png)

The model is the visible part; cleaning is much of the work underneath.
How much time it takes depends on the project and the source data.

Start regression with a baseline, such as predicting the training median
charge for every case. Compare it with a simple model using **mean absolute
error** (the average size of a miss in dollars). The same workflow applies
to revenue, website traffic, and order volumes.

## Two quick checks

1. **Why is predicting `charges` supervised regression?** Past charges are
   known during training, and the prediction is a number.
2. **Can you use a total entered after billing?** No. It isn't available
   when you make the prediction. Using it would leak information.

Next: [03 · Regression 101](03-regression-101.md).
