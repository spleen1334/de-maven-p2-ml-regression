# 13 · Split data at the forecast cutoff

Ask what you would have known at the moment you issued the forecast. In the
weather example, training observations come **before** the cutoff and the next
48 hours form the test window. Those future observations are for scoring,
not for fitting or selecting features.

![Weather time series with an earlier training segment and a subsequent 48-hour test window.](figures/time-series-split.png)

Randomly mixing dates could let the model train on observations later than a
date it is supposed to predict. Instead, choose a holdout window that matches
the horizon you need. If you tune across several cutoffs, keep the same
past-to-future order on every split.

*Figure: Maven Analytics, Data Science in Python: Regression, PDF page 223.*

**Try it:** The [time-series demo](../../notebooks/demos/08_time_series_demos.ipynb)
uses a monthly cutoff rather than an hourly one. Find the last training month
and the first forecast month.
