# Meta-analysis and effect extraction

1. **Extraction schema** approved before coding (study ID, sample n per group, design, outcome measure, statistic type, values, page anchor, moderators).
2. **Extract exactly what is reported** with an anchor. Missing values stay missing; contact authors or exclude with reason.
3. **Convert** to a common metric (r, d/g, log OR) with standard formulas in code; log the formula used per study.
4. **Dependence:** multiple effects per study → multilevel model or robust variance estimation.
5. **Model:** random effects (REML); report pooled estimate, CI, prediction interval, τ², I².
6. **Heterogeneity:** pre-specified moderators (meta-regression).
7. **Bias:** funnel plot, Egger's test (with caution), sensitivity analyses (leave-one-out).
8. **AI-assisted coding:** compare AI labels with a human-coded benchmark subset; report Krippendorff's α per field; adjudicate disagreements; AI codes never enter the pooled dataset without human confirmation.
