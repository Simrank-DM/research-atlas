"""OLS with robust SEs. Replace variable names. Log the run with scripts/new_run.py."""
import pandas as pd
import statsmodels.formula.api as smf

df = pd.read_csv("data/processed/dataset_v1.csv")
model = smf.ols("outcome ~ predictor + control1 + control2", data=df).fit(cov_type="HC3")
print(model.summary())
model.summary2().tables[1].to_csv("results/ols_coefficients.csv")
