SELECT COUNT(*) AS student_count,
       COUNT(f.marks_obtained) AS marks_available_count,
       SUM(CASE WHEN f.marks_obtained IS NULL THEN 1 ELSE 0 END)
           AS absent_marks_count,
       SUM(CASE WHEN f.is_low_attendance = 'Y' THEN 1 ELSE 0 END)
           AS low_attendance_count,
       ROUND(
           100.0 * SUM(CASE WHEN f.is_pass = 'Y' THEN 1 ELSE 0 END)
               / NULLIF(COUNT(f.marks_obtained), 0),
           2
       ) AS pass_rate_pct,
       (SELECT s.student_id
        FROM fact_student_performance top_fact
        JOIN dim_student s ON s.student_key = top_fact.student_key
        WHERE top_fact.topper_rank = 1) AS topper_student_id
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key;

SELECT f.grade, COUNT(*) AS student_count
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key
GROUP BY f.grade
ORDER BY f.grade;

SELECT s.student_id, f.marks_obtained, f.attendance_pct, f.grade,
       f.is_low_attendance
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key
WHERE f.marks_obtained IS NULL OR f.is_low_attendance = 'Y'
ORDER BY s.student_id;

SELECT s.student_id, f.marks_obtained, f.attendance_pct, f.grade, f.topper_rank
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key
WHERE f.marks_obtained IS NOT NULL
ORDER BY f.topper_rank;

SELECT CASE
           WHEN f.marks_obtained IS NULL THEN 'No marks'
           WHEN f.marks_obtained >= 40 THEN 'Pass'
           ELSE 'Below pass mark'
       END AS performance_band,
       COUNT(*) AS student_count
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key
GROUP BY CASE
             WHEN f.marks_obtained IS NULL THEN 'No marks'
             WHEN f.marks_obtained >= 40 THEN 'Pass'
             ELSE 'Below pass mark'
         END
ORDER BY performance_band;

SELECT SUM(CASE WHEN f.marks_obtained IS NULL THEN 1 ELSE 0 END)
           AS absent_marks_count,
       SUM(CASE WHEN f.is_low_attendance = 'Y' THEN 1 ELSE 0 END)
           AS low_attendance_count,
       SUM(CASE WHEN f.grade = f.expected_grade THEN 1 ELSE 0 END)
           AS matching_grade_count
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key;

SELECT s.student_id,
       f.topper_rank,
       f.marks_obtained,
       LAG(f.marks_obtained) OVER (ORDER BY f.topper_rank)
           AS previous_rank_marks,
       f.marks_obtained
           - LAG(f.marks_obtained) OVER (ORDER BY f.topper_rank)
           AS marks_difference
FROM fact_student_performance f
JOIN dim_student s ON s.student_key = f.student_key
JOIN dim_class c ON c.class_key = f.class_key
WHERE f.marks_obtained IS NOT NULL
ORDER BY f.topper_rank;
