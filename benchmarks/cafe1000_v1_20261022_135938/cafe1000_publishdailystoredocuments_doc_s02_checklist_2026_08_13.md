# Store s02 Opening and Closing Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement record generated at closing (`pos_s02_z_reports`). |
| Opening Dial-in | Morning equipment calibration routine logged in `grinder_calibrations`. |
| Sanitation Check | Daily hygiene and food contact routine logged in `sanitation_checks`. |
| Cash Reconciliation | Verifying physical drawer count against expected tender total in `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Register Settlement Variance** = `actual_amount` - `expected_amount` from `cash_drawer_counts` and `register_reconciliations`. Stored in `int_cash_variances` (90 rows, total -$11.00, average -$0.12).
- **Store s02 Average Ticket** = SUM(`total_amount`) / COUNT(`ticket_id`) from `pos_s02_tickets`; evaluates to $10.02 across 1,509 tickets ($15,125.79 gross amount).
- **Store s02 Tender Realization** = SUM(`tender_amount`) from `pos_s02_tenders` ($15,964.02 across 1,445 tenders) vs $15,611.65 item gross amount across 3,507 items in `pos_s02_ticket_items`.
- **Dial-in Calibration Range** = Setting reading logged between 16.0 and 38.0 in `grinder_calibrations` (210 rows).

## 3. Operational Checklist Encodings

| Stored Entity / Table | Meaning | Stored Count |
| --- | --- | --- |
| `pos_s02_z_reports` | Store s02 closing register settlement verification (2026-08-01 to 2026-08-12) | 36 rows |
| `sanitation_checks` | Operational sanitation routine logs across stores (2026-08-01 to 2026-08-13) | 208 rows |
| `temperature_readings` | Equipment temperature monitoring readings | 832 rows |
| `store_task_templates` | Standard opening and closing checklist templates configured | 12 rows |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing relies directly on `sanitation_checks` (208 rows) and `pos_s02_z_reports` (36 rows).
- Opening shift schedules start at 05:30 and handover shifts start at 13:00 per `shift_templates` (9 rows).
- Store s02 logged exactly 36 Z-reports across 12 full days (2026-08-01 through 2026-08-12), averaging 3 drawer reconciliations daily across register sessions.
- Data cut-off is 2026-08-13 15:30:00; August 13 closing settlement Z-reports for store s02 are not yet completed in `pos_s02_z_reports`.