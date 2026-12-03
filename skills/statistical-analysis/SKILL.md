---
name: statistical-analysis
description: Plans, runs and reports quantitative and qualitative analysis in R, Python, SQL, Quarto or Jupyter - data cleaning, EDA, reliability and validity, EFA, CFA, SEM, regression, mediation and moderation, ANOVA, econometrics, time series and forecasting, meta-analysis and effect-size extraction, inter-rater reliability, power analysis, content and thematic analysis. Every reported number comes from executed code with a run ID. Use for "analyze my data", "run a regression", "SEM", "CFA", "lavaan", "Cronbach", "mediation", "forecast", "power analysis", "effect size", "Krippendorff", "thematic analysis", "interpret my output".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: methods
---

# Statistical analysis

No number appears in a deliverable unless code produced it and the run is logged in `runs.csv`. Explaining a method is fine without running anything; reporting a result is not.

## Procedure

1. **Plan before touching data.** From the passport: question, hypotheses, design, unit of analysis, outcome(s), predictors, covariates. Pick the method with `methodology-selector` or [references/method-map.md](references/method-map.md). Write the analysis plan to `04-projects/<id>/analysis-plan.md`. For confirmatory work, the plan is approved (CHECKPOINT) before results are seen.
2. **Protect raw data.** Read from `data/raw/` (read-only); write cleaned data to `data/processed/<dataset>_<version>`.
3. **Data dictionary.** Variables, types, coding, reverse-scored items, missing codes (`templates/data-dictionary.csv`).
4. **Clean and check:** duplicates, impossible values, attention checks, straight-lining, missingness pattern (MCAR test or pattern table), outliers (rule stated in advance). Log every exclusion with counts.
5. **EDA:** distributions, correlations, group sizes. Plots saved to `results/`.
6. **Measurement** (if latent constructs): reliability (α and ω), EFA when structure is uncertain, CFA when theory specifies it; CR, AVE, HTMT/Fornell–Larcker. See [references/sem-psychometrics.md](references/sem-psychometrics.md).
7. **Model.** Fit the planned model. Check assumptions ([references/assumptions.md](references/assumptions.md)). If an assumption fails, say what you did (robust SEs, transformation, nonparametric test, bootstrapping) and why.
8. **Run log.** `python scripts/new_run.py --project <id> --script <path> --output <path> --spec "<model>"` appends to `runs.csv`. Record seed, package versions (`sessionInfo()` / `pip freeze` excerpt).
9. **Report** using [references/reporting.md](references/reporting.md): estimate, uncertainty (CI or SE), test statistic, df, p, effect size, n. Interpret in plain language and match the language to the design (no "effect" from cross-sectional data without qualification).
10. **Hand off** to `research-reproducibility` for a rerun check before the numbers go into a final draft.

## Specific protocols

- [references/method-map.md](references/method-map.md) — which test for which question and data
- [references/sem-psychometrics.md](references/sem-psychometrics.md) — EFA, CFA, SEM, mediation/moderation (lavaan, semopy)
- [references/regression-econometrics.md](references/regression-econometrics.md) — OLS, logit, panel FE/RE, IV, DiD
- [references/time-series.md](references/time-series.md) — forecasting with time-ordered validation
- [references/meta-analysis.md](references/meta-analysis.md) — effect extraction, conversion, pooling, inter-rater reliability
- [references/qualitative.md](references/qualitative.md) — interviews, focus groups, content and thematic analysis
- [references/ga4-bigquery.md](references/ga4-bigquery.md) — GA4 export in BigQuery: grain, UNNEST, denominators
- [assets/cfa_template.R](assets/cfa_template.R), [assets/regression_template.py](assets/regression_template.py)

## Never

- Guess a statistic, round toward significance, or drop outliers after seeing results without reporting it.
- Report a model that wasn't run, or numbers from a different run than the one cited.
- Present p < .05 as proof, or non-significance as "no effect".
