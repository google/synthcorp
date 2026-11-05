# Store s02 Operational Checklist & Register Settlement Reference

Operational logs for Store s02 covering opening procedures, register settlement, and sanitation routines across 2026-08-01 through 2026-08-04 (simulation timestamp 2026-08-04 15:30:00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report generated at shift close from POS terminal (`pos_s02_z_reports`). |
| Calibration Check | Grinder burr spacing recorded in dial units (chain range: 18.0–38.0) during opening routines. |
| Sanitation Check | Scheduled food-contact surface and wash station audit logged in `sanitation_checks`. |
| Drawer Count | Opening base cash float and closing count recorded in `cash_drawer_counts`. |

## 2. Settlement & Compliance Metrics

- **Register Cash Variance** = `closing_amount` − (`opening_amount` + `cash_sales` − `cash_refunds`) from `register_reconciliations`; flag threshold is variance ≠ $0.00.
- **Store s02 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; runs at $8.74 across 372 tickets ($3,253.04 gross).
- **Tender Realization Rate** = SUM(`amount`) from `pos_s02_tenders` ($3,489.80 across 360 lines) ÷ SUM(`total_price`) from `pos_s02_ticket_items` ($3,360.50 across 785 lines).
- **Sanitation Daily Pass Rate** = COUNT(`check_id`) WHERE `result = 'PASS'` ÷ COUNT(`check_id`) from `sanitation_checks` (64 total chain records, 2026-08-01 to 2026-08-04).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Completed register session in `register_sessions` (72 chain rows). | Yes |
| `BALANCED` | `register_reconciliations` row matching expected drawer counts. | Yes |
| `PASS` | Inspection task completed within tolerance in `sanitation_checks`. | Yes |
| `FAIL` | Sanitation failure requiring corrective wipe/re-test before opening. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening/closing checklist auditing must query physical telemetry (`sanitation_checks`: 64 rows, `temperature_readings`: 256 rows, `grinder_calibrations`: 64 rows).
- POS Z-reports for store s02 (`pos_s02_z_reports`) total 9 rows spanning only 2026-08-01 to 2026-08-03; 2026-08-04 closing Z-reports are ungenerated as of 15:30:00.
- `pos_s02_tenders` records 360 transactions totaling $3,489.80 against 372 tickets, reflecting mixed split tenders and untendered voids.
- Opening shift template execution begins at 05:30 and mid-shifts close at 13:00 per `shift_templates`.