# Method map

| Question | Data | Method | R / Python |
|---|---|---|---|
| Compare 2 group means | Continuous outcome, independent groups | Welch t-test (default over Student's) | `t.test()` / `scipy.stats.ttest_ind(equal_var=False)` |
| Compare 3+ groups | Continuous | One-way ANOVA (Welch if variances differ) + post hoc | `aov`, `oneway.test` / `statsmodels` |
| Factorial experiment | Continuous, 2+ factors | Factorial ANOVA / linear model with interactions | `lm(y ~ a*b)` |
| Association, categorical | Counts | Chi-square / Fisher; Cramér's V | `chisq.test` / `scipy.stats.chi2_contingency` |
| Predict continuous | Mixed predictors | OLS regression (+ robust SEs) | `lm`, `sandwich` / `statsmodels.OLS` |
| Predict binary | Mixed | Logistic regression; report odds ratios/marginal effects | `glm(family=binomial)` / `statsmodels.Logit` |
| Latent constructs | Likert multi-item | CFA → SEM | `lavaan` / `semopy` |
| Mediation | X→M→Y | Bootstrap indirect effect (≥5,000 draws) | `lavaan` / `pingouin.mediation_analysis` |
| Moderation | X×W | Interaction term, mean-centred, simple slopes | `interactions` pkg / manual |
| Repeated measures/panel | Units over time | Mixed models; FE/RE panel | `lme4`, `plm` / `linearmodels` |
| Causal from observational | Policy/treatment timing | DiD, IV, RDD, matching (state assumptions) | `fixest`, `MatchIt` / `linearmodels` |
| Forecast | Time series | Baseline (naive/seasonal naive) vs ETS/ARIMA/Prophet; rolling-origin CV | `fable` / `statsforecast` |
| Segmentation | Behavioral data | RFM, k-means/LCA; validate stability | `stats::kmeans`, `poLCA` / `sklearn` |
| Agreement between coders | Categorical labels | Krippendorff's α (any n coders, missing ok); Cohen's κ (2 coders) | `irr` / `krippendorff` |
| Pool studies | Effect sizes | Random-effects meta-analysis | `metafor` |
| Sample size | Planned test | Power analysis (state effect size source) | `pwr`, `simr` / `statsmodels.stats.power` |
