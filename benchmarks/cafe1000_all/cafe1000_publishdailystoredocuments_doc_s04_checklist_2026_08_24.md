# Store s04 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement record in `pos_s04_z_reports` verifying batch totals against register sessions. |
| Opening Float | Baseline cash drawer count recorded in `cash_drawer_counts` prior to shift commencement. |
| Sanitation Routine | Health compliance sweep verified via `sanitation_checks` and equipment `temperature_readings`. |
| Register Reconciliation | Shift-end balance matching POS tender entries against counted physical funds in `register_reconciliations`. |

## Metric Formulas and Thresholds

- **Drawer Cash Variance** = `actual_cash_amount` − `expected_cash_amount` from `cash_drawer_counts`; logged to `int_cash_variances` (network total: 288 rows, -$37.00 gross variance, -$0.13 average).
- **Z-Report Settlement Total** = SUM(`amount`) from `pos_s04_tenders` verified against `pos_s04_z_reports.gross_sales`; store s04 totals 46 Z-reports with $22,972.19 across 1,845 tender rows.
- **Ticket Item Line Ratio** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); s04 benchmarks at 2.57 lines per ticket (4,945 items across 1,925 tickets).
- **Sanitation Check Cadence** = COUNT(`check_id`) from `sanitation_checks` per operational day; network requires twice-daily completion across operating dates 2026-08-01 to 2026-08-24.

## Status Encodings

| Stored value | Meaning | Included in settlement |
| --- | --- | --- |
| `RECONCILED` | Drawer balanced and confirmed against terminal totals (`register_reconciliations`). | Yes |
| `CLOSED` | Register session terminated and settlement batch closed (`register_sessions`). | Yes |
| `ZREL` | Active loyalty member transaction posted before end-of-day Z-report generation. | Yes |
| `DISCREPANT` | Variance detected between system tender amounts and physical cash count. | No |

## Reporting Caveats

- `pos_s04_z_reports` contains exactly 46 records covering 2026-08-01 to 2026-08-23 (two reports per day across active registers); no records exist for 2026-08-24.
- Table `store_tasks` contains 0 rows; task auditing must reference operational tables `sanitation_checks` (384 rows) and `register_reconciliations` (432 rows).
- Opening checklists execute from shift template starts at 05:30; closing settlement occurs following afternoon shift templates ending past 13:00.
- POS ticket gross for s04 is $21,710.52 (1,925 tickets, $11.28 average) while tender transactions record $22,972.19 across 1,845 records due to split tenders and tip handling.