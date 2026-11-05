# Store s05 Shift Handover Reference Note

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Transition point at 13:00 following the opening shift template (05:30–13:00). |
| POS Z-Report | Final register closing report stored in `pos_s05_z_reports` (22 total runs through 2026-08-11). |
| Cash Reconciliation | Balance check recorded across `cash_drawer_counts` and `register_reconciliations` (216 system rows). |
| Grinder Calibration | Espresso calibration logged in `grinder_calibrations` (operational setting bounds 16.0–38.0). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value**: SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; store baseline is $10.21 over 918 closed tickets ($9,370.35 gross).
- **Line Item Yield**: COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s05_ticket_items` and `pos_s05_tickets`; store benchmark is 2.37 items/ticket (2,176 items totaling $9,637.50).
- **Cash Variance Allowance**: Evaluated as `actual_cash` − `expected_cash` in `int_cash_variances`; network tolerance threshold is ±$0.50 (historical average $-0.26 across 72 records).
- **Grinder Setting Range**: Operational window strictly requires `setting_value` between 16.0 and 38.0 in `grinder_calibrations`.

## 3. Status Code & Session Encodings

| Stored value | Meaning | Included in Shift Audit |
| --- | --- | --- |
| `OPEN` | Active register session during operating window. | No (pending midday close) |
| `CLOSED` | Completed register session balanced in `register_reconciliations`. | Yes |
| `RECONCILED` | Verified drawer tender against `pos_s05_tenders` (887 records, $9,908.59). | Yes |
| `SYNC_ERROR` | Offline terminal buffer failure (`pos_sync_errors`, 5 network events). | No (quarantined) |

## 4. Reporting Caveats

- At simulation timestamp 2026-08-12 15:30:00, midday shift reports contain partial intraday metrics; formal `pos_s05_z_reports` only exist through 2026-08-11 (22 records).
- Tender settlements in `pos_s05_tenders` ($9,908.59) exceed item gross sales ($9,637.50) due to tips and modifier add-ons.
- Scheduled shifts in `stg_sched_shifts` operate on 05:30 and 13:00 templates; do not merge punches crossing the 13:00 boundary into single shifts.
- Midday sanitation audits require checking `sanitation_checks` (192 system logs, 2026-08-01 to 2026-08-12) for temperature compliance before second-shift handover.