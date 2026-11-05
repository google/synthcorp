# Store s08 Shift Handover Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` interval closed during shift change for cash drawer count. |
| Shift Template | Scheduled staffing coverage block starting between `05:30` and `13:00` local time. |
| Z-Report | Final daily register closure report recorded in `pos_s08_z_reports`. |
| Tip Pool | Consolidated shift gratuity balance recorded in `tip_pools` for team distribution. |

## 2. Metrics & Formulas

- **Register Cash Variance** = `counted_amount` − `expected_amount` from `register_reconciliations`; network variance averages $-0.26 across 72 audit rows.
- **Store Ticket Average** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; store s08 benchmark is $9.89 across 972 tickets ($9,614.75 total).
- **Item Attach Rate** = COUNT(`ticket_item_id`) ÷ COUNT(`ticket_id`) using `pos_s08_ticket_items` and `pos_s08_tickets`; store s08 ratio is 2.32 (2,255 items / 972 tickets).
- **Tender Realization** = SUM(`amount`) from `pos_s08_tenders` ÷ SUM(`total_amount`) from `pos_s08_tickets`; store s08 captures $10,278.82 across 941 tenders.

## 3. Register & Shift Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session currently processing customer receipts. | Yes |
| `CLOSED` | Completed register session finalized with cash reconciliation. | Yes |
| `ZREL` | Reconciled register batch released to accounting Z-report. | Yes |
| `VOID` | Cancelled ticket entry recorded in `receipt_voids`. | No |

## 4. Reporting Caveats

- Store s08 operates in `America/Los_Angeles`; morning shifts start at 05:30 and midday handovers cut off at 13:00.
- POS sync failures log to `pos_sync_errors` (5 network records); unsynced terminal tickets must not be counted in manual drawer counts.
- `pos_s08_z_reports` tracks 22 cumulative daily closures through 2026-08-11; midday handover relies on interim drawer tallies prior to Z-generation.
- Staff coverage records in `time_punches` must pair 1:1 with `shift_assignments` (726 total records across the network window).