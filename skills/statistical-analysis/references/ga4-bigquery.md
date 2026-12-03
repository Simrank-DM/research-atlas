# GA4 BigQuery export

- Tables: `events_YYYYMMDD` (and `events_intraday_`). Always filter `_TABLE_SUFFIX BETWEEN 'YYYYMMDD' AND 'YYYYMMDD'` to control cost.
- Grain: one row per event. Decide the analysis grain (event, session, user, day) before aggregating.
- Event params: `(SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'page_location')`.
- Sessions: `CONCAT(user_pseudo_id, CAST((SELECT value.int_value FROM UNNEST(event_params) WHERE key='ga_session_id') AS STRING))`.
- Check denominators: users vs sessions vs events; GA4 UI numbers can differ from raw export (thresholding, modelling, time zone). Reconcile and explain.
- Save every SQL file and a result snapshot with the run ID.
