# Store s08 Shift Handover Reference Note

Operational snapshot at 2026-08-25 15:30:00 covering register sessions, midday staffing, and cash reconciliations for store `s08`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational span on a physical terminal in `registers` tracked via `register_sessions`. |
| Midday Handover | Transition between morning shift (`05:30`) and afternoon shift template (`13:00`). |
| Z-Report | Final end-of-day register closure record in `pos_s08_z_reports` / `pos_z_reports`. |
| Drawer Reconcile | Physical count balance match recorded in `cash_drawer_counts` and `register_reconciliations`. |

## 2. Bespoke Metric Formulas

- **Session Gross Revenue** = SUM(`pos_s08_tickets.gross_amount`); store `s08` historical gross is $23,923.92 across 2,132 tickets (average $11.22).
- **Session Tender Total** = SUM(`pos_s08_tenders.amount`); cumulative `s08` tender collection is $25,498.98 across 2,058 tenders (average $12.39).
- **Line Item Density** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); cumulative store baseline is 5,450 items over 2,132 tickets (2.56 items/ticket, $24,635.50 total).
- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; flagged when absolute variance > $0.00.

## 3. Status Encodings

| Stored value | Meaning | Included in handover balance |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders. | No |
| `CLOSED` | Shift ended; awaiting manager drawer count verification. | Yes |
| `RECONCILED` | Reconciled session matching `register_reconciliations`. | Yes |
| `ZREL` | Released member loyalty state or batch-released terminal transaction. | Yes |

## 4. Reporting Caveats

- Store `s08` closed-day telemetry tracks 48 Z-reports spanning 2026-08-01 through 2026-08-24; 2026-08-25 sessions remain open as of 15:30:00.
- `shift_templates` enforce opening at 05:30 and shift changeover at 13:00; time clock punches must be paired in `sched_time_clock`.
- Tender totals exceed ticket net due to split payments and card tips captured under `pos_s08_tenders`.
- System sync errors (`pos_sync_errors`: 11 rows network-wide) require manual ticket-to-tender cross-checks before drawer drops.