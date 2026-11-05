# Store s04 Opening and Closing Checklist Reference

Operational checklist covering shift opening, register settlement verification, and sanitation routines for store s04 across the 2026-08-01 to 2026-08-21 operational window.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closure record in `pos_s04_z_reports` and `pos_z_reports`. |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` at session close. |
| Settlement Reconciliation | Balancing of `pos_s04_tenders` against card processor settlement batches (`cardproc_batches`). |
| Sanitation Check | Routine cleanliness verification logged in `sanitation_checks` (336 total chain records). |

## Bespoke Metric Formulas & Thresholds

- **s04 Average Ticket** = SUM(`pos_s04_tickets.gross_revenue`) / COUNT(`pos_s04_tickets.ticket_id`); evaluates to exactly $10.93 across 1,676 tickets ($18,321.95 gross).
- **s04 Tender Variance** = SUM(`pos_s04_tenders.amount`) - SUM(`pos_s04_tickets.gross_revenue`); s04 tenders totaled $19,381.90 across 1,605 records (variance of +$1,059.95 pre-reconciliation).
- **Shift Comp Ratio** = Reads `rpt_shift_comp_ratio_daily.amount` ($2,778.26 total across 112 records, averaging $24.81 per shift).
- **Grinder Calibration Threshold** = Reads `grinder_calibrations.setting`; valid operational range is 15.0 to 38.0.

## Status Encodings

| Stored value | Meaning | Counts in Daily Audit |
| --- | --- | --- |
| `pos_s04_z_reports` | Shift register end-of-day settlement (40 records, 2026-08-01 to 2026-08-20). | Yes |
| `cash_drawer_counts` | Verification count for register sessions (378 chain records). | Yes |
| `register_reconciliations` | Final balanced register settlement verification (378 chain records). | Yes |
| `sanitation_checks` | Sanitation protocol task completion log (336 chain records). | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies directly on `sanitation_checks`, `grinder_calibrations`, and `pos_s04_z_reports`.
- POS export batches and `pos_s04_z_reports` run through 2026-08-20; simulation timestamp 2026-08-21 15:30:00 contains partial intraday data only.
- Store s04 registered 4,185 line items ($18,873.25) across 1,676 tickets, yielding an average line value of $4.51.
- Global cash variances across chain reconciliations (`int_cash_variances`) recorded 234 rows netting -$18.00 (average -$0.08 per event).