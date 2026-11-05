# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation tracking for store `s03`.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-trade verification covering POS terminal configuration, opening float count, and food safety calibration. |
| Z-Report | Final end-of-day register settlement generated from `pos_z_reports` / `pos_s03_z_reports` summarizing tenders and gross totals. |
| Cash Drawer Count | Physical drawer tally logged in `cash_drawer_counts` against register balance. |
| Sanitation Check | Food safety and sanitization log captured in `sanitation_checks` (432 enterprise rows) across operational dates 2026-08-01 to 2026-08-27. |

## Bespoke Metric Formulas & Thresholds

- **s03 Ticket Average** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Historical baseline is $11.66 ($24,639.28 across 2,114 tickets).
- **s03 Tender Average** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`). Baseline is $12.83 ($26,138.70 across 2,037 records).
- **Z-Report Settlement Average** = SUM(`pos_z_reports.total_amount`) ÷ COUNT(`pos_z_reports.id`). Baseline is $521.70 across 444 chain-wide reports (52 runs for store `s03`).
- **Grinder Calibration Threshold** = Target grind size recorded in `grinder_calibrations`; valid range is between 15.0 and 38.0.

## Status Encodings

| Stored value | Meaning | Counts in Settlement |
| --- | --- | --- |
| `pos_s03_tickets` | Stored store-level POS receipts (2,114 rows, $24,639.28). | Yes |
| `pos_s03_ticket_items` | Itemized line sales for s03 (5,592 rows, $25,372.45). | Yes |
| `pos_s03_tenders` | Payment settlement records for s03 (2,037 rows, $26,138.70). | Yes |
| `pos_s03_z_reports` | End-of-day register Z-settlements (52 records). | Verification Only |

## Reporting Caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; task verification relies directly on `sanitation_checks` (432 rows) and `pos_s03_z_reports`.
- POS raw export batch coverage spans 2026-08-01 through 2026-08-26; tickets on 2026-08-27 remain open until the 15:30:00 simulation cutoff closes the trading window.
- Sanitation checks produced 0 records on 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, 2026-08-23, and 2026-08-26 in daily audit views.
- Do not join `store_hours` (0 rows) to calculate checklist compliance; use shift start templates starting at 05:30.