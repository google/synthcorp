# Store s03 Shift Handover Reference Note

Operational window: 2026-08-01 to 2026-08-22 15:30:00 (America/Los_Angeles). Store s03 totals: 1,704 POS tickets, 4,304 ticket items, 1,640 tenders, and 42 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous drawer activation tracked in `register_sessions` (402 rows across 24 `registers`). |
| Z-Report | Final end-of-day register closure record in `pos_s03_z_reports` (42 generated). |
| Drawer Reconciliation | Variance check in `register_reconciliations` matching `cash_drawer_counts` (396 rows network-wide). |
| Shift Coverage | Scheduled employee allocation logged in `shift_assignments` (1,349 rows, templates 05:30–13:00). |

## Metric Formulas & Thresholds

- **Ticket Gross Value** = SUM(`amount`) from `pos_s03_tickets`; store gross is $18,841.89 across 1,704 tickets (average ticket $11.06).
- **Tender Capture Value** = SUM(`amount`) from `pos_s03_tenders`; store gross is $19,975.84 across 1,640 tenders (average tender $12.18).
- **Item Average Ticket** = SUM(`price` * `quantity`) ÷ COUNT(*) from `pos_s03_ticket_items`; store s03 sits at $4.50 ($19,377.70 total).
- **Cash Variance Flag** = Stored in `int_cash_variances`; alert if net drawer difference != $0.00 (system-wide variance total is -$18.00 across 252 rows).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `Z-Report Closed` | Reconciled register shift via `pos_s03_z_reports` (42 rows). | Yes |
| `Unreconciled Session` | Active session in `register_sessions` exceeding `register_reconciliations` (6 unclosed). | No |
| `Complete Punch` | Shift logged in `time_punches` with matching `break_records` (1,349 rows). | Yes |
| `Active Register` | Operational device assigned in `registers` (24 store units total). | Yes |

## Reporting Caveats

- `pos_s03_z_reports` cover through 2026-08-21; sessions open on 2026-08-22 midday lack completed Z-reports at 15:30:00.
- Drawer count records in `cash_drawer_counts` (396) lag total register sessions (402) by exactly 6 unclosed sessions.
- Shift assignments (1,349) strictly pair 1:1 with `time_punches` (1,349) and `break_records` (1,349); missing punches indicate incomplete scheduling imports.
- Tender gross ($19,975.84) exceeds ticket gross ($18,841.89) due to multi-tender splits and unbatched terminal tenders.