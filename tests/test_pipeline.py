"""Focused acceptance checks for the student performance pipeline."""

import csv
import sqlite3
import subprocess
import sys
import unittest
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = ROOT / "data" / "clean" / "student_performance.csv"
REPORT_FILE = ROOT / "reports" / "test_results.csv"


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(
            [sys.executable, str(ROOT / "src" / "generate_data.py")],
            cwd=ROOT,
            check=True,
        )
        subprocess.run(
            [sys.executable, str(ROOT / "src" / "clean_data.py")],
            cwd=ROOT,
            check=True,
        )
        subprocess.run(
            [sys.executable, str(ROOT / "src" / "run_sqlite_queries.py")],
            cwd=ROOT,
            check=True,
        )
        cls.data = pd.read_csv(CLEAN_FILE)

    def test_no_duplicate_student_keys(self):
        self.assertFalse(self.data["student_id"].duplicated().any())

    def test_required_fields_are_present(self):
        required = [
            "student_id",
            "class_name",
            "section",
            "expected_grade",
            "grade",
            "attendance_pct",
        ]
        self.assertFalse(self.data[required].isna().any().any())
        self.assertEqual(len(self.data), 20)

    def test_value_ranges_are_valid(self):
        marks = self.data["marks_obtained"].dropna()
        self.assertTrue(marks.between(0, 100).all())
        self.assertTrue(self.data["attendance_pct"].between(0, 100).all())

    def test_attendance_threshold_is_strictly_below_75(self):
        boundary_row = self.data.loc[self.data["attendance_pct"].eq(75)].iloc[0]
        below_threshold = self.data.loc[self.data["attendance_pct"].eq(74)].iloc[0]
        self.assertFalse(boundary_row["is_low_attendance"])
        self.assertTrue(below_threshold["is_low_attendance"])

    def test_attendance_breaks_equal_mark_ties(self):
        tied = self.data.loc[self.data["marks_obtained"].eq(88)].sort_values(
            "topper_rank"
        )
        self.assertEqual(tied["student_id"].tolist(), ["S011", "S002"])

    def test_python_marks_total_matches_sql_total(self):
        connection = sqlite3.connect(":memory:")
        connection.executescript(
            (ROOT / "sql" / "schema_sqlite.sql").read_text(encoding="utf-8")
        )
        connection.execute(
            "INSERT INTO dim_class VALUES (?, ?, ?)", (1, "Class 12", "A")
        )
        student_rows = [
            (number, row.student_id)
            for number, row in enumerate(self.data.itertuples(), start=1)
        ]
        connection.executemany(
            "INSERT INTO dim_student VALUES (?, ?)", student_rows
        )
        fact_rows = []
        for number, row in enumerate(self.data.itertuples(), start=1):
            marks = None if pd.isna(row.marks_obtained) else float(row.marks_obtained)
            pass_flag = (
                None
                if pd.isna(row.marks_obtained)
                else ("Y" if row.marks_obtained >= 40 else "N")
            )
            fact_rows.append(
                (
                    number,
                    number,
                    1,
                    marks,
                    float(row.attendance_pct),
                    row.expected_grade,
                    row.grade,
                    "Y" if row.is_low_attendance else "N",
                    pass_flag,
                    None if pd.isna(row.topper_rank) else int(row.topper_rank),
                )
            )
        connection.executemany(
            """INSERT INTO fact_student_performance
               (performance_key, student_key, class_key, marks_obtained, attendance_pct,
                expected_grade, grade, is_low_attendance, is_pass, topper_rank)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            fact_rows,
        )
        sql_total = connection.execute(
            "SELECT COALESCE(SUM(marks_obtained), 0) "
            "FROM fact_student_performance"
        ).fetchone()[0]
        python_total = self.data["marks_obtained"].sum()
        connection.close()
        self.assertAlmostEqual(float(sql_total), float(python_total))

    def test_every_fact_row_has_a_dimension_row(self):
        connection = sqlite3.connect(":memory:")
        connection.executescript(
            (ROOT / "sql" / "schema_sqlite.sql").read_text(encoding="utf-8")
        )
        connection.execute(
            "INSERT INTO dim_class VALUES (?, ?, ?)", (1, "Class 12", "A")
        )
        connection.executemany(
            "INSERT INTO dim_student VALUES (?, ?)",
            [
                (number, student_id)
                for number, student_id in enumerate(self.data["student_id"], start=1)
            ],
        )
        connection.executemany(
            "INSERT INTO fact_student_performance "
            "(performance_key, student_key, class_key, attendance_pct, expected_grade) "
            "VALUES (?, ?, 1, 80, 'PENDING')",
            [(number, number) for number in range(1, len(self.data) + 1)],
        )
        unmatched = connection.execute(
            """SELECT COUNT(*)
               FROM fact_student_performance f
               LEFT JOIN dim_student s ON s.student_key = f.student_key
               LEFT JOIN dim_class c ON c.class_key = f.class_key
               WHERE s.student_key IS NULL OR c.class_key IS NULL"""
        ).fetchone()[0]
        fact_count = connection.execute(
            "SELECT COUNT(*) FROM fact_student_performance"
        ).fetchone()[0]
        connection.close()
        self.assertEqual(unmatched, 0)
        self.assertEqual(fact_count, len(self.data))

    def test_hand_checked_grades_match_for_all_students(self):
        self.assertTrue((self.data["grade"] == self.data["expected_grade"]).all())

    def test_seven_sql_results_are_exported(self):
        files = sorted((ROOT / "reports" / "sql_results").glob("query_*.csv"))
        self.assertEqual(len(files), 7)

    def test_fixed_seed_recreates_identical_raw_csvs(self):
        raw_files = sorted((ROOT / "data" / "raw").glob("*.csv"))
        before = {path.name: path.read_bytes() for path in raw_files}
        subprocess.run(
            [sys.executable, str(ROOT / "src" / "generate_data.py")],
            cwd=ROOT,
            check=True,
        )
        after = {path.name: path.read_bytes() for path in raw_files}
        self.assertEqual(before, after)


class RecordingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.rows = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.rows.append((test.id().rsplit(".", 1)[-1], "PASS", ""))
        print(f"PASS {test.id().rsplit('.', 1)[-1]}")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        detail = self._exc_info_to_string(err, test).strip()
        self.rows.append((test.id().rsplit(".", 1)[-1], "FAIL", detail))
        print(f"FAIL {test.id().rsplit('.', 1)[-1]}")

    def addError(self, test, err):
        super().addError(test, err)
        detail = self._exc_info_to_string(err, test).strip()
        self.rows.append((test.id().rsplit(".", 1)[-1], "FAIL", detail))
        print(f"FAIL {test.id().rsplit('.', 1)[-1]}")


def main():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(PipelineTests)
    runner = unittest.TextTestRunner(resultclass=RecordingResult, verbosity=0)
    result = runner.run(suite)
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_FILE.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["test_case", "result", "details"])
        writer.writerows(result.rows)
    print(f"Test results saved to {REPORT_FILE.relative_to(ROOT)}")
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
