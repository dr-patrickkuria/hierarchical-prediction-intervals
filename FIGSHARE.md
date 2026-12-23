# Figshare entry

Copy these into the Figshare form.

**Title:** Prediction intervals for regional totals: Python code and simulated experiment

**Item type:** Software

**Authors:** Patrick Kuria

**Categories (choose the closest):** Time series and spatial modelling; Computational statistics

**Keywords:** forecasting, prediction intervals, bootstrap, time series, uncertainty, python, simulated data

**Licence:** MIT

**Description:**

How uncertain is a regional total when many sites rise together? This item contains a tested Python implementation and a repeatable experiment that answers the question on simulated data.

Resampling every site in step covered 86% of actual weeks against a 90% target. Treating sites as independent covered 22%. Adding up each site's own limits covered 92%, with intervals 19% wider.

Limitation: The joint method still falls a little short of 90%, and it does not account for uncertainty in the fitted trend.

Contents: source code in src, tests in tests, run.py to repeat the experiment with a fixed seed, results.json with the reported figures, and cover.png. Requires Python 3.10 or later; the packages needed are listed in pyproject.toml. All data is simulated, and no employer or customer data is included.

**Files:** upload cover.png and a zip of this repository.
