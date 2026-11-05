# Store s07 Opening and Closing Checklist Reference

Operational checklist execution, register settlements, and sanitation tracking for store `s07` across the operational window 2026-08-01 to 2026-08-09 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-In | Morning calibration recorded in `grinder_calibrations` (target range 17.0–38.0). |
| Z-Report | Final end-of-day register settlement batch; Store s07 logged 16 rows in `pos_s07_z_reports`. |
| Drawer Count | Cash audit captured in `cash_drawer_counts` at register open and close sessions. |
| Sanitation Check | Food safety and surface routine recorded in `sanitation_checks` (144 chain-wide logs). |

## Bespoke Metrics & Thresholds

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Chain-wide variance aggregated to $-1.00 across 18 rows in `int_cash_variances`.
- **Z-Report Tender Reconciliation** = `SUM(pos_s07_tenders.amount)` − `pos_s07_z_reports.reported_total`. For s07, total tenders logged equal $6,811.52 across 645 records.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting` must register between 17.0 and 38.0 prior to opening shift (earliest shift template start: 05:30).
- **Sanitation Routine Completion Rate** = Count of `sanitation_checks` entries per store-day; target is 2 checks daily (chain logged 144 checks over 9 days across 8 active stores).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `Z_CLOSED` | Register session closed with verified Z-report (`pos_s07_z_reports`). 16 reports in s07. | Yes |
| `RECONCILED` | Register drawer reconciled against tenders in `register_reconciliations` (162 chain rows). | Yes |
| `UNRECONCILED` | Register drawer closed with pending or missing reconciliation audit. | No |
| `PASS` | Sanitation check or temperature reading within acceptable food safety limits. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist compliance must be derived directly from `sanitation_checks`, `grinder_calibrations`, and `pos_s07_z_reports`.
- Store s07 generated 666 tickets ($6,343.41 gross), 1,502 ticket items ($6,538.10 gross), and 645 tender records ($6,811.52) through 2026-08-08; Z-reports do not exist for 2026-08-09 as of simulation cut-off 15:30:00.
- Water filter changes were executed exclusively on 2026-08-07 across the chain (16 records in `water_filter_changes`); do not filter for daily occurrences.
- POS sync errors (`pos_sync_errors`, 3 rows chain-wide) may delay immediate appearance of ticket line items in `pos_s07_ticket_items`.