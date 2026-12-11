SET DEFINE OFF
WHENEVER SQLERROR EXIT SQL.SQLCODE

INSERT INTO dim_class (class_key, class_name, section_name)
VALUES (1, 'Class 12', 'A');

INSERT ALL
  INTO dim_student (student_key, student_id) VALUES (1, 'S001')
  INTO dim_student (student_key, student_id) VALUES (2, 'S008')
  INTO dim_student (student_key, student_id) VALUES (3, 'S018')
  INTO dim_student (student_key, student_id) VALUES (4, 'S011')
  INTO dim_student (student_key, student_id) VALUES (5, 'S002')
  INTO dim_student (student_key, student_id) VALUES (6, 'S015')
  INTO dim_student (student_key, student_id) VALUES (7, 'S003')
  INTO dim_student (student_key, student_id) VALUES (8, 'S009')
  INTO dim_student (student_key, student_id) VALUES (9, 'S020')
  INTO dim_student (student_key, student_id) VALUES (10, 'S004')
  INTO dim_student (student_key, student_id) VALUES (11, 'S014')
  INTO dim_student (student_key, student_id) VALUES (12, 'S010')
  INTO dim_student (student_key, student_id) VALUES (13, 'S005')
  INTO dim_student (student_key, student_id) VALUES (14, 'S016')
  INTO dim_student (student_key, student_id) VALUES (15, 'S012')
  INTO dim_student (student_key, student_id) VALUES (16, 'S006')
  INTO dim_student (student_key, student_id) VALUES (17, 'S007')
  INTO dim_student (student_key, student_id) VALUES (18, 'S017')
  INTO dim_student (student_key, student_id) VALUES (19, 'S013')
  INTO dim_student (student_key, student_id) VALUES (20, 'S019')
SELECT 1 FROM dual;

INSERT ALL
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (1, 1, 1, 95, 74, 'A')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (2, 2, 1, 91, 55, 'A')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (3, 3, 1, 90, 99, 'A')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (4, 4, 1, 88, 90, 'B')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (5, 5, 1, 88, 73, 'B')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (6, 6, 1, 79, 88, 'B')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (7, 7, 1, 76, 100, 'B')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (8, 8, 1, 75, 68, 'B')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (9, 9, 1, 72, 75, 'C')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (10, 10, 1, 68, 61, 'C')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (11, 11, 1, 66, 77, 'C')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (12, 12, 1, 60, 99, 'C')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (13, 13, 1, 59, 58, 'D')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (14, 14, 1, 55, 57, 'D')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (15, 15, 1, 47, 83, 'D')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (16, 16, 1, 42, 87, 'D')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (17, 17, 1, 38, 56, 'F')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (18, 18, 1, 33, 96, 'F')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (19, 19, 1, NULL, 82, 'PENDING')
  INTO fact_student_performance (performance_key, student_key, class_key, marks_obtained, attendance_pct, expected_grade) VALUES (20, 20, 1, NULL, 82, 'PENDING')
SELECT 1 FROM dual;
COMMIT;
