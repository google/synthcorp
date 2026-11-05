# Store s01 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning protocol (05:30 shift start) covering grinder calibration, refrigeration temp logging, and cash float verification. |
| Z-Report | Final end-of-day register settlement generated in `pos_s01_z_reports` (39 total store reports). |
| Register Reconciliation | Balancing counted drawer currency against POS tenders in `register_reconciliations`. |
| Sanitation Check | Daily hygiene and line cleaning records stored in `sanitation_checks` (224 network rows). |

## Bespoke Metric Formulas and Thresholds

- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network variance across 108 records totals `$-16.00` (average `$-0.15`).
- **Tender-to-Sales Settlement Ratio** = SUM(`pos_s01_tenders.amount`) ÷ SUM(`pos_s01_tickets.total_amount`). For s01, `$18,583.87` (1,632 tenders) against `$17,376.10` (1,682 tickets).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`. Maintained between 16.0 and 38.0 during dial-in checks.
- **Daily Food Safety Coverage** = COUNT(`sanitation_checks.check_id`) per store-day; target is 2 checks daily.

## Status Code Encodings

| Stored value | Meaning | Operational Checklist Status |
| --- | --- | --- |
| `COMPLETED` | Task, calibration, or sanitation check verified and filed. | Counts |
| `SETTLED` | Register session closed with balanced cash drawer count. | Counts |
| `VARIANCE_FLAG` | Cash count discrepancy exceeds store tolerance threshold. | Exclude |
| `OPEN` | Shift template active without closing reconciliation. | Exclude |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must join directly to `pos_s01_z_reports`, `sanitation_checks`, and `cash_drawer_counts`.
- While system `register_reconciliations` spans 2026-08-01 through 2026-08-14, `pos_s01_z_reports` terminates on 2026-08-13 (39 total records).
- Total `pos_s01_tenders` ($18,583.87) exceeds `pos_s01_tickets` ($17,376.10) because tip line items and external processing adjustments settle into tenders.
- Opening shift template schedules commence at 05:30; log timestamps prior to 05:30 reflect opening prep rather than regular trading hours.