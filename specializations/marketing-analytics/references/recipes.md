# Recipes

**RFM:** recency (days since last order), frequency (orders in window), monetary (revenue in window); score quintiles 1–5; segment rules (e.g., 5-5-5 champions); validate that segments differ in future behavior (holdout period).

**CLV (simple):** margin × retention / (1 + discount − retention) for subscription-like data; for non-contractual retail use BG/NBD + Gamma-Gamma (`lifetimes` / `CLVTools`). Report assumptions.

**Cohorts:** group by acquisition month; retention and revenue per cohort by months since acquisition; heatmap.

**Funnel:** define steps by events; count unique users per step within a session or window; conversion per step; segment by channel/device.

**Attribution:** compare last-click, first-click, linear, data-driven; treat all as descriptive. Incrementality needs geo-lift, holdouts or MMM.

**MMM:** weekly spend by channel, adstock + saturation transforms, controls (price, seasonality, promotions); Bayesian MMM (e.g., PyMC-Marketing, Robyn, Meridian) with priors stated; validate with holdout weeks and lift tests.

**A/B test:** pre-register metric, MDE, sample size, duration; no peeking without sequential methods; check sample ratio mismatch; report effect with CI.
