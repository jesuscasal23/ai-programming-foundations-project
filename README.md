# Expedia Hotel Search — Data Workflow

## Project Description

A reproducible data workflow (ingestion, cleaning, exploratory analysis, and visualization) built on a random sample of the Expedia hotel search dataset. This is the foundation project for later ML, deep learning, and agentic AI work, and includes a forward-looking analysis preparing the data for a future ranking model.

**Dataset:** Personalize Expedia Hotel Searches (Kaggle, ICDM 2013)
https://www.kaggle.com/c/expedia-personalized-sort

(`expedia_sample.csv` is a 200,000-row seeded random sample of the original `train.csv`, built inside the notebook.)

## How to Run

1. `python3 -m pip install -r requirements.txt`
2. `python3 -m jupyter notebook`
3. Open `data_workflow.ipynb` and run all cells top to bottom (Kernel → Restart & Run All).

The notebook downloads nothing itself — it reads the original `train.csv` from a local path defined near the top of the Ingestion section, which you'll need to point at your own copy of the Kaggle file.

## Bias Awareness

The biggest bias risk in this project isn't a cleaning mistake — it's structural. `click_bool` reflects a mix of true hotel quality and *where the hotel was shown*, because Expedia's own ranking algorithm chose that position using its own estimate of relevance. Treating clicks as a clean signal of user preference, without accounting for this, would risk any downstream model simply re-learning Expedia's existing ranking algorithm rather than discovering anything new. The notebook's Further Investigation section addresses this directly by comparing click behavior in randomly-ordered searches against Expedia-ranked ones, which isolates how much of the click pattern is genuine position bias versus the algorithm already having done its job well. A narrower risk sits in the cleaning thresholds themselves: the 50%-missingness column-drop cutoff and the 99th-percentile price-outlier cutoff are both defensible but somewhat arbitrary choices, and a different threshold could shift results slightly — worth a sensitivity check before trusting any finding built on the edge of those cutoffs.

## Future Integration Reflections

**Machine learning.** This workflow is close to being ML-ready but not there yet. The clearest gap is that `position` needs to stop being treated as an ordinary feature — either dropped from the model entirely or corrected for via propensity weighting, since a model trained naively would just reproduce Expedia's existing ranking. Feature engineering (like the group-relative price feature tested here) and a proper `srch_id`-grouped, chronological train/test split still need to happen before any model training.

**Neural networks.** The current tabular, mostly-numeric feature set (price, ratings, counts, booleans) is well suited to a standard feed-forward network or gradient-boosted tree ranker without much adaptation. If a deep learning approach is used, `srch_id` groups would likely be fed in as ranked lists (a listwise or pairwise ranking loss, not plain binary classification), and the sparse competitor columns dropped here could instead be revisited as embeddings if a neural model is expected to tolerate sparsity better than a linear model does.

**Agentic AI.** The cleaning and sampling functions built here are already reusable, parameterized building blocks (`drop_sparse_columns(threshold=...)`, `filter_price_outliers(upper_quantile=...)`) — exactly the shape of tool an agent could call autonomously against a new sample or a refreshed data pull, rather than a human re-running fixed code. A natural next step is wrapping this notebook's steps as callable tools an agent could orchestrate: pulling fresh data, re-running the quality checks from the Cleaning section, and flagging when a metric (like the click/position gap) drifts from what's reported here.

## Reproducibility

- `requirements.txt` is generated via `pip freeze` and pins every package to an exact version.
- The working sample is built with a fixed random seed (`SEED = 42`), so the same 200,000 rows are drawn every time, on any machine.
- Full detailed write-up, methodology, and citations: see `module_summary.pdf`.
