CREATE OR REPLACE VIEW v_student_results AS
SELECT s.student_id,
       c.class_name,
       c.section_name,
       f.marks_obtained,
       f.expected_grade,
       f.grade,
       CASE WHEN f.grade = f.expected_grade THEN 'Y' ELSE 'N' END
           AS grade_matches_expected,
       f.attendance_pct,
       f.is_low_attendance,
       f.is_pass,
       f.topper_rank
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key;

CREATE OR REPLACE VIEW v_class_kpis AS
SELECT COUNT(*) AS student_count,
       COUNT(marks_obtained) AS marks_available_count,
       SUM(CASE WHEN marks_obtained IS NULL THEN 1 ELSE 0 END)
           AS absent_marks_count,
       SUM(CASE WHEN is_low_attendance = 'Y' THEN 1 ELSE 0 END)
           AS low_attendance_count,
       ROUND(
           100 * SUM(CASE WHEN is_pass = 'Y' THEN 1 ELSE 0 END)
               / NULLIF(COUNT(marks_obtained), 0),
           2
       ) AS pass_rate_pct,
       MAX(CASE WHEN topper_rank = 1 THEN student_id END) AS topper_student_id
FROM v_student_results;
