# Design guide

| Design | Best for | Main threats | Typical analysis |
|---|---|---|---|
| Between-subjects experiment | Causal effect of a manipulation | External validity, demand effects, weak manipulation | t-test/ANOVA/regression |
| Within-subjects experiment | Sensitivity with fewer participants | Carryover, order effects (counterbalance) | Repeated-measures, mixed models |
| Field experiment / A/B test | Causal effect in real behavior | Interference, novelty effects, peeking | Difference in means, CUPED, Bayesian A/B |
| Cross-sectional survey | Associations, measurement models | Common method bias, self-report, causality | CFA/SEM, regression |
| Longitudinal survey/panel | Change over time, temporal order | Attrition, measurement invariance | Panel models, growth models |
| Interviews | Meanings, processes, early theory | Researcher bias, small samples | Thematic analysis |
| Focus groups | Group norms, reactions to concepts | Dominant voices, conformity | Thematic/content analysis |
| Content analysis | Patterns in texts, ads, reviews, social posts | Coding reliability, sampling of content | Coding + κ/α, frequencies, models |
| Secondary / observational data | Scale, real behavior | Confounding, measurement fit | Regression, econometrics |
| Quasi-experiment (DiD, RDD, IV) | Causal inference without randomization | Assumptions (parallel trends, exclusion) | Econometric estimators |
| Mixed methods | Explain numbers or build measures | Integration done superficially | Sequential or convergent design |
| Systematic review / meta-analysis | Summarize all evidence | Search and publication bias | PRISMA, random effects |

Power: use the smallest effect size of interest or an effect from a comparable study (cite it); G*Power or `pwr`. For SEM, simulate (`simr`, `simsem`) rather than rule-of-thumb only.
