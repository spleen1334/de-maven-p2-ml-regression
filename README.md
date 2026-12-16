# Regression with Python

Learning materials for Maven Analytics’ **Data Science in Python, Part 2**,
taught by Chris Bruehl. This course builds on Part 1 (Data Prep & EDA) with
linear regression, model evaluation, regularization, and time-series forecasting.

## Start here

1. Follow the [setup guide](docs/setup.md) to launch JupyterLab.
2. Open the [Section 4 EDA demo](notebooks/demos/01_EDA_Demos.ipynb). Explanations
   and figures are inline; the original course PDF is not required.
3. Run the demo, attempt the exercise, and compare your results with the
   solution. Use the [dataset guide](docs/data_guide.md) to find inputs and the
   [lecture notes](docs/lectures/README.md) for optional foundations or review.

## Learning map

The numbers in this table follow the repo's study sequence. The [video appendix](docs/video-appendix.md)
follows Udemy's section numbering, which differs after Section 9 because Udemy
numbers projects as sections. Notebook filenames use their own sequence: for
example, Section 4 starts with `01_EDA_Demos.ipynb`.

| Course section | Lecture or demo | Practice | Solution |
| --- | --- | --- | --- |
| 1 · Welcome and setup | [Setup guide](docs/setup.md) | — | — |
| 2 · Intro to Data Science | [Lecture notes](docs/lectures/02-intro-to-data-science.md) | Self-check in the notes | — |
| 3 · Regression 101 | [Lecture notes](docs/lectures/03-regression-101.md) | Self-check in the notes | — |
| 4 · Pre-modeling Data Prep & EDA | [Demo](notebooks/demos/01_EDA_Demos.ipynb) | [Exercise](notebooks/exercises/01_EDA_assignments.ipynb) | [Solution](notebooks/exercises/solutions/01_EDA_solutions.ipynb) |
| 5 · Simple linear regression | [Demo](notebooks/demos/02_Regression_Demos.ipynb), [case study](notebooks/demos/02_Simple_Regression_Case_Study.ipynb) | [Exercise](notebooks/exercises/02_simple_regression_assignments.ipynb) | [Solution](notebooks/exercises/solutions/02_simple_regression_solutions.ipynb) |
| 6 · Multiple linear regression | [03 Demo](notebooks/demos/03_multiple_regression_demos.ipynb), [03.1 Mean Error Metrics](notebooks/demos/03_1_mean_error_metrics.ipynb) (PDF pp. 95–96), [03.2 Adjusted R²](notebooks/demos/03_2_adjusted_r_squared.ipynb) (PDF p. 93) | [Exercise](notebooks/exercises/03_multiple_regression_assignments.ipynb) | [Solution](notebooks/exercises/solutions/03_multiple_regression_solutions.ipynb) |
| 7 · Model assumptions | [Demo](notebooks/demos/04_Assumptions_Demos.ipynb) | [Exercise](notebooks/exercises/04_assumptions_assignments.ipynb) | [Solution](notebooks/exercises/solutions/04_assumptions_solution.ipynb) |
| 8 · Model testing and validation | [Demo](notebooks/demos/05_Validating_Testing_Demos.ipynb) (PDF pp. 120–143) | [Exercise](notebooks/exercises/05_data_splitting_assignment.ipynb) | [Solution](notebooks/exercises/solutions/05_data_splitting_solution.ipynb) |
| 9 · Feature engineering | [Demo](notebooks/demos/06_feature_engineering_demos.ipynb) (PDF pp. 144–164) | [Exercise](notebooks/exercises/06_feature_engineering_assignment.ipynb) | [Solution](notebooks/exercises/solutions/06_feature_engineering_solutions.ipynb) |
| 10 · Regularized regression | [Demo](notebooks/demos/07_regularized_regression_demos.ipynb) (PDF pp. 168–192) | [Exercise](notebooks/exercises/08_regularization_assignments.ipynb) | [Solution](notebooks/exercises/solutions/08_regularization_solutions.ipynb) |
| 11 · Time-series analysis | [Demo](notebooks/demos/08_time_series_demos.ipynb) (PDF pp. 196–231) | [Exercise](notebooks/exercises/10_time_series_assignments.ipynb) | [Solution](notebooks/exercises/solutions/10_time_series_solutions.ipynb) |

<details>
<summary>Section 5 · Find a PDF slide in the notebooks</summary>

| PDF pages | Where to look |
| --- | --- |
| 60–61 | [Demo intro](notebooks/demos/02_Regression_Demos.ipynb): the title card is skipped; the intro gives the lesson goals. |
| 62–67 | [The linear regression model](notebooks/demos/02_Regression_Demos.ipynb#1.-The-linear-regression-model): diamond plot, equation, and the three least-squares comparisons. |
| 68–73 | [Regression in statsmodels](notebooks/demos/02_Regression_Demos.ipynb#2.-Regression-in-statsmodels), then interpreting the coefficients and making predictions. |
| 74–80 | [Evaluating the fit](notebooks/demos/02_Regression_Demos.ipynb#5.-Evaluating-the-fit): R², the four F-test steps, and coefficient t-tests. |
| 81–82 | [Residual plots](notebooks/demos/02_Regression_Demos.ipynb#6.-Residual-plots): toy example and diamond plot. |
| 83–84 | [Insurance case study](notebooks/demos/02_Simple_Regression_Case_Study.ipynb) and [computer-price assignment](notebooks/exercises/02_simple_regression_assignments.ipynb). |
| 85 | [Key takeaways](notebooks/demos/02_Regression_Demos.ipynb#Key-takeaways-and-practice). |

</details>

<details>
<summary>Section 10 · Find a regularized regression slide in the demo</summary>

This is Udemy Section 11. The slides use diamond prices for the worked examples;
the demo runs on insurance charges. The page numbers below refer to the PDF,
not the video order.

| PDF pages | Where to look |
| --- | --- |
| 168–172, 174–176 | [Demo](notebooks/demos/07_regularized_regression_demos.ipynb), **What is regularized regression?** and **Standardize before fitting**: OLS vs. regularization, the fitting workflow, and the before/after carat example. |
| 173, 177–180 | **Ridge regression (L2)**: squared-coefficient objective, initial fit, scores versus alpha, and the slide’s coefficient paths. **Ridge cross-validation** uses a pipeline grid search instead of `RidgeCV`. |
| 182–184 | **Lasso regression (L1)**: absolute-value objective, diamond score and coefficient plots, and an insurance coefficient fit. **Lasso cross-validation** contrasts the diamond `LassoCV` result with the insurance grid search. |
| 186–189 | **Elastic Net regression (L1 and L2)**: combined objective, `l1_ratio`, and both diamond plots; runnable code sweeps the mix at fixed alpha only. **Elastic Net cross-validation** contrasts the diamond `ElasticNetCV` result with the insurance grid search. |
| 181, 185, 190 | [Computer-price exercises](notebooks/exercises/08_regularization_assignments.ipynb). |
| 191–192 | **Recap: Regularized Regression Models**: cost functions, penalties, and when to use each model; **Key takeaways and practice** reinforces scaling and tuning. |

The [original insurance demo checkpoint](archive/notebook_checkpoints/demos/07_regularized_regression_demos-checkpoint.ipynb)
is available for comparison. The active demo keeps the 200-value manual alpha
grid but fits scaling within each cross-validation fold and uses the test rows
only for the final comparison.

</details>

<details>
<summary>Section 11 · Find a time-series slide in the demo</summary>

This is Udemy Section 13. The numbers below are PDF pages, not video numbers.

| PDF pages | Where to look |
| --- | --- |
| 196–200 | [Demo intro](notebooks/demos/08_time_series_demos.ipynb): choose the time unit and read a series as a line chart. |
| 201–205 | **See the pattern before fitting a model**: the sales slides compare rolling windows and illustrate exponential smoothing. The runnable demo compares 3-, 6-, and 12-month rolling means of Madrid temperatures, applies a 720-observation rolling mean to the hourly readings, and compares exponential smoothing at alpha 0.1 and 0.4 on the monthly series. |
| 207–210 | **Decomposition**: compare additive and multiplicative patterns; the additive demo compares a deliberately mismatched 6-month period with the annual 12-month period for Los Angeles taco stand counts. |
| 211–220 | **How the ACF reveals a weekly cycle** steps through daily lags 0, 1, 3, and 7 (pp. 211, 212, 214, 218), then shows weekly peaks and the hourly temperature example (pp. 219–220). **Read autocorrelation after differencing** explains the effect of trend and plots the ACF of monthly changes in taco stand counts. |
| 222–229 | **Forecast future temperatures from past data**: the slides use hourly weather and trend-and-season OLS. The notebook compares month-of-year OLS (no trend term) and Prophet on the same four monthly means. |
| 206, 221, 230 | [Time-series exercises](notebooks/exercises/10_time_series_assignments.ipynb). |
| 231 | **Key takeaways and practice**. |

</details>

## Projects

| Project | When to start | Solution |
| --- | --- | --- |
| [Regression modeling](notebooks/projects/07_regression_modelling_project.ipynb) | After Section 9 | [Solution](notebooks/projects/07_regression_modelling_project_solutions.ipynb) |
| [Regularized regression](notebooks/projects/09_regularized_regression_project.ipynb) | After Section 10 | [Solution](notebooks/projects/09_regularized_regression_project_solution.ipynb) |
| [Time-series forecasting](notebooks/projects/11_time_series_project.ipynb) | After Section 11 | [Solution](notebooks/projects/11_time_series_project_solutions.ipynb) |

The [historical checkpoints](archive/notebook_checkpoints/README.md) are kept
for reference, not as part of the learning sequence.
