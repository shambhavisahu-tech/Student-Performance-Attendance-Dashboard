"""Join source CSVs, calculate project flags, and record quality counts."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
CLEAN_DIR = ROOT / "data" / "clean"
REPORT_DIR = ROOT / "reports"
ATTENDANCE_THRESHOLD = 75


def grade_for_marks(value):
    if pd.isna(value):
        return "PENDING"
    if value >= 90:
        return "A"
    if value >= 75:
        return "B"
    if value >= 60:
        return "C"
    if value >= 40:
        return "D"
    return "F"


def main():
    students = pd.read_csv(RAW_DIR / "students.csv", dtype={"student_id": "string"})
    marks = pd.read_csv(RAW_DIR / "marks.csv", dtype={"student_id": "string"})
    attendance = pd.read_csv(
        RAW_DIR / "attendance.csv", dtype={"student_id": "string"}
    )

    quality_rows = []
    trimmed_ids = 0
    for frame in (students, marks, attendance):
        before = frame["student_id"].copy()
        frame["student_id"] = frame["student_id"].astype("string").str.strip()
        trimmed_ids += int(before.ne(frame["student_id"]).fillna(False).sum())
    quality_rows.append(
        {
            "issue": "whitespace_in_student_id",
            "rule_applied": "Trim leading and trailing whitespace from student_id in all inputs.",
            "rows_affected": trimmed_ids,
        }
    )

    marks_before = marks["marks_obtained"]
    marks["marks_obtained"] = pd.to_numeric(marks_before, errors="coerce")
    invalid_marks = marks_before.notna() & marks_before.astype("string").str.strip().ne("")
    invalid_marks &= marks["marks_obtained"].isna()
    attendance_before = attendance["attendance_pct"]
    attendance["attendance_pct"] = pd.to_numeric(
        attendance_before, errors="coerce"
    )
    invalid_attendance = attendance_before.notna() & attendance_before.astype(
        "string"
    ).str.strip().ne("")
    invalid_attendance &= attendance["attendance_pct"].isna()

    merged = students.merge(marks, on="student_id", how="outer", validate="one_to_one")
    merged = merged.merge(
        attendance, on="student_id", how="outer", validate="one_to_one"
    )
    unmatched_ids = (
        set(students["student_id"].dropna())
        ^ set(marks["student_id"].dropna())
    ) | (
        set(students["student_id"].dropna())
        ^ set(attendance["student_id"].dropna())
    )

    merged["grade"] = merged["marks_obtained"].apply(grade_for_marks)
    merged["is_pass"] = merged["marks_obtained"].apply(
        lambda value: None if pd.isna(value) else bool(value >= 40)
    )
    merged["is_low_attendance"] = merged["attendance_pct"].apply(
        lambda value: None if pd.isna(value) else bool(value < ATTENDANCE_THRESHOLD)
    )
    merged["grade_matches_expected"] = (
        merged["grade"].eq(merged["expected_grade"]).fillna(False)
    )

    ranked = merged.loc[merged["marks_obtained"].notna()].sort_values(
        ["marks_obtained", "attendance_pct", "student_id"],
        ascending=[False, False, True],
        na_position="last",
    )
    merged["topper_rank"] = pd.Series(pd.NA, index=merged.index, dtype="Int64")
    merged.loc[ranked.index, "topper_rank"] = range(1, len(ranked) + 1)

    quality_rows.extend(
        [
            {
                "issue": "invalid_marks",
                "rule_applied": "Coerce non-numeric marks to null and retain the student row.",
                "rows_affected": int(invalid_marks.sum()),
            },
            {
                "issue": "invalid_attendance",
                "rule_applied": "Coerce non-numeric attendance to null and retain the student row.",
                "rows_affected": int(invalid_attendance.sum()),
            },
            {
                "issue": "absent_marks",
                "rule_applied": "Keep missing marks null and label the calculated grade PENDING.",
                "rows_affected": int(merged["marks_obtained"].isna().sum()),
            },
            {
                "issue": "low_attendance",
                "rule_applied": "Flag attendance below 75 percent; retain all rows.",
                "rows_affected": int(
                    merged["attendance_pct"].lt(ATTENDANCE_THRESHOLD).sum()
                ),
            },
            {
                "issue": "unmatched_source_keys",
                "rule_applied": "Outer-join all files on student_id so unmatched records remain visible.",
                "rows_affected": len(unmatched_ids),
            },
            {
                "issue": "grade_mismatch",
                "rule_applied": "Compare calculated grade with the hand-checked expected_grade.",
                "rows_affected": int((~merged["grade_matches_expected"]).sum()),
            },
        ]
    )

    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    output_columns = [
        "student_id",
        "class_name",
        "section",
        "marks_obtained",
        "expected_grade",
        "grade",
        "grade_matches_expected",
        "attendance_pct",
        "is_low_attendance",
        "is_pass",
        "topper_rank",
    ]
    merged[output_columns].sort_values(
        ["topper_rank", "student_id"], na_position="last"
    ).to_csv(CLEAN_DIR / "student_performance.csv", index=False)
    quality = pd.DataFrame(
        quality_rows, columns=["issue", "rule_applied", "rows_affected"]
    )
    quality.to_csv(REPORT_DIR / "data_quality_log.csv", index=False)

    report_lines = [
        "# Data quality report",
        "",
        f"- Input student rows: {len(students)}",
        f"- Output rows retained: {len(merged)}",
        f"- Absent marks: {int(merged['marks_obtained'].isna().sum())}",
        f"- Attendance below 75%: {int(merged['attendance_pct'].lt(ATTENDANCE_THRESHOLD).sum())}",
        f"- Grade mismatches: {int((~merged['grade_matches_expected']).sum())}",
        "- No rows are dropped by the cleaning pipeline.",
        "",
        "See `data_quality_log.csv` for each rule and affected-row count.",
    ]
    (REPORT_DIR / "data_quality_report.md").write_text(
        "\n".join(report_lines) + "\n", encoding="utf-8"
    )
    print(f"Cleaned {len(merged)} rows; see reports/data_quality_log.csv.")


if __name__ == "__main__":
    main()
