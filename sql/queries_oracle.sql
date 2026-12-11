-- 1. Class-level KPIs.
SELECT * FROM v_class_kpis;

-- 2. Grade distribution, including students with absent marks.
SELECT grade, COUNT(*) AS student_count
FROM v_student_results
GROUP BY grade
ORDER BY grade;

-- 3. Students requiring review.
SELECT student_id, marks_obtained, attendance_pct, grade, is_low_attendance
FROM v_student_results
WHERE marks_obtained IS NULL OR is_low_attendance = 'Y'
ORDER BY student_id;

-- 4. Ranked results; attendance breaks equal-mark ties.
SELECT student_id, marks_obtained, attendance_pct, grade, topper_rank
FROM v_student_results
WHERE marks_obtained IS NOT NULL
ORDER BY topper_rank;

-- 5. Pass and review counts by performance band using CASE.
SELECT CASE
           WHEN marks_obtained IS NULL THEN 'No marks'
           WHEN marks_obtained >= 40 THEN 'Pass'
           ELSE 'Below pass mark'
       END AS performance_band,
       COUNT(*) AS student_count
FROM v_student_results
GROUP BY CASE
             WHEN marks_obtained IS NULL THEN 'No marks'
             WHEN marks_obtained >= 40 THEN 'Pass'
             ELSE 'Below pass mark'
         END
ORDER BY performance_band;

-- 6. Quality and attendance counts.
SELECT SUM(CASE WHEN marks_obtained IS NULL THEN 1 ELSE 0 END)
           AS absent_marks_count,
       SUM(CASE WHEN is_low_attendance = 'Y' THEN 1 ELSE 0 END)
           AS low_attendance_count,
       SUM(CASE WHEN grade = expected_grade THEN 1 ELSE 0 END)
           AS matching_grade_count
FROM v_student_results;

-- 7. Difference in marks from the previously ranked student using LAG.
SELECT student_id,
       topper_rank,
       marks_obtained,
       LAG(marks_obtained) OVER (ORDER BY topper_rank) AS previous_rank_marks,
       marks_obtained
           - LAG(marks_obtained) OVER (ORDER BY topper_rank) AS marks_difference
FROM v_student_results
WHERE marks_obtained IS NOT NULL
ORDER BY topper_rank;
