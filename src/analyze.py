"""Calculate summary KPIs and project charts from the cleaned result file."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "clean" / "student_performance.csv"
REPORTS = ROOT / "reports"
CHARTS = REPORTS / "charts"


def main():
    data = pd.read_csv(INPUT)
    scored = data.loc[data["marks_obtained"].notna()]
    topper = scored.sort_values("topper_rank").iloc[0] if not scored.empty else None
    pass_rate = (
        float(scored["marks_obtained"].ge(40).mean() * 100)
        if not scored.empty
        else 0.0
    )
    kpis = {
        "student_count": int(data["student_id"].nunique()),
        "marks_available_count": int(data["marks_obtained"].notna().sum()),
        "absent_marks_count": int(data["marks_obtained"].isna().sum()),
        "low_attendance_count": int(data["attendance_pct"].lt(75).sum()),
        "pass_rate_pct": round(pass_rate, 2),
        "topper_student_id": None if topper is None else str(topper["student_id"]),
        "topper_marks": None if topper is None else int(topper["marks_obtained"]),
        "grade_checks_passed": int(
            data["grade"].eq(data["expected_grade"]).sum()
        ),
        "grade_checks_total": int(len(data)),
    }

    REPORTS.mkdir(parents=True, exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / "kpis.json").write_text(
        json.dumps(kpis, indent=2) + "\n", encoding="utf-8"
    )

    fig, axis = plt.subplots(figsize=(7, 4))
    axis.hist(scored["marks_obtained"], bins=8, color="#4472C4", edgecolor="white")
    axis.set(title="Marks Distribution", xlabel="Marks (out of 100)", ylabel="Students")
    fig.tight_layout()
    fig.savefig(CHARTS / "marks_distribution.png", dpi=150)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(7, 4))
    axis.hist(data["attendance_pct"].dropna(), bins=8, color="#70AD47", edgecolor="white")
    axis.axvline(75, color="#C00000", linestyle="--", label="Low-attendance threshold (75%)")
    axis.set(title="Attendance Distribution", xlabel="Attendance (%)", ylabel="Students")
    axis.legend()
    fig.tight_layout()
    fig.savefig(CHARTS / "attendance_distribution.png", dpi=150)
    plt.close(fig)

    fig, axis = plt.subplots(figsize=(7, 4))
    plot_data = data.dropna(subset=["attendance_pct", "marks_obtained"])
    colors = plot_data["attendance_pct"].lt(75).map(
        {True: "#C00000", False: "#4472C4"}
    )
    axis.scatter(
        plot_data["attendance_pct"], plot_data["marks_obtained"], c=colors
    )
    axis.set(
        title="Marks and Attendance",
        xlabel="Attendance (%)",
        ylabel="Marks (out of 100)",
    )
    fig.tight_layout()
    fig.savefig(CHARTS / "marks_vs_attendance.png", dpi=150)
    plt.close(fig)

    problem_counts = [
        ("Absent marks", kpis["absent_marks_count"]),
        ("Low attendance", kpis["low_attendance_count"]),
        ("Grade mismatch", int(data["grade"].ne(data["expected_grade"]).sum())),
    ]
    labels, values = zip(*problem_counts)
    fig, axis = plt.subplots(figsize=(7, 4))
    axis.bar(labels, values, color=["#ED7D31", "#C00000", "#7F7F7F"])
    axis.set(title="Records Requiring Review", xlabel="Review reason", ylabel="Students")
    fig.tight_layout()
    fig.savefig(CHARTS / "records_requiring_review.png", dpi=150)
    plt.close(fig)
    print(f"Wrote KPIs and four charts under {REPORTS}.")


if __name__ == "__main__":
    main()
