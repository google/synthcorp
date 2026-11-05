# Store s05 Shift Handover Reference

Operational state for Store s05 as of 2026-08-15 15:30:00 (`America/Los_Angeles`). Midday handover covers register sessions, shift templates (05:30 to 13:00), and terminal status.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational period in `register_sessions` tied to a drawer count and terminal config. |
| Z-Report | Shift close summary in `pos_s05_z_reports`; 28 reports logged through 2026-08-14. |
| Drawer Count | Cash audit record in `cash_drawer_counts` paired to `register_reconciliations`. |
| Midday Handover | Daily custody transfer between morning (05:30) and afternoon shifts at 13:00–15:30. |

## 2. Metrics & Thresholds

- **Average Ticket Amount** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`). Store s05 baseline is $10.53 (1,167 tickets, $12,283.82 total across 2,828 items).
- **Tender per Ticket Ratio** = SUM(`tender_amount`) ÷ COUNT(`tender_id`). Store s05 ran at $11.52 (1,125 tenders totaling $12,954.38).
- **Cash Variance Tolerance** = `actual_amount` − `expected_amount` from `int_cash_variances`. Threshold is $0.00; network variance totaled -$15.00 across 126 records ($-0.12 average).
- **Shift Coverage Efficiency** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`). System target is 1.00 (905 scheduled shifts, 905 punches).

## 3. Session & Register Encodings

| Stored value | Meaning | Included in Shift Close |
| --- | --- | --- |
| `OPEN` | Active midday drawer; transactions accumulating. | No |
| `CLOSED` | Cash tray counted; pending manager sign-off. | Yes |
| `RECONCILED` | Reconciled against `pos_z_reports` and tender logs. | Yes |
| `SYNC_ERROR` | Terminal communication fault; recorded in `pos_sync_errors`. | No |

## 4. Reporting Caveats

- Midday transactions occurring after 13:00 on 2026-08-15 remain in open register sessions until evening closing counts are logged.
- Network-wide, 7 sync error records (`pos_sync_errors`) require tender re-verification before drawer balancing.
- Store s05 sales history consists of 1,167 tickets ($12,283.82) through 2026-08-14; 2026-08-15 midday figures require raw ticket rollup.
- Register session counts must match drawer reconciliations 1:1; 270 register sessions and 270 drawer counts exist system-wide.