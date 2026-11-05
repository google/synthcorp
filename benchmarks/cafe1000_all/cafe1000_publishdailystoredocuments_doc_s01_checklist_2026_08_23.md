# Store s01 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Checklist Template | Standard operating procedure definition in `store_task_templates` (12 templates configured). |
| Z-Report | POS terminal end-of-day register settlement record in `pos_s01_z_reports` (66 runs logged). |
| Register Session | Active terminal operating window from `register_sessions` (420 sessions network-wide). |
| Sanitation Check | Food safety and cleaning verification recorded in `sanitation_checks` (368 logs recorded). |

## Metrics

- **Register Cash Reconciliation** = `actual_count` − `expected_count` from `cash_drawer_counts` and `register_reconciliations` (414 reconciliations logged from 2026-08-01 to 2026-08-23).
- **Store s01 Average Ticket** = SUM(`pos_s01_tickets`.`amount`) ÷ COUNT(`pos_s01_tickets`); yields $11.24 across 2,862 tickets ($32,166.89 gross amount).
- **Store s01 Tender Realization** = SUM(`pos_s01_tenders`.`amount`) across all settlement tenders ($34,303.75 across 2,776 records).
- **Grinder Calibration Tolerance** = Setting value in `grinder_calibrations`; must fall between 15.0 and 38.0 across all 370 opening calibration events.

## Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; task verification queries must join operational evidence from `register_reconciliations`, `sanitation_checks`, and `pos_s01_z_reports`.
- Store s01 Z-report data spans 2026-08-01 through 2026-08-22; August 23 settlement is incomplete as of simulation timestamp 2026-08-23 15:30:00.
- `sanitation_checks` logs are absent on five reporting dates: 2026-08-07, 2026-08-13, 2026-08-15, 2026-08-20, and 2026-08-23 (`view_food_safety_log_summary` shows 0 rows).
- Total `register_sessions` (420 rows) exceeds `cash_drawer_counts` (414 rows) by 6 uncounted sessions network-wide.