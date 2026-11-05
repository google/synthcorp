# Store s04 Opening and Closing Checklist Operational Reference

Operational logging reference for Store s04 across opening workflows, register settlement, and sanitation routines.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement balancing cash and tender totals (`pos_s04_z_reports`). |
| Sanitation Check | Routine cleanliness and food safety inspection record logged in `sanitation_checks`. |
| Drawer Count | Physical count of register currency at open/close recorded in `cash_drawer_counts`. |
| Shift Template | Standardized shift configuration spanning earliest start `05:30` to close `13:00`. |

## Bespoke Formulas and Thresholds

- **Store s04 Gross Revenue** = SUM(`pos_s04_tickets.total_amount`). Baseline volume is 1,841 tickets totaling $20,596.92 (average $11.19/ticket).
- **Store s04 Tender Reconciliation** = SUM(`pos_s04_tenders.amount`). Baseline volume is 1,762 tenders totaling $21,763.94 (average $12.35/tender).
- **Cash Variance Daily** = `actual_drawer_cash` − `expected_drawer_cash` from `rpt_cash_variance_daily` (128 rows, net variance $0.00 across settled registers).
- **Food Safety Verification** = Daily log compliance evaluated via `ops_mart_food_safety_daily` (129 rows) and `view_food_safety_log_summary_*`.

## Status and Category Encodings

| Stored value | Meaning | Checklist Complete |
| --- | --- | --- |
| `ACTIVE_L2` | Fully reconciled POS settlement batch. 44 records in `pos_s04_z_reports`. | Yes |
| `ZREL` | Register session closed and released to daily accounting. | Yes |
| `OPEN` | Active register session or pending checklist tasks. | No |
| `AUDIT_PEND` | Drawer discrepancy flagged for management review. | No |

## Reporting Caveats

- `pos_s04_z_reports` contains 44 settlement batches covering 2026-08-01 to 2026-08-22; August 23 settlements remain open in simulation runtime.
- Store task templates include 12 definitions in `store_task_templates`, but runtime execution rows in `store_tasks` and `fct_store_tasks` are 0; verify task completion via `pos_s04_z_reports` and `sanitation_checks` (368 total rows).
- Temperature audits for opening food safety pull from `temperature_readings` (1,473 rows) with zero recorded `temperature_excursions`.
- Total executed transactions across database systems stand at 2,556 as of simulation timestamp 2026-08-23 15:30:00 America/Los_Angeles.