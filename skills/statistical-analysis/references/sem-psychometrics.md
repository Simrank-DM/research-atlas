# EFA, CFA and SEM

1. **Items:** reverse-code first; check item distributions (skew, ceiling).
2. **EFA** (structure unknown): KMO > .6, Bartlett significant; parallel analysis for factor count; oblique rotation (oblimin) when factors correlate; drop items with loadings < .40 or cross-loadings > .30 only with a stated reason.
3. **CFA** (structure from theory): estimator MLR for non-normal Likert (WLSMV if 4 or fewer categories). Report χ²(df), CFI, TLI, RMSEA [90% CI], SRMR. Common cutoffs (Hu & Bentler, 1999) are guidelines, not laws: CFI/TLI ≥ .95, RMSEA ≤ .06, SRMR ≤ .08.
4. **Reliability/validity:** α and ω ≥ .70; CR ≥ .70; AVE ≥ .50; discriminant validity via HTMT < .85 (or .90).
5. **Common method bias:** procedural remedies first; Harman's single-factor test is weak; a marker variable or common latent factor is better.
6. **Structural model:** specify from theory; report standardized paths with CIs; R² for endogenous variables.
7. **Mediation:** bootstrap the indirect effect (5,000+), report the CI; do not use Baron & Kenny steps alone.
8. **Moderation:** latent interaction (e.g., product indicators or LMS) or multi-group invariance (configural → metric → scalar) for group moderators.
9. **Modification indices:** only theory-justified changes; report every change.

lavaan sketch: `assets/cfa_template.R`.
