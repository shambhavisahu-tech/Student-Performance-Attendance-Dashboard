# Problem statement

The project brief calls for a dashboard that combines student marks and attendance to summarize class results. The dashboard must identify absent marks, flag attendance below a threshold, calculate grades and pass rate, and rank students with attendance as the tie-breaker. The project must also hand-check grades for 20 students and provide Python cleaning, Oracle SQL, Power BI reporting, data-quality reporting, and an insights summary.

## Objectives

- Retain and merge 20 synthetic student records across marks and attendance inputs.
- Count absent marks and students below the assumed attendance threshold without dropping records.
- Match all 20 calculated grades to the hand-checked expected grades.
- Calculate a documented pass rate and deterministic topper ranking.
- Provide auditable cleaning, SQL, dashboard, and test outputs.

## Business questions

1. How many student records and marks are available, and how many marks are absent?
2. What is the pass rate among students with marks?
3. How many students have attendance below 75%?
4. Which students rank highest when attendance breaks equal-mark ties?
5. Do calculated grades match the hand-checked grades for all 20 students?
