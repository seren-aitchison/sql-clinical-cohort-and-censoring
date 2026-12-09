WITH cohort_flags AS (
  SELECT
    subject_id,
    arm,
    follow_up_days,
    event_observed,
    CASE WHEN event_observed = 1 THEN 'Event' ELSE 'Censored' END AS outcome_status,
    CASE WHEN follow_up_days IS NULL OR arm IS NULL THEN 1 ELSE 0 END AS missing_flag
  FROM clinical_cohort
)
SELECT
  COALESCE(arm, 'Unknown') AS treatment_arm,
  outcome_status,
  COUNT(*) AS n_subjects,
  SUM(missing_flag) AS n_missing_records,
  ROUND(AVG(follow_up_days), 1) AS mean_follow_up_days
FROM cohort_flags
GROUP BY COALESCE(arm, 'Unknown'), outcome_status
ORDER BY treatment_arm, outcome_status;
