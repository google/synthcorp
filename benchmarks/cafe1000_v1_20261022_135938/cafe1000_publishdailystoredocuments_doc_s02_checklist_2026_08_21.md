# Store s02 Opening and Closing Operational Reference

Operational checklists, register settlement verification, and sanitation routines for store `s02` spanning 2026-08-01 through 2026-08-21.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Morning grinder calibration logged in `grinder_calibrations` (range 15.0 to 38.0) before opening. |
| Z-Report | POS end-of-day register settlement; store `s02` generated 60 reports across the 20-day period. |
| Sanitation Check | Daily routine hygiene inspection logged in `sanitation_checks` (336 records chain-wide). |
| Cash Drawer Count | Physical count entry in `cash_drawer_counts` verified against `register_reconciliations`. |

## Checklist Metrics and Thresholds

- **Register Cash Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`cash_drawer_counts.actual_amount`); net variance across evaluated sessions ran at -$18.00 across 234 rows in `int_cash_variances`.
- **Dial-in Calibration Limit** = `grinder_calibrations.setting_value` must register between 15.0 and 38.0 before the earliest shift template starting at 05:30.
- **Daily Drawer Settlement Count** = COUNT(`pos_s02_z_reports`); requires exactly 3 Z-reports per business day for store `s02` (60 reports across 20 operating days).
- **Food Safety Compliance Log** = COUNT(`ops_mart_food_safety_daily.reading_id`); requires daily temperature and sanitation logging (107 records recorded chain-wide).

## Status and Template Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `05:30` | Earliest opening shift template time in `shift_templates`. | Yes |
| `13:00` | Latest midday turnover shift template time in `shift_templates`. | Yes |
| `ZREL` | Reconciled register batch verified in `view_member_zrel_count_2026_08_21`. | Yes |
| `ACTIVE_L2` | Active store operational state for corporate location `s02`. | Yes |

## Reporting Caveats

- `pos_s02_z_reports` contains 60 records ending on 2026-08-20; the closing report for 2026-08-21 is not present at snapshot timestamp 15:30:00.
- Both `store_tasks` and `store_task_completions` have 0 rows; task verification must be audited using `grinder_calibrations`, `sanitation_checks`, and `pos_s02_z_reports`.
- Tender total ($29,285.99 across 2,450 rows in `pos_s02_tenders`) exceeds ticket total ($27,587.74 across 2,537 rows in `pos_s02_tickets`) due to tips and split tenders.
- Store-specific tables `hourly_traffic_s02_wk1` through `hourly_traffic_s02_wk4` contain 0 rows; pull traffic from `int_hourly_store_sales`.