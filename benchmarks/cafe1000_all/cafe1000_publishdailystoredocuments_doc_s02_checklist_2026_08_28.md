# Store s02 Opening and Closing Operational Reference

Operational window 2026-08-01 to 2026-08-28 for Store `s02` (America/Los_Angeles). Ground truth records 3,462 tickets, 81 Z-reports, and register drawer counts.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s02_z_reports` (81 rows, 2026-08-01 to 2026-08-27). |
| Drawer Count | Physical cash tally stored in `cash_drawer_counts` (504 network rows) at shift opening and close. |
| Sanitation Check | Food safety and cleaning inspection recorded in `sanitation_checks` (448 network rows). |
| Grinder Calibration | Morning espresso calibration grind time logged in `grinder_calibrations` (range 15.0 to 38.0). |

## Metrics & Thresholds

- **Cash Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`; network total across reconciliations is $-32.00 in `int_cash_variances`.
- **Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; Store s02 standard is $11.63 across 3,462 tickets ($40,246.48 gross).
- **Shift Comp Ratio** = `comp_amount` ÷ `gross_amount` from `rpt_shift_comp_ratio_daily`; network total comp volume is $4,560.33 across 176 rows.
- **Tender Average** = SUM(`tender_amount`) ÷ COUNT(`tender_id`) from `pos_s02_tenders`; Store s02 baseline is $12.78 across 3,345 records ($42,735.91 gross).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `reconciled` | Drawer count matches terminal report in `register_reconciliations` | Yes |
| `passed` | Cleaning task verified compliant in `sanitation_checks` | Yes |
| `flagged` | Reconciliation discrepancy recorded in `int_cash_variances` | No |
| `void` | Line cancelled prior to tender in `pos_voids_raw` (373 rows) | No |

## Reporting Caveats

- Tables `store_tasks` and `store_task_completions` contain 0 rows; task verification is derived directly from `sanitation_checks`, `cash_drawer_counts`, and `pos_s02_z_reports`.
- Store `s02` produced 81 Z-reports between 2026-08-01 and 2026-08-27, averaging 3 register closes per operating day across active registers.
- Opening shifts map to `shift_templates` starting at 05:30; closing templates run through the 13:00 template band.
- Tender settlements in `pos_s02_tenders` ($42,735.91) exceed ticket gross revenue ($40,246.48) due to tip additions and multi-tender splits.