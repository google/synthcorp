# Store s04 Opening and Closing Checklist Reference

Operational rules and settlement thresholds for Store s04 (America/Los_Angeles) based on ground-truth logs through 2026-08-26 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup starting at shift template 05:30; includes equipment check and grinder calibration. |
| Register Settlement | Daily reconciliation matching counted cash drawers against terminal settlement totals. |
| Z-Report | POS terminal end-of-day register closure record in `pos_s04_z_reports`. |
| Sanitation Check | Food-safety routine logged in `sanitation_checks` (416 network rows, 2026-08-01 to 2026-08-26). |

## 2. Bespoke Metric Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`. Network aggregate is -$38.00 across 324 records (mean -$0.12); tolerance threshold is $0.00.
- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`. Must verify within calibrated limits: minimum 15.0, maximum 38.0.
- **Store s04 Ticket Average** = SUM(`pos_s04_tickets.gross_amt`) / COUNT(`pos_s04_tickets.ticket_id`). Benchmark is $11.47 ($23,932.33 across 2,086 tickets).
- **Store s04 Average Tender Amount** = SUM(`pos_s04_tenders.amount`) / COUNT(`pos_s04_tenders.tender_id`). Benchmark is $12.67 ($25,311.23 across 1,997 tenders).

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `BALANCED` | Register count matches system tender exactly ($0.00 cash variance). | Yes |
| `UNRESOLVED` | Drawer variance recorded in `int_cash_variances`; requires manager review. | No |
| `COMPLETED` | Sanitation routine or temperature check performed within operational window. | Yes |
| `MISSED` | Task window lapsed with zero logged check rows. | No |

## 4. Reporting Caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` have 0 rows; task verification must join `register_reconciliations` (468 rows), `cash_drawer_counts` (468 rows), and `sanitation_checks` (416 rows).
- Store s04 logged exactly 50 records in `pos_s04_z_reports` across the 25 operational days (2026-08-01 through 2026-08-25; 2 sessions per day).
- Total tender gross in `pos_s04_tenders` ($25,311.23) exceeds net ticket sales in `pos_s04_tickets` ($23,932.33) due to tip pool additions.
- The earliest morning shift begins at 05:30 America/Los_Angeles; calibration or temperature logs before 05:30 map to opening prep.