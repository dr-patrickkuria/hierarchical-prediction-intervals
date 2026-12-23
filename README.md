# Prediction intervals for regional totals

![Prediction intervals for regional totals](cover.png)

How uncertain is a regional total when many sites rise together?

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

The method is in `src/hpi/core.py`, with a short note on each function. The tests in `tests/` check it against small cases worked out by hand and against cases that should fail.

## Limits

The joint method still falls a little short of 90%, and it does not account for uncertainty in the fitted trend.

All data is simulated. This repository contains no employer or customer data.
