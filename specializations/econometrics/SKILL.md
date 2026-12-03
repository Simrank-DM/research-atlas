---
name: econometrics
description: Econometrics and economics module - causal identification with observational data (fixed effects, difference-in-differences, instrumental variables, regression discontinuity, matching), panel data, demand and price elasticity estimation, time-series econometrics, forecasting evaluation, and economic interpretation. Use for "econometrics", "elasticity", "panel data", "DiD", "instrumental variable", "causal effect from observational data", "economic impact", "price sensitivity".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: specialization
---

# Econometrics

## Procedure

1. Write the estimand in words and as a model. What variation identifies it?
2. Draw the causal diagram (Mermaid DAG): confounders, mediators, colliders.
3. Choose the strategy (FE, DiD, IV, RDD, matching, synthetic control) and list its assumptions; plan diagnostics (pre-trends, first-stage F, bandwidth sensitivity, balance).
4. Run in code (`statistical-analysis/references/regression-econometrics.md`), cluster SEs appropriately, log runs.
5. Report the estimate, interval, diagnostics and the assumptions a skeptic would attack.

References: [references/theories.md](references/theories.md).
