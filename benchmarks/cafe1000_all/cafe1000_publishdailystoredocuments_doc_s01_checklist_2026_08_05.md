# Store s01 Opening and Closing Checklist Reference

Operational checklist rules covering morning opening, register settlement verification, and sanitation routines for Store s01 across 2026-08-01 through 2026-08-05.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Mandatory prep completed prior to earliest shift template (05:30), logged in `sanitation_checks` and `temperature_readings`. |
| Z-Report | Final register settlement report in `pos_s01_z_reports` verifying end-of-day tender balances against `pos_s01_tenders`. |
| Cash Drawer Count | Physical currency count stored in `cash_drawer_counts` matched to `register_reconciliations`. |
| Grinder Calibration | Dial-in check recorded in `grinder_calibrations`; must sit between setting 18.0 and 38.0. |

## 2. Bespoke Metrics & Thresholds

- **Register Settlement Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_z_reports.gross_sales`). Threshold is $0.00; Store s01 gross tender volume totals $5,113.26 across 494 records versus $4,813.82 ticket gross across 510 tickets.
- **Drawer Reconciliation Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Variance > $5.00 triggers immediate manager sign-off.
- **Sanitation Log Compliance** = COUNT(`sanitation_checks.check_id`) per operational day. Threshold is exactly 16 checks daily across the network (80 rows total across 5 days).
- **Cold Storage Hold Threshold** = MAX(`temperature_readings.temp_value`). Any cold unit reading > 41.0°F requires immediate escalation.

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `pos_s01_z_reports` | Verified end-of-day register settlement (12 rows across 2026-08-01 to 2026-08-04). | Yes |
| `sanitation_checks` | Sanitation routine passed and logged (80 rows total). | Yes |
| `pos_sync_errors` | Register synchronization failure (2 network rows). Requires manual audit before store close. | No |
| `maintenance_work_orders` | Active equipment ticket (1 row total). If open on espresso line, blocks opening sign-off. | No |

## 4. Reporting Caveats

- Store operational timezone is strictly `America/Los_Angeles`; checklist tasks dated after 23:59:59 belong to the following operational business date.
- `pos_s01_z_reports` only contain records through 2026-08-04; August 5 mid-day settlements (prior to 15:30:00 timestamp) remain in open register sessions (`register_sessions`).
- Void transactions (`pos_voids_raw`: 55 rows network-wide) do not reduce settlement counts in `pos_s01_z_reports`.
- Daily sales summaries (`daily_sales_summary`: 40 rows) finalize only after both evening sanitation logs and register reconciliations are submitted.