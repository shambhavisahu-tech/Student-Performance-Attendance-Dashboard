"""Export an Oracle SQL*Plus load script from the cleaned CSV."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "clean" / "student_performance.csv"
OUTPUT = ROOT / "sql" / "load_data.sql"


def sql_text(value):
    return "'" + str(value).replace("'", "''") + "'"


def sql_number(value):
    return "NULL" if pd.isna(value) else str(int(value))


def main():
    data = pd.read_csv(INPUT)
    if data["student_id"].isna().any() or data["student_id"].duplicated().any():
        raise ValueError("student_id must be present and unique before Oracle export")

    lines = [
        "SET DEFINE OFF",
        "WHENEVER SQLERROR EXIT SQL.SQLCODE",
        "",
        "INSERT INTO dim_class (class_key, class_name, section_name)",
        "VALUES (1, 'Class 12', 'A');",
        "",
        "INSERT ALL",
    ]
    for number, row in enumerate(data.to_dict("records"), start=1):
        lines.append(
            "  INTO dim_student (student_key, student_id) "
            f"VALUES ({number}, {sql_text(row['student_id'])})"
        )
    lines.extend(["SELECT 1 FROM dual;", "", "INSERT ALL"])
    for number, row in enumerate(data.to_dict("records"), start=1):
        marks = sql_number(row["marks_obtained"])
        attendance = sql_number(row["attendance_pct"])
        expected = sql_text(row["expected_grade"])
        lines.append(
            "  INTO fact_student_performance "
            "(performance_key, student_key, class_key, marks_obtained, "
            "attendance_pct, expected_grade) "
            f"VALUES ({number}, {number}, 1, {marks}, {attendance}, {expected})"
        )
    lines.extend(["SELECT 1 FROM dual;", "COMMIT;", ""])
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} with {len(data)} fact rows.")


if __name__ == "__main__":
    main()
