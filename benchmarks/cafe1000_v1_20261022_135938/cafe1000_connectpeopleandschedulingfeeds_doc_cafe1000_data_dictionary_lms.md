# LMS Landing Zone Data Dictionary & Schema Reference

As of 2026-08-01 05:00:00, all 8 raw LMS landing tables hold 0 rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Learning Path | Ordered curriculum grouping modules across courses via `lms_learning_paths`. |
| Enrollment | Employee registration in a specific course via `lms_enrollments`. |
| Quiz Attempt | Individual evaluation submission logged in `lms_quiz_attempts`. |
| Certificate | Compliance credential recorded in `lms_certificates` with defined validity. |

## 2. Metric Formulas

- **Course Completion Rate** = COUNT(DISTINCT CASE WHEN `status` = 'COMPLETED' THEN `enrollment_id` END) ÷ NULLIF(COUNT(`enrollment_id`), 0) from `lms_enrollments`.
- **Quiz Pass Rate** = COUNT(CASE WHEN `score` >= `passing_score` THEN 1 END) ÷ NULLIF(COUNT(`attempt_id`), 0) from `lms_quiz_attempts`; standard threshold is 80%.
- **Path Progress** = COUNT(DISTINCT `completed_module_id`) ÷ NULLIF(`total_modules`, 0) evaluated across `lms_path_assignments` and `lms_modules`.
- **Certification Validity Window** = DATEDIFF(day, `issued_at`, `expires_at`) from `lms_certificates`; compliance target is 365 days.

## 3. Status Encodings

| Stored value | Meaning | Counts as Complete |
| --- | --- | --- |
| `ASSIGNED` | Curriculum dispatched to learner; no modules opened. | No |
| `IN_PROGRESS` | Learner initiated at least one module or attempt. | No |
| `PASSED` | Assessment score met or exceeded `passing_score`. | Yes |
| `FAILED` | Assessment score strictly below `passing_score`. | No |
| `COMPLETED` | All course or path modules fully satisfied. | Yes |
| `EXPIRED` | Current timestamp exceeds certificate `expires_at`. | No |

## 4. Reporting Caveats

- All 8 landing tables (`lms_courses`, `lms_modules`, `lms_enrollments`, `lms_completions`, `lms_quiz_attempts`, `lms_certificates`, `lms_learning_paths`, `lms_path_assignments`) contain 0 rows as of 2026-08-01 05:00:00.
- Core table `training_courses` holds 4 rows and does not maintain foreign key integrity with `lms_courses`.
- Multiple retries generate multiple rows in `lms_quiz_attempts`; partition by `enrollment_id` and rank by `attempt_timestamp DESC` for latest score.
- Expiration in `lms_certificates` is time-derived against `expires_at` and is never updated in-place via landing status updates.