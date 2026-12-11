# Synopsis

## Title

Student Performance and Attendance Dashboard

## Problem and purpose

The supplied project brief asks for a class-results view built from student marks and attendance. This project creates a small, reproducible synthetic dataset for 20 students, combines the files in Python, checks calculated grades against hand-entered expected grades, and surfaces missing marks and low attendance. The dashboard is intended as a compact demonstration of how these measures can be reviewed together; it is not an official student record system.

## Scope

The project covers one class (Class 12, Section A), one marks value per student, and one attendance percentage per student. It includes a data dictionary, cleaning log, data model, Oracle DDL and queries, a grade procedure, KPI calculations, charts, a Power BI build guide, and automated checks. The brief does not provide a real dataset, subject-level marks, dates, regions, grade policy, or institutional attendance policy. The generated data therefore contains no real student information, dates, or additional academic dimensions.

## Data and method

Three CSV files are generated with a fixed seed: students, marks, and attendance. Python joins them using `student_id`, preserves records with absent marks, calculates the assumed grade and attendance flag, and writes a row-level quality log. SQL provides a class/student/performance model, grade procedure, result views, and queries. Power BI can read the cleaned fact file and use the measures and layout in `power_bi.md`.

## Assumptions and limitations

Illustrative rules are documented in the README and data dictionary: marks are out of 100; grade bands are A (90+), B (75-89), C (60-74), D (40-59), and F (below 40); 40 is passing; and attendance below 75% is flagged. Missing marks receive `PENDING` and are excluded from the pass-rate denominator. Rank sorts by marks, then attendance, then student ID. These rules must be confirmed before adapting the project to real institutional data. One class and one marks field do not support subject, term, regional, or monthly analysis.

## Expected outcome

Running the scripts produces cleaned CSV data, KPI JSON, four charts, a quality report, and automated PASS/FAIL results. The Oracle scripts are ready to run in a configured Oracle schema. Power BI Desktop must be used locally to create the requested `.pbix`; that binary and a demo video cannot be created in this workspace.
