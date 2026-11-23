# 02 · Intro to Data Science

## The question comes first

### PDF page 16 · Introduction

Suppose you open a spreadsheet of insurance records. You could use it to answer
“What was the typical charge in these records?” or “How close can we get to
estimating the charge for a new case before we know it?” The first question
requires a sensible summary of observed values. The second requires a way to
test predictions against outcomes the model didn't see during training.

We'll follow that second question using the [course insurance dataset](../data_guide.md).
It's a practice task, not a pricing recommendation or a claim about what causes
someone's charges.

### PDF page 17 · What this section covers

The lecture moves from choosing the right kind of analysis to doing the work
and explaining the result. In the insurance example, there are three decisions
to keep separate: whether the stakeholder needs a prediction at all, what
information would be available when making it, and what evidence would make
the result worth using. If the stakeholder only needs to summarize past bills,
there's no reason to build a model just because the data has a numeric outcome.

### PDF page 18 · Data science and adjacent fields

**Data science** uses data to answer questions and inform decisions. The
boundaries with other fields aren't strict: an analyst can build a predictive
model, and a data scientist can spend a day working on a descriptive chart.
The purpose of the work is more useful than the job title.

| If the question is… | A useful starting point |
| --- | --- |
| What were typical charges, and how did they vary across recorded groups? | **Descriptive analysis:** compare medians, sample sizes, and distributions. |
| How can staff track those measures regularly and consistently? | **Business intelligence:** agree on metric definitions and build a repeatable report or dashboard. |
| How well can we estimate a charge that isn't yet known? | **Predictive analytics:** fit a model and evaluate it on examples held out from fitting. |
| Are there recurring profiles among the records worth investigating? | **Data mining:** look for recurring patterns, then test whether they are stable and meaningful. |

A chart that shows higher charges in one group describes an association. It
doesn't by itself establish a cause or tell you how well those groups predict
charges for new cases.

The slide contrasts questions about the past with questions about what might
happen next. That's useful but not a rigid split: predictive analytics, data
mining, and data science can overlap, just as descriptive analytics, data
analysis, and business intelligence can.

### PDF page 19 · The data science skill set

**Coding** lets you turn a one-time spreadsheet fix into repeatable steps.
**Math and statistics** help you choose a baseline, measure errors, and tell
whether a group comparison rests on enough records. **Domain expertise** helps
you ask whether `charges` means a billed amount, an insurer payment, or
something else. Those are different outcomes even if each can be expressed in
dollars.

The slide's Venn diagram puts data science at the intersection of all three
skills. It labels coding plus math **machine learning**, and math plus domain
knowledge **traditional research**. Its “danger zone” is coding plus domain
knowledge without the math: you can build a tool that seems plausible without
checking whether its estimates are reliable. These are teaching labels, not
strict definitions. Analysts and data scientists often approach problems in
much the same way; data scientists may work with larger or more complex
datasets and more advanced algorithms, but none of those traits defines the role.

Communication matters before and after modeling. Before fitting anything, ask
the stakeholder what a useful estimate would enable. When a column surprises
you, follow up with the data owner, look up the documentation, and test more
than one explanation. Creativity helps you find an alternative when a desired
field isn't available; persistence helps you trace an error without quietly
dropping the troublesome rows.

## Learning from examples

### PDF page 20 · What machine learning learns from

In **machine learning**, an algorithm learns a pattern from examples instead
of relying on a rule written for every case. With **supervised learning**, the
training rows contain a known outcome, called a **target**. In the insurance
exercise, historical rows pair inputs such as `age` and `bmi` with the known
target `charges`. For spam detection, the known outcomes are categories rather
than numbers. The outcome doesn't have to lie in the future: recognizing spam
in a message that has already arrived is still supervised classification.
Forecasting house prices for the next 12 months is a supervised example
where timing *does* matter: train on earlier periods and check forecasts
against later periods, not a random mix of past and future observations.

With **unsupervised learning**, no target tells the algorithm what answer to
produce. You could group customer profiles by similarity without treating
`charges` as an answer key. You'd still need to decide which inputs define
similarity, how to handle differing scales, and whether any resulting group
is stable and useful. An algorithm can produce clusters without finding
anything a stakeholder should act on.
TV recommendations offer another example: a system can use patterns in
viewing histories to suggest shows to each viewer.

### PDF page 21 · Choosing an algorithm

Start with the output you want. **Regression** predicts a number, such as
charges; linear regression is an interpretable starting point, and
regularized regression can limit how strongly the fitted model relies on
individual inputs. **Classification** predicts a class or its probability,
such as whether a charge exceeds a threshold; logistic regression and
classification trees are examples. A time-series approach may be appropriate
when the goal is to forecast monthly totals in sequence rather than estimate
charges for individual records. The slide also lists k-nearest neighbors
(KNN) and Naïve Bayes (often used in text classification). Support vector
machines and neural networks can be used for either regression or
classification depending on how they're configured.

For unlabeled data, **k-means** forms groups by assigning examples to nearby
centers; **hierarchical clustering** shows nested groupings; and **principal
component analysis (PCA)** summarizes variation using fewer numeric
dimensions. The slide's other examples fit several purposes:

- **DBSCAN** finds dense groups; **anomaly detection** flags unusual observations
  and can be used without labels.
- **Factor analysis** models underlying factors; **t-SNE** is commonly used to
  visualize high-dimensional data.
- **Matrix factorization** can represent viewer and show interaction patterns
  for a **recommender system**; **association rule mining** finds items or events
  that tend to occur together.
- **Topic modeling** discovers recurring themes in documents without requiring
  predefined topic labels.

The application name alone doesn't determine the learning setup. Unlike a
recommender that searches for interaction patterns, one trained to predict
whether a viewer clicks uses that outcome as a label. Both natural language
processing (NLP) and deep learning span supervised and unsupervised techniques:
NLP can classify labeled emails or discover themes in unlabeled text; a deep
network can predict a labeled outcome or learn a compact representation by
reconstructing its inputs. **Reinforcement learning** is different again: an
agent chooses actions and learns from rewards, as in games or robotics.

## From a question to a result

### PDF page 22 · An iterative workflow

The workflow has six phases, but the arrows aren't a one-way schedule.

```text
Scope → Gather → Clean → Explore → Model → Share
           ↑                │
           └────────────────┘  Return if exploration exposes a data gap.
```

For example, suppose exploration reveals very few records for a group the
stakeholder cares about. You could gather more representative records, narrow
the scope to cases the data supports, or stop and explain the gap. Fitting a
more complicated model doesn't add evidence about unobserved cases.

### PDF page 23 · Scope the project

Write down who would use the result and what they'd do differently with it.
For a hypothetical training exercise, ask: **How accurately can we estimate
the recorded charge for a new case using only details available before billing?**
Agree on what one *case* means, when the prediction is made, which cases it
should cover, and how large an error would still be useful.

The output here is a number, so this is supervised regression if historical
examples contain known charges. If the stakeholder only needs a summary of
recorded charges, use descriptive analysis. If they want to discover similar
customer profiles and have no predefined labels, consider clustering instead.
These would be different projects, not different algorithms for the same
question.

### PDF page 24 · Gather the right data

Start with the course CSV and its documented fields. Check what one row
represents, how `charges` is defined, and which people and periods the file
covers. Candidate inputs might include `age`, `bmi`, and smoking status, but
verify each candidate is available at the moment the estimate would be made.
Making a field available in a historical file doesn't make it available for
prediction.

Other projects might gather files, query a database, or use a website or API.
Whatever the source, record where the data came from, what filters were
applied, and what isn't covered. If joining records from two sources, check
that the join doesn't multiply rows: attaching three payment entries to one
case should not silently turn that case into three independent examples.

### PDF page 25 · Clean without erasing valid differences

Check formats, data types, category labels, and missing values. A `bmi`
column read as text might contain an unexpected placeholder; inspect the
raw values before converting them. Normalize category labels only when they
mean the same thing, and don't turn a missing value into zero unless zero is
actually warranted. Restructure data when needed so each row matches the
unit defined in scope.

An unusually large charge is worth investigating, not automatically deleting.
It might be a recording error, or it might be a real case you'll want the
model to handle. Document the evidence and your rule for each change.
If you later **impute** missing BMI values with a median, calculate that
median on training data only and reuse it unchanged for validation and test
records.

The slide's iceberg illustration contrasts the visible model with the less
visible cleaning work underneath it. It cites an estimate that cleaning
takes 50–80% of data scientists' time; treat this as the slide's estimate,
not a universal benchmark. The share depends on the project and the state
of the source data.

### PDF page 26 · Explore before explaining

**Exploratory data analysis (EDA)** helps you understand distributions,
relationships, and gaps before committing to a model. Set aside the final
test data before using detailed exploration to make modeling choices. In
the development data, profile charges with a histogram and quantiles.
Compare the count, median, and spread of charges by smoking status, and use
a scatter plot to see whether the relationship between `bmi` and `charges`
looks similar across groups.

If one group has a much higher median, check its size and the range of
observations before reporting the difference. Overlapping distributions can
make a group median a poor estimate for individual cases. The comparison
may still be useful as a descriptive finding, without proving smoking
caused any particular bill or committing you to using smoking status in a
real decision.

### PDF page 27 · Train, compare, and test

A **feature** is an input to the model. Feature selection decides which
inputs to include; feature engineering transforms available inputs into
a useful representation, such as encoding a category. Leave out a
post-billing total even if it looks highly predictive: because it wouldn't
be available at prediction time, using it would cause **data leakage**.

- **Training records** fit the model and any data-dependent preprocessing.
  Establish a baseline, for example by predicting the training median charge
  for every case.
- **Validation records** help compare choices. Try a simple regression and
  compare its **mean absolute error (MAE)** with the baseline's on the same
  records. MAE averages the size of misses in the original units: if two
  predictions miss by $500 and $1,500, their MAE is $1,000.
- **Test records** estimate performance after you've settled on an approach.
  Repeatedly choosing features or models based on test scores turns the test
  set into another validation set.

If the regression offers little improvement, report that. A simpler baseline
can be easier to explain and maintain, and a poor result may point to a data
limitation rather than a need for more algorithms.

### PDF page 28 · Share what the result can support

Lead with the original question and what the answer means for the stakeholder.
Rather than “we trained a regression,” explain how large its typical errors
were relative to the baseline and whether they're small enough for the
intended use. Keep model settings in an appendix if the audience needs them.
Include limitations: a good average score can still hide large
misses for expensive cases or poor performance in groups with few examples.
Don't present a practice test score as evidence that the model can set prices.

The next step might be a short brief, collecting more data, or deciding not
to use the estimate. If a model is deployed, distinguish launch from ongoing
evaluation: someone should check that expected inputs are still available and
monitor errors once actual outcomes arrive.

## Bringing it back to regression

### PDF page 29 · Where regression fits

Regression answers a numeric prediction question. It appears late in the
workflow because the target definition, data quality, split strategy, and
available inputs determine what the model can learn. A regression fitted to well-formatted data
can still answer the wrong question—for example, if its output is a billed
amount but the stakeholder actually wanted to estimate what a customer pays.

Before comparing models, make sure you can explain the target and units,
name a baseline, and say how you'll judge a useful improvement without
consulting the final test set.

### PDF page 30 · Takeaways and self-check

Pick an approach based on the decision, not the tool you want to practice.
Work backward from the target and timing to the data, and use domain knowledge
alongside statistics and code. Start with a clear question and a simple
benchmark; share where the answer works, where it doesn't, and what to do next.
The same regression workflow applies beyond insurance charges: the target
could be revenue, website traffic, or order volume.

1. Why is predicting `charges` supervised regression, and what would an
   unsupervised version of the exercise ask?
2. A billing total appears in the historical file, but is entered only after
   the recorded charge is known. Should it be a feature?
3. A regression has lower validation MAE than the baseline but still makes
   large errors in an important group. What would you tell the stakeholder?

**Answers**

1. The training rows provide known numeric targets. An unsupervised project
   could group cases by similar profiles without using charges as answer labels.
2. No. It isn't available when the prediction is made, so it would leak
   information. A better-looking score from that input wouldn't carry over
   to the intended use.
3. Report both the overall improvement and the group's errors, along with
   its sample size. Check whether the errors make the intended use unsuitable;
   consider narrowing the scope or collecting more representative data.

Next: [03 · Regression 101](03-regression-101.md) looks at how regression turns
input features into a numeric prediction.
