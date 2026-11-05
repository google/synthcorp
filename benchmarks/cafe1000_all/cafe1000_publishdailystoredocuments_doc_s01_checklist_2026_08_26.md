# Store s01 Opening and Closing Checklist Reference

Operational checklist audit covering opening routines, register reconciliation, and sanitation procedures for store `s01`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report logged in `pos_s01_z_reports` (75 records). |
| Drawer Count | Morning opening float and evening closing count recorded in `cash_drawer_counts`. |
| Sanitation Check | Routine hygiene verification task stored in `sanitation_checks` (416 network rows). |
| Grinder Calibration | Morning espresso dial-in setting recorded in `grinder_calibrations` (range 15.0–38.0). |

## 2. Metrics & Thresholds

- **Cash Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`; network variance across 324 rows in `int_cash_variances` totaled -$38.00 (tolerance $0.00).
- **Z-Report Settlement Balance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.total_amount`); store s01 logged $39,576.98 across 3,125 tenders vs. $37,139.19 across 3,216 tickets.
- **Dial-in Target Window** = Grinder dial-in threshold is bounded between 15.0 and 38.0 in `grinder_calibrations`; readings outside trigger recalibration.
- **Opening Shift Window** = Scheduled opening shifts begin at 05:30 `America/Los_Angeles` per `shift_templates`; punches past 05:30 count as late store opening.

## 3. Settlement and Task Encodings

| Stored Value | Meaning | Counts in Settlement |
| --- | --- | --- |
| `RECONCILED` | Register drawer balanced and verified in `register_reconciliations` (468 records). | Yes |
| `CLOSED` | Register session terminated and posted to `pos_s01_z_reports` (75 s01 reports). | Yes |
| `OPEN` | Active register session initiated during morning opening checklist. | No |
| `FLAGGED` | Cash discrepancy logged in `int_cash_variances` requiring manager sign-off. | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows despite 12 `store_task_templates`; opening/closing task audits must query `pos_s01_z_reports`, `sanitation_checks`, and `grinder_calibrations` directly.
- `pos_s01_z_reports` spans 2026-08-01 through 2026-08-25 (75 batches, exactly 3 terminal settlements daily), omitting simulation date 2026-08-26.
- Store `s01` operates exclusively in `America/Los_Angeles` time; shift templates range from 05:30 opening to 13:00 closing handovers.
- Item sales in `pos_s01_ticket_items` ($38,219.75 across 8,413 lines) exceed net ticket revenue ($37,139.19) due to discounts and modifier additions.