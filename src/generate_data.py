"""Generate the reproducible synthetic inputs used by the dashboard project."""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
SEED = 12012

MARKS = [
    95, 88, 76, 68, 59, 42, 38, 91, 75, 60,
    88, 47, None, 66, 79, 55, 33, 90, None, 72,
]
EXPECTED_GRADES = [
    "A", "B", "B", "C", "D", "D", "F", "A", "B", "C",
    "B", "D", "PENDING", "C", "B", "D", "F", "A", "PENDING", "C",
]


def seeded_attendance(seed, count):
    """Return bounded synthetic values from a small fixed-seed generator."""
    state = seed
    values = []
    for _ in range(count):
        state = (1103515245 * state + 12345) % (2**31)
        values.append(55 + state % 46)
    values[-1] = 75  # Include the exact threshold boundary in the sample.
    return values


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    student_ids = [f"S{number:03d}" for number in range(1, 21)]
    students = [
        {"student_id": student_id, "class_name": "Class 12", "section": "A"}
        for student_id in student_ids
    ]
    marks = [
        {
            "student_id": student_id,
            "marks_obtained": "" if score is None else score,
            "expected_grade": expected_grade,
        }
        for student_id, score, expected_grade in zip(
            student_ids, MARKS, EXPECTED_GRADES
        )
    ]
    attendance = [
        {"student_id": student_id, "attendance_pct": percentage}
        for student_id, percentage in zip(
            student_ids, seeded_attendance(SEED, len(student_ids))
        )
    ]

    write_csv(RAW_DIR / "students.csv", students[0].keys(), students)
    write_csv(RAW_DIR / "marks.csv", marks[0].keys(), marks)
    write_csv(RAW_DIR / "attendance.csv", attendance[0].keys(), attendance)
    print(f"Generated {len(student_ids)} synthetic students with seed {SEED}.")


if __name__ == "__main__":
    main()
