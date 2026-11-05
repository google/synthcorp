# Store s05 Shift Handover Reference

Operational state as of 2026-08-05 15:30:00 across register sessions, POS terminals, and midday staffing.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift changeover between morning (start 05:30) and afternoon (start 13:00) templates. |
| Z-Report | POS terminal closing summary stored in `pos_s05_z_reports` (8 total historical runs). |
| Cash Reconcile | Balance comparison matching `cash_drawer_counts` against `register_reconciliations`. |
| Tender Record | Tender authorization row logged in `pos_s05_tenders` across cash and card lines. |

## 2. Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; store s05 benchmark is $9.18 across 341 recorded tickets ($3,130.87 gross).
- **Average Item Price** = SUM(`line_total`) ÷ COUNT(`ticket_item_id`) from `pos_s05_ticket_items`; store s05 benchmark is $4.23 across 762 items ($3,224.00 gross).
- **Average Tender Amount** = SUM(`tender_amount`) ÷ COUNT(`tender_id`) from `pos_s05_tenders`; store s05 benchmark is $10.16 across 327 rows ($3,321.80 gross).
- **Break Adherence Rate** = COUNT(`break_id`) from `break_records` ÷ COUNT(`punch_id`) from `time_punches`; baseline is 1.0 (294 breaks across 294 punches).

## 3. Register and Session Encodings

| Stored value | Meaning | Included in Shift Settlement |
| --- | --- | --- |
| `OPEN` | Active terminal session in `register_sessions`; drawer uncounted. | No |
| `CLOSED` | Shift ended; session locked awaiting cash drawer recount. | Yes |
| `RECONCILED` | Balanced session finalized in `register_reconciliations` (90 rows). | Yes |
| `ERROR` | Unresolved data discrepancy logged in `pos_sync_errors` (2 rows). | No |

## 4. Reporting Caveats

- Completed `pos_s05_z_reports` span 2026-08-01 through 2026-08-04; the midday shift for 2026-08-05 remains open as of 15:30:00.
- `pos_s05_tenders` row count (327) does not equal `pos_s05_tickets` row count (341) due to split payments and open tickets.
- Hardware work orders are tracked in `maintenance_work_orders` (1 system record total); confirm location before logging duplicate register faults.
- All store timestamps operate under `America/Los_Angeles`; morning shift templates open at 05:30 and midday transitions occur at 13:00.