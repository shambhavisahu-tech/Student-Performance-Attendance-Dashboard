# Power BI Desktop build guide

This guide is for the synthetic Class 12, Section A results file. The supplied brief requires slicers and drill-down; the report should not claim regional, product, returns, monthly, or subject analysis because those fields do not exist.

## Load and model

1. Run the Python generator and cleaning script from the repository root.
2. In Power BI Desktop, select **Home > Get data > Text/CSV** and load `data/clean/student_performance.csv`.
3. Select **Transform Data**. Confirm `student_id` is text, marks and attendance are numeric, and the Boolean fields are true/false. Select **Close & Apply**.
4. In **Model view**, the cleaned file is already a one-row-per-student result. If you also load the dimension and fact CSVs exported from the SQL model, create one-to-many relationships from `dim_class[class_key]` to `fact_student_performance[class_key]`, and from `dim_student[student_key]` to `fact_student_performance[student_key]`. Do not create ambiguous duplicate relationships.
5. There is no date field in the supplied project data, so a date table cannot be marked. Do not invent dates to satisfy date-table steps.
6. Add the measures below. The measure definitions use fields from the cleaned result table named `student_performance`.

## DAX measures

```DAX
Student Count =
DISTINCTCOUNT(student_performance[student_id])

Absent Marks =
CALCULATE(
    COUNTROWS(student_performance),
    ISBLANK(student_performance[marks_obtained])
)

Low Attendance Count =
CALCULATE(
    COUNTROWS(student_performance),
    student_performance[is_low_attendance] = TRUE()
)

Pass Rate =
DIVIDE(
    CALCULATE(
        COUNTROWS(student_performance),
        student_performance[is_pass] = TRUE()
    ),
    CALCULATE(
        COUNTROWS(student_performance),
        NOT ISBLANK(student_performance[marks_obtained])
    )
)

Average Marks =
AVERAGE(student_performance[marks_obtained])

Grade Checks Passed =
CALCULATE(
    COUNTROWS(student_performance),
    student_performance[grade_matches_expected] = TRUE()
)
```

`Pass Rate` excludes absent marks, matching the documented assumption. Format it as a percentage; the other count measures should be whole numbers.

## Three-page report

1. **Overview**: four KPI cards (student count, pass rate, absent marks, low-attendance count), grade distribution, and a marks-versus-attendance scatter plot. Add class and section slicers if further classes are later added.
2. **Class Performance**: ranked student table, marks distribution, and grade distribution. Use student ID as the row label; avoid adding names that are not in the source.
3. **Attendance & At-Risk**: attendance distribution and a table filtered to low attendance or absent marks. Add a drill-through page named **Student Detail** keyed by `student_id`.

Use slicers for class, section, grade, and low-attendance flag where those fields are available. With the included one-class sample, class/section slicers have one value and are primarily for future extension.

## Formatting and save

Use a restrained, color-blind-friendly palette; keep pass and attention-needed colors consistent across pages. Label percentages with `%`, use descriptive titles, and avoid red/green as the only distinction. Save the finished report as `reports/Student_Performance_Attendance.pbix`. The `.pbix` must be created and checked in Power BI Desktop.
