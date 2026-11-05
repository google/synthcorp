# Store s04 Shift Handover Reference

Operational state for Store s04 through 2026-08-14 15:30:00 across register sessions, POS reconciliation, and staffing coverage.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal operational period tracked in `register_sessions` and balanced via `cash_drawer_counts`. |
| Z-Report | Final daily register closing settlement stored in `pos_s04_z_reports` (26 closed cycles through 2026-08-13). |
| Midday Handover | Staffing transition window occurring at 13:00 per `shift_templates` (opening template 05:30–13:00). |
| Tender Reconciliation | Alignment of `pos_s04_tenders` payments against net sales in `pos_s04_tickets`. |

## 2. Metric Formulas and Thresholds

- **Ticket Average** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 baseline is $10.44 across 1,114 tickets totaling $11,626.75.
- **Item Intensity** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Benchmark is 2.41 items/ticket (2,684 items totaling $11,967.25).
- **Tender Variance** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.total_amount`). Total s04 settled tenders equal $12,277.93 across 1,059 records.
- **Labor Schedule Adherence** = COUNT(`sched_time_clock.punch_id`) ÷ COUNT(`sched_shifts.shift_id`). Monitored at handover against scheduled 13:00 relief punches.

## 3. Status Encodings

| Stored value | Meaning | Included in Shift Recon |
| --- | --- | --- |
| `OPEN` | Active register session accepting orders on POS terminal. | No |
| `CLOSED` | Completed register shift with submitted `cash_drawer_counts`. | Yes |
| `RECONCILED` | Balanced against tender totals and posted to `pos_s04_z_reports`. | Yes |
| `VARIANCE_PENDING` | Cash drawer discrepancy exceeds threshold; requires manager review. | Yes |

## 4. Reporting Caveats

- Shift handover at 13:00 reflects open session state; `pos_s04_z_reports` (26 rows) cover completed dates 2026-08-01 through 2026-08-13 only.
- Receipts and tenders for 2026-08-14 remain in active session tables and do not post to `pos_export_batches` until evening close.
- Store s04 tender gross ($12,277.93) includes tip pools and processing adjustments not reflected in line-item sales ($11,967.25).
- Midday break records must match `sched_breaks` to validate coverage before opening staff depart at 13:00.