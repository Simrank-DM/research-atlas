---
name: marketing-analytics
description: Marketing analytics module - KPI design, GA4/BigQuery analysis, funnel and cohort analysis, RFM and CLV, segmentation, attribution and marketing mix modelling, A/B and incrementality testing, campaign and social analytics, forecasting, competitive intelligence, TAM/SAM/SOM sizing. Use for marketing data questions, "analyze campaign performance", "RFM", "customer lifetime value", "segment my customers", "attribution", "MMM", "A/B test", "GA4", "market size", "dashboard KPIs".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: specialization
---

# Marketing analytics

Uses `statistical-analysis` for execution and `research-organizer` for run logging. Theory and method references: [references/theories.md](references/theories.md). Analysis recipes: [references/recipes.md](references/recipes.md).

## Procedure

1. **Decision first.** What decision will this analysis change? Name the KPI, its definition, grain (user/session/order/day) and the comparison (vs last period, vs control, vs target).
2. **Data contract.** Source tables, date range, filters, known tracking issues (consent mode, bot traffic, attribution windows). Validate row counts and totals against a second source where possible.
3. **Pick the recipe** (RFM, CLV, cohort, funnel, attribution, MMM, A/B, forecast, sizing).
4. **Run in code**, save SQL/R/Python and outputs with a run ID.
5. **Interpret** for the decision, with uncertainty, and say what the data cannot tell you (e.g., last-click attribution ≠ incrementality).
6. **Recommend a test** when the analysis is observational.

## Guardrails

- Correlation in observational marketing data is heavily confounded (targeting, seasonality, budget follows demand). Prefer experiments or quasi-experiments for "did X work".
- Platform-reported conversions are the platform's claim; reconcile with first-party data.
- Market sizing: show the formula and every input with source and date; give a range, not a point.
