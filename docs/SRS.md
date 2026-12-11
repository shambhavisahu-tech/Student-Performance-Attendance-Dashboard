# Software Requirements Specification

## 1. Introduction

This specification covers a synthetic-data prototype of the Student Performance and Attendance Dashboard described in the supplied brief.

## 2. Overall description

The system is a local Python pipeline with Oracle SQL deliverables and a Power BI report build guide. It reads student, marks, and attendance CSV files keyed by `student_id`. The input sample contains 20 synthetic students in one class and section.

### Users and assumptions

The intended user is a student or evaluator reviewing class-level results. The grade bands, pass score, attendance threshold, and tie-break order are illustrative assumptions documented in the repository; they are not confirmed institutional policy.

### Constraints

- Python 3.10 or later, pandas, and matplotlib are required.
- Oracle scripts require an Oracle database and an authorized schema.
- Creating a `.pbix` requires Power BI Desktop.
- The data is synthetic, has no dates or subjects, and must not be interpreted as real student performance.

## 3. Functional requirements

| ID | Requirement | Priority | Acceptance measure |
|---|---|---|---|
| FR-01 | Generate student, marks, and attendance CSV files with a fixed seed. | Must | Re-running the generator produces the same 20 IDs and values. |
| FR-02 | Merge the input files on `student_id`. | Must | The cleaned output has one row for every input student and exactly 20 rows for the sample. |
| FR-03 | Preserve absent/invalid marks and report them rather than dropping records. | Must | Missing marks remain null, receive `PENDING`, and are counted in the quality log. |
| FR-04 | Calculate grade, pass status, low-attendance flag, rank, and grade hand-check. | Must | Every non-null mark follows the documented bands; expected grade matches for all 20 sample rows. |
| FR-05 | Write cleaned data and a quality log with `issue`, `rule_applied`, and `rows_affected`. | Must | Both outputs are created under the documented paths. |
| FR-06 | Calculate KPIs and create four labeled charts. | Must | KPI JSON and four PNG files are produced. |
| FR-07 | Provide Oracle DDL, load statements, grade procedure, views, and business queries. | Must | SQL files cover keys, constraints, grade logic, flags, rank, and KPI queries. |
| FR-08 | Provide a Power BI model/report plan with slicers and drill-through. | Must | Instructions include source, relationships, measures, report pages, and drill-through. |
| FR-09 | Provide a runnable dashboard for filtered class results. | Should | Streamlit app shows four KPIs and three filter-responsive charts from the cleaned CSV. |

## 4. Non-functional requirements

| ID | Requirement | Measure |
|---|---|---|
| NFR-01 | Reproducibility | Fixed-seed generator yields stable source data. |
| NFR-02 | Data retention | Cleaning does not silently drop input rows. |
| NFR-03 | Auditability | Each cleaning/flag rule has a logged affected-row count. |
| NFR-04 | Data safety | Included data is synthetic and contains no real student names. |
| NFR-05 | Portability | Python scripts use repository-relative paths; SQLite is supplied for local SQL validation. |

## 5. Data requirements

The input tables and fields are defined in `data_dictionary.md`. Each student ID is unique within each file. Marks are nullable and bounded from 0 to 100; attendance is bounded from 0 to 100. The joined result must retain every student and have matching dimension keys in SQL.

## 6. Acceptance test summary

`tests/test_pipeline.py` checks duplicate keys, required fields, numeric ranges, Python-versus-SQL marks total, fact-to-dimension matching, and expected-grade agreement. It prints a PASS/FAIL result for every case and writes `reports/test_results.csv`.
