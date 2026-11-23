# 02 · Intro to Data Science

The same insurance dataset can answer two different questions: “What was the
typical charge in our records?” and “What charge should we expect for a new
customer?” The first summarizes observed data. The second asks for an estimate
when the answer is not yet known, so it needs a way to test how well the estimate
works on cases the model hasn't seen.

## Data science and machine learning

**Data science** uses data to answer questions and support decisions. It overlaps
with data analysis and business intelligence: a chart or summary may be all a
stakeholder needs. Predictive work adds a different challenge: finding a pattern
in past observations that holds up on new ones.

**Machine learning** is one set of tools within data science. Rather than writing
a rule for every case, you fit an algorithm to examples so it can predict an
outcome or find structure in the data. Choosing the question, checking data
quality, and explaining the results are data science work even when no model is
involved.

Doing that work well takes more than knowing an algorithm:

- **Coding** makes it possible to transform data and repeat an analysis.
- **Math and statistics** help you measure error and reason about uncertainty.
- **Domain knowledge** helps you tell whether an input or result makes sense
  for the decision at hand.
- **Communication and problem-solving** help you clarify vague requests and
  explain limits. Curiosity, creativity, and persistence help when the data
  contradicts your first guess; knowing how to find and assess documentation
  helps you get unstuck.

## Learning modes

| Mode | What the model learns from | Example tasks |
| --- | --- | --- |
| Supervised | Examples with known target values or labels | Estimate a numeric charge with linear regression; classify an email as spam or not spam with logistic regression. |
| Unsupervised | Examples without a supplied target | Use k-means to group customers with similar characteristics; use principal component analysis to summarize variation across many inputs. |

Supervised learning doesn't have to predict a future date: classifying an
existing email with an unknown label is still supervised. In unsupervised
learning, finding groups doesn't prove those groups are meaningful or useful.
Reinforcement learning is a different setup: an agent learns to choose actions
from rewards, as in a game. This course's starting point is supervised
**regression**, where the target is a number rather than a class.

## The workflow: estimating insurance charges

Consider a practice question using the [insurance dataset](../data_guide.md):
**How accurately can we estimate a new customer's recorded insurance charge
using information available before that charge is known?** The target is
`charges`; `age`, `bmi`, and smoking status are candidate inputs. This is a
practice estimate, not a pricing recommendation or a way to measure the causal
effect of any input.

1. **Scope.** Identify who would use the estimate, what decision it could inform,
   and how much error they could tolerate. If they only need to summarize past
   charges, skip the model.
2. **Gather.** Start with the course CSV. Check what one row represents, how
   `charges` is defined, and which cases the data covers. In other projects,
   relevant data may come from spreadsheets, databases, websites, or APIs.
3. **Clean.** Check types, missing values, inconsistent categories, and
   implausible values. Investigate unusual records rather than assuming they
   are errors. Document what you changed and why.
4. **Explore.** First set aside test records. On the remaining development
   data, plot charges against candidate inputs to see where patterns emerge and
   where they break down. A group difference can be useful without being causal.
5. **Model.** Use features that are available at prediction time, and learn
   any preprocessing from the same training rows used to fit the model.
   Compare a simple regression against a baseline, such as always predicting
   the training median. Use validation rows within the development set to
   compare models by an error measure such as mean absolute error. Save the
   test set for evaluating the final choice.
6. **Share.** Restate the question, summarize the size of errors in the same
   units as the charge, and explain where the estimate is unreliable. Recommend
   a next step, which might be collecting better data rather than deploying a
   model.

These steps often loop back. Exploring charges might raise a question about
which customers the dataset covers, sending you back to gathering or even
scoping. A more complex model won't fix a dataset that doesn't represent the
people you want to make predictions for.

## Self-check

1. Why is predicting `charges` a supervised regression task? What would a
   clustering question about the same customers look like?
2. A new column contains a billing total that's only entered after the charge
   is known. Why shouldn't it be an input to the estimate?

**Check your reasoning:** Historical rows provide known numeric targets for
regression. Clustering could group customers by similarities in their profiles
without using charges as a target. The billing total would leak information
that isn't available when the estimate needs to be made.

Next: [03 · Regression 101](03-regression-101.md) looks at how regression turns
input features into a numeric prediction.
