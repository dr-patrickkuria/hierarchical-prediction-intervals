# Prediction intervals for regional totals

![Prediction intervals for regional totals](cover.png)

How uncertain is a regional total when many sites rise together?

## Why it matters

A planner who buys capacity for a region needs one honest range, not forty separate ones. Adding up each site's worst case buys too much. Assuming sites move independently buys far too little, because weather, holidays and promotions push many sites up together.

## Result

Resampling every site in step covered 86% of actual weeks against a 90% target. Treating sites as independent covered 22%. Adding up each site's own limits covered 92%, with intervals 19% wider.

| Weeks inside the 90% interval | |
|---|---|
| Sites resampled together | 86% |
| Sites treated as independent | 22% |
| Site limits added up | 92% |

## Run it

```bash
pip install -e ".[test]"
pytest
python run.py
```

`run.py` repeats the experiment with a fixed seed and writes `results.json`.

## How it works

1. Simulate 200 networks of 40 sites whose weekly demand shares some shocks.
2. Fit a trend and yearly season to each site, and keep the forecast errors.
3. Resample blocks of consecutive weeks, using the same weeks for every site, so shared shocks and persistence survive.
4. Compare the regional interval with two common shortcuts over the next 12 weeks.

## Where it could be used

- Capacity planning across sites or regions
- Regional electricity or sales forecasts
- Teaching why correlation matters for totals

## What is in the repository

| File | Purpose |
|---|---|
| `src/hpi/core.py` | The method and the experiment |
| `tests/` | Small cases worked out by hand, and cases that should fail |
| `run.py` | Repeats the experiment with a fixed seed |
| `results.json` | The figures reported above |
| `CITATION.cff` | How to cite this work |

## Limits

The joint method still falls a little short of 90%, and it does not account for uncertainty in the fitted trend.

All data is simulated. This repository contains no employer or customer data.

## Author

Dr. Patrick Kuria, data scientist and researcher. [Portfolio](https://dr-patrickkuria.github.io)
