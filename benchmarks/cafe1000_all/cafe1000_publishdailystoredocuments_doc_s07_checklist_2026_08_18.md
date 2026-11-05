# Store s07 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation logging for Store s07 across 2026-08-01 through 2026-08-18.

## 1. Terminology

| Term | Definition |
| --- | --- |
| POS Z-Report | Final end-of-day register settlement record in `pos_s07_z_reports` and `pos_z_reports`. |
| Drawer Reconciliation | Variance between counted drawer cash in `cash_drawer_counts` and POS expected cash in `register_reconciliations`. |
| Sanitation Check | Routine food safety verification logged per shift in `sanitation_checks`. |
| Dial-in Waste | Espresso calibration volume logged during opening grinder check in `grinder_calibrations`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Register Cash Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`. Flags audit if variance exceeds ±$5.00.
- **Grinder Dial-In Target** = `shot_time_seconds` from `grinder_calibrations`. Calibration range must sit between 15.0s and 38.0s.
- **Store s07 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`. Benchmark is $10.60 across 1,430 tickets ($15,159.32 gross).
- **Shift Tender Variance** = `tender_amount` from `pos_s07_tenders` ($16,134.02 across 1,380 records) vs settled ticket gross ($15,159.32).

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `COMPLETED` | Task or sanitation check verified and signed off. | Yes |
| `PENDING` | Shift open/close task assigned but awaiting manager signoff. | No |
| `EXCEPTION` | Cash drawer or temperature check outside tolerance. | Yes (Audit required) |
| `MISSED` | Required routine skipped during business day. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance relies on downstream logs (`pos_s07_z_reports`, `sanitation_checks`, `temperature_readings`).
- Store s07 register closing totals require querying `pos_s07_z_reports` (34 reports) instead of generic unpartitioned tables.
- Temperature logging in `temperature_readings` (1,152 readings network-wide) and 288 `sanitation_checks` run 2026-08-01 to 2026-08-18; days with 0 entries represent off-cycle audit gaps.
- POS ticket sync errors (`pos_sync_errors` = 8 rows network-wide) must be excluded when reconciling raw POS tickets against GL bank batches.