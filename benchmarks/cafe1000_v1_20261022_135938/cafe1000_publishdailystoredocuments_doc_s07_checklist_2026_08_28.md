# Store s07 Opening and Closing Checklist: Operational Reference

Operational guidelines, register settlement verification, and sanitation routines for store s07 across 2026-08-01 through 2026-08-28.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register closure record in `pos_z_reports` and `pos_s07_z_reports`. |
| Register Session | Active cashier shift window logged in `register_sessions`. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` (448 chain-wide rows). |
| Cash Drawer Count | Physical till count logged in `cash_drawer_counts` prior to reconciliation. |

## 2. Bespoke Metric Formulas & Thresholds

- **Register Settlement Variance** = SUM(`pos_z_reports.net_sales`) − SUM(`pos_tenders.tender_amount`). Must equal $0.00 at shift close.
- **Store s07 Average Ticket** = `pos_s07_tickets.gross_amount` ($26,630.70) ÷ volume (2,284 tickets) = $11.66.
- **Grinder Calibration Threshold** = Calibration setting tracked in `grinder_calibrations`; valid operating range is 15.0 to 38.0.
- **Drawer Settlement Discrepancy** = Physical count minus expected cash in `int_cash_variances`; network aggregated $-32.00 across 360 records.

## 3. Status and Entity Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s07_tickets` | Completed POS transactions at s07 (2,284 rows, $26,630.70). | Yes |
| `pos_s07_tenders` | Processed payment tenders at s07 (2,202 rows, $28,297.41). | Yes |
| `pos_s07_z_reports` | Approved closing register reconciliations at s07 (54 runs). | Yes |
| `sanitation_checks` | Store sanitation checklists (chain total 448 records, 2026-08-01 to 2026-08-28). | No (Operational) |

## 4. Reporting Caveats

- `pos_s07_z_reports` spans 54 reconciliation events from 2026-08-01 to 2026-08-27; records for 2026-08-28 settle during post-close ingestion.
- `store_tasks` and `store_task_completions` contain 0 records; verify task execution using `sanitation_checks` (448 rows) and `temperature_readings` (1,793 rows).
- POS tender settlement in `pos_s07_tenders` ($28,297.41 across 2,202 tenders) exceeds ticket totals ($26,630.70) due to tips and card processing adjustments.
- System-wide operational checklists in `ops_mart_task_compliance` remain unpopulated (0 rows); query staging tables directly.