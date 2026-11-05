# Store s07 Shift Handover Reference

Operational data as of 2026-08-28 15:30:00 for store s07: 2,284 POS tickets ($26,630.70 gross), 6,016 ticket items ($27,405.95), 2,202 tenders ($28,297.41), and 54 Z-reports (2026-08-01 to 2026-08-27).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating lifecycle in `register_sessions` (510 records network-wide). |
| Drawer Count | Cash drawer audit logged in `cash_drawer_counts` paired with `register_reconciliations` (504 records). |
| Shift Coverage | Scheduled employee allocation in `shift_assignments` (1,682 rows) across templates spanning 05:30 to 13:00. |
| Midday Handover | Operational state snapshot evaluated at simulation timestamp 2026-08-28 15:30:00. |

## 2. Metrics and Formulas

- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Evaluates to $11.66 across 2,284 tickets.
- **Average Item Price** = SUM(`pos_s07_ticket_items.gross_amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`). Evaluates to $4.56 across 6,016 lines.
- **Average Tender Amount** = SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.tender_id`). Evaluates to $12.85 across 2,202 tenders.
- **Drawer Balancing Ratio** = COUNT(`register_reconciliations`) ÷ COUNT(`cash_drawer_counts`). Evaluates to 1.0 (504 ÷ 504).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `CLOSED` | Terminal shift concluded; exported in `pos_s07_z_reports` (54 reports). | Yes |
| `OPEN` | Active register session in `register_sessions`; awaiting end-of-day reconciliation. | No |
| `ZREL` | Zero-revenue promotional or reward redemption recorded in member audit logs. | No |
| `VOID` | Cancelled receipt line; tracked in `receipt_voids` (414 network records). | No |

## 4. Reporting Caveats

- Store s07 has 54 Z-reports dated 2026-08-01 through 2026-08-27; active midday register sessions on 2026-08-28 remain open until close.
- Total tender gross ($28,297.41) exceeds ticket revenue ($26,630.70) due to tips and split payments across 2,202 tender records.
- Shift template scheduling covers opening and midday windows (05:30 earliest start, 13:00 latest start); closing punches post after 15:30:00.
- Intra-day cash drawer variances cannot be isolated in `pos_s07_z_reports` until terminal reconciliation rows are generated at shift close.