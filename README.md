# Customer retention

Can prior usage identify subscribers at risk of leaving?

![Desktop preview](preview.png)

## Run locally

Open index.html for the saved report. To regenerate, use Python 3.12 in a virtual environment and run these commands from this folder.

```sh
python -m pip install -r requirements.txt
python run.py
python test_report.py
```

The script uses NumPy seed 42 and synthetic data. results.csv contains the report rows and metrics.json contains the headline values. Run assertions are in run.py. Generated database files are local scratch. Editing the source and rerunning replaces the report.

If scikit-learn is installed it is preferred. The recorded run used a NumPy gradient descent fallback. Small differences are expected between optimizers.

## Implementation

Python, pandas, NumPy

The last 400 accounts are held out. Standardization uses training rows only. A logistic model ranks simulated cancellations. The synthetic relationship is known and cannot establish real-world performance.

## Reproduce the check

Run twice with identical input and verify the same CSV and metrics. Try the filter in the saved report.

## Recorded result

ROC AUC = 0.715 | Precision = 54.3% | Recall = 41.5%. Synthetic example only.

[Mobile capture](mobile.png) · [راهنمای فارسی](GUIDE.fa.md)

This independent portfolio sample was generated with AI assistance. It is not a commissioned client project. See LICENSE for usage terms.
