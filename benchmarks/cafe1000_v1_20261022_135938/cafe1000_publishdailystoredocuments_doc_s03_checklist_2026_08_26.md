# Store s03 Opening and Closing Operational Reference

Operational checklists, register settlement, and sanitation logging for Store s03 through 2026-08-26 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning setup routines including shift verification, grinder dial-in calibration, and cold-holding temperature logging before trade. |
| Z-Report | Final end-of-day register settlement export generated at closing from `pos_z_reports` (or legacy `pos_s03_z_reports`). |
| Sanitation Check | Food safety station inspection logged in `sanitation_checks` (416 enterprise rows) and `ops_mart_food_safety_daily`. |
| Drawer Variance | Difference between physical count in `cash_drawer_counts` and theoretical register total in `register_reconciliations`. |

## Metrics and Formulas

- **Store s03 Net POS Sales** = `SUM(pos_s03_tickets.amount)`: 2,039 tickets totaling $23,538.49 (average ticket $11.54) between 2026-08-01 and 2026-08-25.
- **Store s03 Tender Settlement** = `SUM(pos_s03_tenders.amount)`: 1,965 tenders totaling $24,958.11 (average $12.70).
- **Z-Report Settlement Rate** = Count of `pos_s03_z_reports` = 50 reports totaling $24,958.11 across the 25-day operational window (exactly 2 closing reconciliations per day).
- **Grinder Calibration Threshold** = Calibration range recorded in `grinder_calibrations` must sit between 15.0 and 38.0.
- **Cash Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount` (tracked companywide across 324 records in `int_cash_variances` net -$38.00).

## Checklist Status and Entity Encodings

| Stored Code | Context / Table | Meaning | Counts in Daily Close |
| --- | --- | --- | --- |
| `s03` | `stores.store_id` | Store identifier (America/Los_Angeles timezone) | Yes |
| `pos_s03_z_reports` | Store raw Z-reports | 50 records, 2026-08-01 to 2026-08-25 | Yes |
| `pos_s03_ticket_items` | Store raw items | 5,343 line items ($24,229.35 gross, avg $4.53) | Yes |
| `COMPLETED` | `store_tasks` | Operational checklist routine finished | No (0 active rows in table) |

## Reporting Caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` currently contain 0 rows; task verification relies directly on `sanitation_checks` (416 rows), `temperature_readings` (1,665 rows), and `grinder_calibrations` (418 rows).
- POS station raw data for Store s03 ends at 2026-08-25; data for current simulation date 2026-08-26 has not completed closing settlement.
- Shift assignments and time punches operate on shift templates bounded between 05:30 (earliest opening) and 13:00 (mid/closing template start).