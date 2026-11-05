# Store s08 Operational Checklist & Settlement Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Morning prep including grinder calibration (17.0–38.0 range) and sanitation verification. |
| Z-Report | Final end-of-day register closure record stored in `pos_s08_z_reports` (16 total runs). |
| Cash Reconciliation | Comparison of physical counts to expected drawer totals in `register_reconciliations`. |
| Sanitation Check | Hygiene inspections logged in `sanitation_checks` (144 system-wide records). |

## 2. Metric Formulas and Thresholds

- **Cash Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`; chain variance totals -$1.00 across 18 rows in `int_cash_variances` (average -$0.06).
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; Store s08 generated $6,796.89 across 722 tickets ($9.41 average).
- **Tender Settle Ratio** = SUM(`amount`) from `pos_s08_tenders` ($7,243.80 across 699 records) ÷ SUM(`total_amount`) from `pos_s08_tickets` ($6,796.89).
- **Grinder Calibration Range** = Setting values evaluated in `grinder_calibrations`; bound between 17.0 and 38.0 across 146 recorded calibrations.

## 3. Settlement and Status Encodings

| Stored value | Meaning | Counts toward register close |
| --- | --- | --- |
| `pos_s08_z_reports` | Daily terminal settlement record (16 runs, 2026-08-01 to 2026-08-08) | Yes |
| `card_settlements` | Processed card batches (72 network rows, $1,471.08 gross) | Yes |
| `sanitation_checks` | Standard routine log (144 rows, 2026-08-01 to 2026-08-09) | No |
| `temperature_readings` | Equipment logs (576 network readings) | No |

## 4. Reporting Caveats

- Direct checklist tables `store_tasks` and `store_task_completions` contain 0 rows; compliance audits must join `sanitation_checks` and `pos_s08_z_reports`.
- Store s08 operates in `America/Los_Angeles`; operational date boundaries reflect local Pacific time.
- Terminal tables for s08 cover dates 2026-08-01 through 2026-08-08 prior to the simulation freeze at 2026-08-09 15:30:00.
- Water filtration checklist changes (`water_filter_changes`) were executed strictly on 2026-08-07 (16 chain entries).