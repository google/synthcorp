# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, settlement thresholds, and sanitation routine logs for store s03 as of 2026-08-06 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register closing summary stored in `pos_s03_z_reports` / `pos_z_reports`. |
| Settlement Reconciliation | Session balancing record in `register_reconciliations` verifying physical cash against drawer receipts. |
| Dial-in Calibration | Morning espresso grinder adjustment recorded in `grinder_calibrations` (valid range: 18.0 to 38.0). |
| Sanitation Check | Routine cleanliness and food safety inspection recorded in `sanitation_checks`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`; threshold is strictly $0.00.
- **Tender Coverage Ratio** = SUM(`pos_s03_tenders.amount`) ÷ SUM(`pos_s03_tickets.total_amount`); Store s03 baseline is $4,011.68 tendered across 387 tenders against $3,785.44 across 406 tickets (ratio: 1.0598).
- **Dial-in Compliance** = `grinder_calibrations.setting_value` BETWEEN 18.0 AND 38.0; checked during morning open prior to 06:00.
- **Average Item Revenue** = SUM(`pos_s03_ticket_items.item_total`) ÷ COUNT(`pos_s03_ticket_items.item_id`); s03 ground truth is $3,900.00 ÷ 911 items = $4.28.

## 3. Checklist Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `05:30` | Earliest opening shift template start time in `shift_templates`. | Yes |
| `13:00` | Latest mid-day shift template transition in `shift_templates`. | Yes |
| `10` | Total completed Z-reports for s03 in `pos_s03_z_reports`. | Yes |
| `0` | Completed task rows in `store_tasks` and `store_task_completions`. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; opening and closing verification relies exclusively on `pos_s03_z_reports`, `cash_drawer_counts`, and `sanitation_checks`.
- Store s03 Z-reports cover 2026-08-01 through 2026-08-05 (10 reports across 2 registers); the 2026-08-06 close is unposted as of the 15:30:00 simulation cutoff.
- Network sanitation logs total 96 records and equipment temperature logs total 384 records from 2026-08-01 to 2026-08-06; gaps represent unperformed routines rather than zero values.
- Store s03 ticket volume (406 tickets) differs from tender volume (387 tenders) due to untendered or multi-item combined payments.