# Store s08 Opening and Closing Checklist & Settlement Reference

Operational controls for Store s08 covering opening routines, register reconciliation, and sanitation procedures in timezone America/Los_Angeles.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s08_z_reports` (22 rows). |
| Cash Drawer Count | Physical count entry in `cash_drawer_counts` verified against POS cash tenders. |
| Sanitation Check | Daily routine logged in `sanitation_checks` (192 records across network). |
| Register Session | Shift-level POS drawer assignment tracked in `register_sessions` (216 rows). |

## Bespoke Formulas and Thresholds

- **Cash Variance** = `counted_amount` − `expected_amount` read from `cash_drawer_counts` and `register_reconciliations`; network variance totals $-19.00 across 72 rows in `int_cash_variances` (average $-0.26).
- **Register Settlement Ticket** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; Store s08 baseline is 972 tickets totaling $9,614.75 (mean $9.89).
- **Tender Capture Rate** = SUM(`tender_amount`) from `pos_s08_tenders` ($10,278.82 across 941 tender records) divided by gross ticket amount.
- **Dial-in Grinder Tolerance** = `calibration_value` from `grinder_calibrations`; allowed operating bounds are 16.0 to 38.0.

## Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `RECONCILED` | Register drawer balanced and closed against daily Z-report. | Yes |
| `ZREL` | Validated end-of-day settlement batch released to accounting. | Yes |
| `PENDING` | Checklist routine started at opening (05:30 shift window) but unverified. | No |
| `ACTIVE_L2` | Operational escalation flagged during daily review. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing relies strictly on `sanitation_checks` and `pos_s08_z_reports`.
- Store s08 generated 22 `pos_s08_z_reports` across 11 full operating days (2026-08-01 through 2026-08-11), reflecting 2 terminal sessions daily.
- Simulation timestamp cutoff is 2026-08-12 15:30:00; mid-day state contains partial 2026-08-12 transactions, while evening close and final settlement for that date are unposted.
- Opening shift template schedules start at 05:30; transactions logged before morning checklist sign-off indicate off-hour testing.