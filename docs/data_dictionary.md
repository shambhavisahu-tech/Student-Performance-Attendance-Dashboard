# Data dictionary

All records are synthetic. `student_id` is the join key across source files. One marks value represents the single overall score in this prototype; subject-level marks are not present in the brief.

**Source and licence:** The CSV sample is generated locally by `src/generate_data.py` using a fixed seed; it contains no external dataset or real student information. No third-party data licence applies. A separate public-use licence for the generated dataset has not been selected; confirm one before redistributing this project.

| Table | Column | Type | Description | Example / rule |
|---|---|---|---|---|
| students | student_id | text | Synthetic student key | `S001`; unique, not null |
| students | class_name | text | Class label | `Class 12` |
| students | section | text | Section label | `A` |
| marks | student_id | text | Student key | Must match `students.student_id` |
| marks | marks_obtained | integer, nullable | Marks obtained | 0-100; blank means absent marks |
| marks | expected_grade | text | Independently hand-checked expected grade | A/B/C/D/F; `PENDING` for absent marks |
| attendance | student_id | text | Student key | Must match `students.student_id` |
| attendance | attendance_pct | integer | Attendance percentage | 0-100 |
| dim_class | class_key | integer | Class dimension key | Primary key; sample uses one class |
| dim_class | class_name | text | Class label in the model | `Class 12` |
| dim_class | section_name | text | Section label in the model | `A` |
| dim_student | student_key | integer | Student dimension key | Primary key |
| dim_student | student_id | text | Synthetic student key | Unique; joins source files |
| fact_student_performance | performance_key | integer | Performance fact key | Primary key |
| fact_student_performance | student_key | integer | Student dimension reference | Foreign key to `dim_student` |
| fact_student_performance | class_key | integer | Class dimension reference | Foreign key to `dim_class` |
| fact_student_performance | marks_obtained | number, nullable | Marks obtained | 0-100; null means absent marks |
| fact_student_performance | attendance_pct | number | Attendance percentage | 0-100 |
| fact_student_performance | expected_grade | text | Hand-checked reference grade | A/B/C/D/F or `PENDING` |
| fact_student_performance | grade | text | Procedure-calculated grade | Same bands as the cleaned result |
| fact_student_performance | is_low_attendance | text | Attendance threshold flag | `Y` when below 75%; otherwise `N` |
| fact_student_performance | is_pass | text, nullable | Pass flag | `Y` for marks >= 40; null if marks absent |
| fact_student_performance | topper_rank | integer, nullable | Deterministic rank | Null if marks are absent |
| cleaned result | grade | text | Grade calculated from marks | A: 90-100; B: 75-89; C: 60-74; D: 40-59; F: 0-39; `PENDING` if missing |
| cleaned result | is_pass | boolean | Whether the student meets the assumed pass score | True when marks are at least 40; False for a scored mark below 40; null if marks are absent |
| cleaned result | is_low_attendance | boolean | Whether attendance is below the assumed threshold | True when attendance is less than 75%; 75% is not below the threshold |
| cleaned result | topper_rank | integer, nullable | Deterministic rank among students with marks | Marks descending, attendance descending, student ID ascending |
| cleaned result | grade_matches_expected | boolean | Calculated grade agrees with hand-check | Must be True for all 20 synthetic sample rows |

## KPI definitions

| KPI | Definition |
|---|---|
| Student count | Number of retained student records |
| Absent marks | Number of records where `marks_obtained` is null |
| Low-attendance count | Number of students with attendance below 75% |
| Pass rate | Scored students with marks >= 40 divided by all scored students |
| Topper | First scored student after applying the documented rank ordering |
| Grade hand-check | Count of rows where calculated grade equals `expected_grade`; target is 20 of 20 |
