# Insights summary

The project uses generated synthetic values, so these observations describe only the sample, not a real class. From the included 20 rows, 18 have marks and 2 have absent marks. Eight students are below the assumed 75% attendance threshold. Sixteen of the 18 scored students meet the assumed passing score, giving an 88.89% pass rate. All 20 calculated grades match the hand-checked expected grades. S001 has the highest marks (95) and is also below the attendance threshold.

Use the generated charts in `reports/charts/` to verify these statements after running the pipeline. Do not present synthetic results as institutional findings.

## Recommendations

- Confirm grade bands, passing criteria, attendance threshold, and tie-break policy with the institution before using real records.
- Investigate each absent-mark and low-attendance record through the appropriate authorized process; the dashboard is a flagging aid, not a decision system.
- Add subject, term, and date fields only if they are available from an approved source and required for the project.
