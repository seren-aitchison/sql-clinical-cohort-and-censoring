import csv
import sqlite3
from pathlib import Path

sql_text = Path("sql/01_cohort_censoring_summary.sql").read_text(encoding="utf-8")
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE clinical_cohort (subject_id TEXT, arm TEXT, follow_up_days REAL, event_observed INTEGER)")
rows = [
    ("SUBJ_01", "Arm_A", 310.0, 1),
    ("SUBJ_02", "Arm_A", 420.0, 0),
    ("SUBJ_03", "Arm_A", 190.0, 1),
    ("SUBJ_04", "Arm_A", None, 0),
    ("SUBJ_05", "Arm_B", 250.0, 1),
    ("SUBJ_06", "Arm_B", 390.0, 0),
    ("SUBJ_07", "Arm_B", 155.0, 1),
    ("SUBJ_08", "Arm_B", 340.0, 0),
]
cur.executemany("INSERT INTO clinical_cohort VALUES (?, ?, ?, ?)", rows)
res = cur.execute(sql_text)
cols = [d[0] for d in res.description]
out_rows = res.fetchall()

out_path = Path("results/cohort_censoring_summary.csv")
with out_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    w.writerows(out_rows)
print(f"Wrote {len(out_rows)} rows to {out_path}")
