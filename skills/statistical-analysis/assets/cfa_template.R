# CFA template (lavaan). Replace construct and item names. Run with a run ID logged.
library(lavaan)
set.seed(20261202)
dat <- read.csv("data/processed/survey_v1.csv")

model <- '
  PERS  =~ pers1 + pers2 + pers3 + pers4
  TRUST =~ trust1 + trust2 + trust3
  PI    =~ pi1 + pi2 + pi3
'
fit <- cfa(model, data = dat, estimator = "MLR", missing = "fiml")
summary(fit, fit.measures = TRUE, standardized = TRUE, rsquare = TRUE)
fitMeasures(fit, c("chisq.scaled","df","cfi.robust","tli.robust","rmsea.robust","srmr"))
semTools::reliability(fit)       # alpha, omega, AVE
semTools::htmt(model, data = dat)
capture.output(sessionInfo(), file = "results/sessionInfo.txt")
