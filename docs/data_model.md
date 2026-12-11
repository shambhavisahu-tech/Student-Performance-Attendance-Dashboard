# Data model

## Star schema

The performance fact contains one row per student for the single class snapshot. The class and student dimensions connect directly to the fact table. No date dimension is included because the brief supplies no reporting dates.

```mermaid
erDiagram
    DIM_CLASS ||--o{ FACT_STUDENT_PERFORMANCE : describes
    DIM_STUDENT ||--o| FACT_STUDENT_PERFORMANCE : has
    DIM_CLASS {
        number class_key PK
        string class_name
        string section_name
    }
    DIM_STUDENT {
        number student_key PK
        string student_id UK
    }
    FACT_STUDENT_PERFORMANCE {
        number performance_key PK
        number student_key FK
        number class_key FK
        number marks_obtained
        number attendance_pct
        string expected_grade
        string grade
        string is_low_attendance
        string is_pass
        number topper_rank
    }
```

## Integrity and rules

- `student_id` is unique in `DIM_STUDENT`; each fact row references one student and one class.
- Marks may be null for absent marks and otherwise must be between 0 and 100.
- Attendance must be between 0 and 100.
- Grade is derived by the documented illustrative bands; absent marks remain `PENDING`.
- `is_low_attendance` is `Y` only when attendance is below 75.
- Rank uses marks descending, attendance descending, and student ID ascending.

## Oracle differences

The Oracle DDL uses `NUMBER`, `VARCHAR2`, identity columns, and `CREATE OR REPLACE` for the PL/SQL procedure and views. SQLite uses `INTEGER`/`REAL`, `TEXT`, and `INTEGER PRIMARY KEY`; it has no PL/SQL. The SQLite schema is only a local validation reference. Run the Oracle scripts in order as listed in the README.

## Draw.io

Create three entity boxes: `DIM_CLASS`, `DIM_STUDENT`, and `FACT_STUDENT_PERFORMANCE`. Connect `DIM_CLASS.class_key` (one) directly to `FACT_STUDENT_PERFORMANCE.class_key` (many), and `DIM_STUDENT.student_key` (one) directly to `FACT_STUDENT_PERFORMANCE.student_key` (zero or one). Mark the primary and foreign keys as shown in the ER block.
