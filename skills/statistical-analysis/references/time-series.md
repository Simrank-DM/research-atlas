# Forecasting protocol

1. Record target, frequency, time range, forecast horizon, and what's known in advance (promotions, holidays).
2. Plot; check seasonality, trend, breaks (e.g., COVID period).
3. Split by time only: rolling-origin (time-series) cross-validation. Never random splits. No future information in features (leakage).
4. Baselines first: naive, seasonal naive, mean. A model must beat these to be worth reporting.
5. Candidates: ETS, ARIMA/SARIMA, regression with ARIMA errors, Prophet, gradient boosting on lagged features.
6. Metrics: MAE, RMSE, MASE (scale-free), and interval coverage for prediction intervals.
7. Report point forecasts with intervals and the backtest table.
