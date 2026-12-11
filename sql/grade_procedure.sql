CREATE OR REPLACE PROCEDURE refresh_student_performance AS
BEGIN
    UPDATE fact_student_performance
    SET grade = CASE
            WHEN marks_obtained IS NULL THEN 'PENDING'
            WHEN marks_obtained >= 90 THEN 'A'
            WHEN marks_obtained >= 75 THEN 'B'
            WHEN marks_obtained >= 60 THEN 'C'
            WHEN marks_obtained >= 40 THEN 'D'
            ELSE 'F'
        END,
        is_pass = CASE
            WHEN marks_obtained IS NULL THEN NULL
            WHEN marks_obtained >= 40 THEN 'Y'
            ELSE 'N'
        END,
        is_low_attendance = CASE
            WHEN attendance_pct < 75 THEN 'Y'
            ELSE 'N'
        END;

    MERGE INTO fact_student_performance target
    USING (
        SELECT f.performance_key,
               ROW_NUMBER() OVER (
                   ORDER BY f.marks_obtained DESC,
                            f.attendance_pct DESC,
                            s.student_id
               ) AS calculated_rank
        FROM fact_student_performance f
        JOIN dim_student s ON s.student_key = f.student_key
        WHERE f.marks_obtained IS NOT NULL
    ) ranked
    ON (target.performance_key = ranked.performance_key)
    WHEN MATCHED THEN UPDATE
        SET target.topper_rank = ranked.calculated_rank;

    UPDATE fact_student_performance
    SET topper_rank = NULL
    WHERE marks_obtained IS NULL;
END;
/

BEGIN
    refresh_student_performance;
END;
/
