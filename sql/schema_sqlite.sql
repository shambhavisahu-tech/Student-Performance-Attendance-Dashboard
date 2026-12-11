PRAGMA foreign_keys = ON;

CREATE TABLE dim_class (
    class_key INTEGER PRIMARY KEY,
    class_name TEXT NOT NULL,
    section_name TEXT NOT NULL,
    UNIQUE (class_name, section_name)
);

CREATE TABLE dim_student (
    student_key INTEGER PRIMARY KEY,
    student_id TEXT NOT NULL UNIQUE
);

CREATE TABLE fact_student_performance (
    performance_key INTEGER PRIMARY KEY,
    student_key INTEGER NOT NULL UNIQUE
        REFERENCES dim_student(student_key),
    class_key INTEGER NOT NULL REFERENCES dim_class(class_key),
    marks_obtained REAL
        CHECK (marks_obtained IS NULL OR marks_obtained BETWEEN 0 AND 100),
    attendance_pct REAL NOT NULL
        CHECK (attendance_pct BETWEEN 0 AND 100),
    expected_grade TEXT NOT NULL
        CHECK (expected_grade IN ('A', 'B', 'C', 'D', 'F', 'PENDING')),
    grade TEXT
        CHECK (grade IS NULL OR grade IN ('A', 'B', 'C', 'D', 'F', 'PENDING')),
    is_low_attendance TEXT NOT NULL DEFAULT 'N'
        CHECK (is_low_attendance IN ('Y', 'N')),
    is_pass TEXT
        CHECK (is_pass IS NULL OR is_pass IN ('Y', 'N')),
    topper_rank INTEGER
);
