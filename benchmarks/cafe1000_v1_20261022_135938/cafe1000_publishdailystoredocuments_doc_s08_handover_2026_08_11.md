# Store s08 Midday Shift Handover Reference

Operational summary for store s08 as of 2026-08-11 15:30:00, tracking register sessions, tender reconciliation, and staffing coverage.

## Terminology

| Term | Definition |
| --- | --- |
| Register session | Operational terminal session stored in `register_sessions` (198 total rows across network). |
| Midday handover | Operational transition between morning (05:30 template) and afternoon (13:00 template) staffing windows. |
| Z-Report | POS end-of-day summary recorded in `pos_s08_z_reports` (20 rows through 2026-08-10). |
| Cash reconciliation | Terminal drawer balancing captured in `cash_drawer_counts` and `register_reconciliations`. |

## Metrics

- **Average ticket amount** = SUM(`pos_s08_tickets.gross_revenue`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 baseline is $9.79 across 878 tickets ($8,591.49 total).
- **Items per ticket** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 baseline is 2.30 items (2,023 items totaling $8,859.10).
- **Tender settlement sum** = SUM(`pos_s08_tenders.amount`). Store s08 settled volume is $9,180.97 across 850 tender records.
- **Cash variance** = SUM(`counted_cash`) − SUM(`expected_cash`) from `int_cash_variances`. System network total is -$20.00 across 54 rows; tolerance is $0.00.

## Status Encodings

| Stored value | Meaning | Counts in Handover |
| --- | --- | --- |
| `OPEN` | Active register session processing midday transactions in `register_sessions`. | Yes |
| `CLOSED` | Completed terminal session awaiting physical count. | No |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations`. | Yes |
| `VOID` | Cancelled line or ticket in `pos_voids_raw` (146 rows) or `receipt_voids` (166 rows). | No |

## Reporting Caveats

- Terminal logs in `pos_s08_z_reports` end on 2026-08-10; current midday operations for 2026-08-11 reside strictly in active `register_sessions`.
- Tender records (850 rows, $9,180.97) exceed raw ticket net revenue ($8,591.49) due to split tenders and modifier charges.
- Handover shifts follow `shift_templates` spanning 05:30 through 13:00; time clock adherence evaluates against `sched_time_clock`.
- Drawer balances must reconcile tip deductions recorded in `tip_pools` (88 records system-wide, $13,986.27) prior to final session close.