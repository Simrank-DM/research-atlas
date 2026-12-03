# Assumption checks

| Model | Check | If violated |
|---|---|---|
| OLS | Linearity (residual vs fitted), homoscedasticity (Breusch–Pagan), normal residuals (QQ; matters less with large n), independence, multicollinearity (VIF > 5–10) | Transform, robust (HC3) SEs, add terms, cluster SEs |
| Logistic | Linearity in logit for continuous predictors, no perfect separation, enough events per predictor | Splines, Firth regression |
| ANOVA | Normality within groups, equal variances (Levene) | Welch ANOVA, Kruskal–Wallis |
| Time series | Stationarity (ADF/KPSS), autocorrelation of residuals (Ljung–Box) | Differencing, ARIMA terms |
| Panel | Serial correlation, cross-sectional dependence | Clustered/Driscoll–Kraay SEs |
| SEM | Multivariate normality, sample size (≥200 rough guide; depends on model) | MLR/bootstrap; simplify model |
