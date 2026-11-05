# Store s01 Opening and Closing Operational Reference

Operational logging across Store s01 through 2026-08-07 15:30:00: 782 POS tickets ($7,388.30), 18 store Z-reports, 112 network sanitation checks, and 126 register reconciliations (2026-08-01 to 2026-08-07).

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning routine logged across `sanitation_checks`, `grinder_calibrations`, and `temperature_readings` prior to opening shift (05:30 `shift_templates`). |
| Z-Report | Final end-of-day register settlement record in `pos_s01_z_reports` and `pos_z_reports` (103 total network rows). |
| Cash Drawer Count | Physical currency tally recorded in `cash_drawer_counts` at register open and close. |
| Register Reconciliation | Daily variance balancing stored in `register_reconciliations` matching drawer counts to POS tenders. |

## Settlement & Verification Metrics

- **Register Settlement Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; flagged when absolute variance exceeds $0.00.
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value`; acceptable operating range is 18.0 to 38.0.
- **Tender Balancing Ratio** = `pos_s01_tenders.amount` ($7,863.55 total across 758 tenders) ÷ `pos_s01_tickets.total_amount` ($7,388.30 across 782 tickets); target is 1.00 excluding non-cash tender tips.
- **Sanitation Routine Compliance** = completed `sanitation_checks` ÷ scheduled routine checks; s01 contributes to the 112 logged sanitation checks between 2026-08-01 and 2026-08-07.

## Checklist & Settlement Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `RECONCILED` | Register drawer matches tender settlement within tolerance in `register_reconciliations`. | Yes |
| `OVER_SHORT` | Register drawer imbalance detected in `cash_drawer_counts`. | No |
| `PASS` | Temperature reading or sanitation routine completed within sanitary limit in `sanitation_checks`. | Yes |
| `FAIL` | Sanitation routine or temperature out of operational spec. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be queried directly from `sanitation_checks`, `grinder_calibrations`, and `register_reconciliations`.
- `pos_s01_z_reports` spans 2026-08-01 through 2026-08-06 (18 records); day 2026-08-07 is pending close-of-business polling.
- `view_food_safety_log_summary_2026_08_07` contains 0 rows due to mid-day timestamp snapshot (2026-08-07 15:30:00).
- Offline tickets in `pos_sync_errors` (2 network records) do not appear in `pos_s01_tickets` until batch resolution.