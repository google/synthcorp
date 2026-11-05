# Day 5 (2026-08-05) Equipment Breakdown & Maintenance Incident Report

Official record of the primary espresso machine failure during the morning rush on `business_date = '2026-08-05'` (simulation state as of `2026-08-05 08:00:00`: 1,090 `receipts`, 2,187 `receipt_lines`, 56 `shift_assignments`, 8 `employees`).

## 1. Incident Terminology & Specifications

| Term | Definition |
| --- | --- |
| Primary Espresso Machine Failure | Grouphead pressure valve and boiler heating element failure on `2026-08-05`. |
| Morning Downtime Window | `07:00` to `10:00` (exactly 3.0 hours of outage during the `opening` shift). |
| Emergency Repair Invoice | $420.00 ($420.0) emergency technician repair expenditure. |
| Reporting Authority | Hannah Gallagher (`employee_id = 3`, `job_role = 'shift lead'`), who logged the incident and coordinated the repair during `shift_id = 9`. |

## 2. Shift & Financial Metrics

- **Incident Downtime Hours** = `3.0` hours (`07:00` to `10:00`), overlapping `shift_assignments` where `business_date = '2026-08-05'` and `shift_name = 'opening'` (`05:30` to `10:00`).
- **Emergency Maintenance Cost** = `$420.00` ($420.0), deducted as an off-ledger operational expense for `2026-08-05` outside of `receipts` ($9,646.81 across 1,090 records) and `daily_sales_summary` ($7,420.81 across 4 records through `2026-08-04`).
- **On-Duty Opening Labor Rate** = `$21.00`/hr (`hourly_rate = 21.0`) for `employee_id = 3` (Hannah Gallagher) plus `$17.50`/hr (`hourly_rate = 17.5`) for `employee_id = 7` (Marcus Vance).

## 3. Day 5 Shift Roster Encodings (`2026-08-05`)

| `shift_id` | `shift_name` | Window (`shift_start`–`shift_end`) | `register_id` | `employee_id` & `full_name` | `job_role` (`hourly_rate`) | Incident Role |
| --- | --- | --- | --- | --- | --- | --- |
| `9` | `opening` | `05:30`–`10:00` | `1` | `3` — Hannah Gallagher | `shift lead` (`21.0`) | Logged incident & coordinated repair |
| `10` | `opening` | `05:30`–`10:00` | `2` | `7` — Marcus Vance | `barista` (`17.5`) | On-duty opening barista during outage |
| `37` | `closing` | `10:00`–`14:30` | `1` | `3` — Hannah Gallagher | `shift lead` (`21.0`) | Post-repair closing lead |
| `38` | `closing` | `10:00`–`14:30` | `2` | `7` — Marcus Vance | `barista` (`17.5`) | Post-repair closing barista |

## 4. Reporting Caveats

- This document (`doc_cafe_espresso_machine_incident_report.md`) is the sole official record of the `2026-08-05` breakdown and the `$420.00` repair expenditure; no maintenance expense table exists in the database schema.
- `daily_sales_summary` (4 rows) and `register_reconciliations` (8 rows) only cover `2026-08-01` through `2026-08-04` and do not yet reflect `2026-08-05` activity.