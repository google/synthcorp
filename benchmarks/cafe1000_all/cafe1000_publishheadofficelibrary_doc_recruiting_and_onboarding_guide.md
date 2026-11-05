# Recruiting and Onboarding Guide Reference

Operational state as of 2026-08-01 05:00:00 across 20 store locations, 112 active employees, and 6 job roles.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Job Requisition | Store-level hiring requisition in `job_requisitions`; 20 total requisitions recorded. |
| Candidate Pool | Applicant entities recorded in `candidates`; 20 profiles logged (IDs 1 through 20). |
| Job Posting | Active job listing in `job_postings`; 20 records posted 2026-08-01 02:00:00. |
| Shift Template | Scheduling template in `shift_templates`; 9 templates with start times spanning 05:30 to 13:00. |
| Training Catalog | Mandatory instructional units in `training_courses`; 4 distinct courses configured. |

## 2. Metrics

- **Offer-to-Requisition Ratio** = COUNT(`offers`) ÷ COUNT(`job_requisitions`). Currently 1.00 (20 offers logged for 20 requisitions as of 2026-08-01 02:00:00).
- **Store Staffing Density** = COUNT(`employees`) ÷ COUNT(`stores`). Evaluates to 5.60 employees per store (112 employees across 20 stores).
- **Role Assignment Rate** = COUNT(`employee_job_roles`) ÷ COUNT(`employees`). Baseline requirement is 1.00; exactly 112 assignments exist for 112 employees across 6 `job_roles`.
- **Training Completion Rate** = COUNT(`training_completions`) ÷ COUNT(`employees`). Currently 0.00 (0 completions logged across 4 courses).

## 3. Reporting Caveats

- Tables `onboarding_checklists` and `onboarding_tasks` contain 0 rows; queries tracking onboarding progression must account for missing records.
- All recruitment tables (`candidates`, `job_requisitions`, `job_postings`, `applications`, `interviews`, `offers`) contain exactly 20 records stamped 2026-08-01 02:00:00.
- Earliest employee hire date in `employees` is 2026-07-15; no historical employee records exist prior to this date.
- Benefits tracking has 4 configurations in `benefit_plans` but 0 records in `benefit_enrollments`.