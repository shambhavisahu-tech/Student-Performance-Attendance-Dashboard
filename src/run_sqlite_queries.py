"""Load cleaned rows into the SQLite reference model and export query results."""

import csv
import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = ROOT / "data" / "clean" / "student_performance.csv"
DATABASE = ROOT / "data" / "clean" / "student_performance.sqlite"
SCHEMA = ROOT / "sql" / "schema_sqlite.sql"
QUERIES = ROOT / "sql" / "queries_sqlite.sql"
RESULTS = ROOT / "reports" / "sql_results"


def load_rows(connection, rows):
    connection.execute(
        "INSERT INTO dim_class (class_key, class_name, section_name) "
        "VALUES (1, 'Class 12', 'A')"
    )
    for number, row in enumerate(rows, start=1):
        connection.execute(
            "INSERT INTO dim_student (student_key, student_id) VALUES (?, ?)",
            (number, row["student_id"]),
        )
        marks = None if row["marks_obtained"] == "" else float(row["marks_obtained"])
        attendance = float(row["attendance_pct"])
        low_attendance = "Y" if row["is_low_attendance"].lower() == "true" else "N"
        is_pass = (
            None
            if marks is None
            else ("Y" if marks >= 40 else "N")
        )
        rank = None if row["topper_rank"] == "" else int(row["topper_rank"])
        connection.execute(
            """INSERT INTO fact_student_performance
               (performance_key, student_key, class_key, marks_obtained,
                attendance_pct, expected_grade, grade, is_low_attendance,
                is_pass, topper_rank)
               VALUES (?, ?, 1, ?, ?, ?, ?, ?, ?, ?)""",
            (
                number,
                number,
                marks,
                attendance,
                row["expected_grade"],
                row["grade"],
                low_attendance,
                is_pass,
                rank,
            ),
        )


def query_statements():
    lines = [
        line for line in QUERIES.read_text(encoding="utf-8").splitlines()
        if not line.lstrip().startswith("--")
    ]
    return [statement.strip() for statement in "\n".join(lines).split(";") if statement.strip()]


def main():
    with CLEAN_FILE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"No cleaned rows found in {CLEAN_FILE}")

    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(
            "DROP TABLE IF EXISTS fact_student_performance;"
            "DROP TABLE IF EXISTS dim_student;"
            "DROP TABLE IF EXISTS dim_class;"
        )
        connection.executescript(SCHEMA.read_text(encoding="utf-8"))
        load_rows(connection, rows)

        for number, statement in enumerate(query_statements(), start=1):
            cursor = connection.execute(statement)
            columns = [column[0] for column in cursor.description]
            with (RESULTS / f"query_{number:02d}.csv").open(
                "w", newline="", encoding="utf-8"
            ) as output:
                writer = csv.writer(output)
                writer.writerow(columns)
                writer.writerows(cursor.fetchall())
    print(f"Loaded {len(rows)} rows; exported {len(query_statements())} SQL results.")


if __name__ == "__main__":
    main()
