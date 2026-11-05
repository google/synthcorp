# Store s07 Daily Sales Flash Reference

Operational metrics and ZREL net sales rules for store `store_id = 7` and cluster registers.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS transaction status code designating finalized Z-Report eligible net sales. |
| Daily Sales Flash | Preliminary day-close revenue aggregation derived from POS registers before general ledger postings. |
| Total Void Count | Number of voided ticket lines recorded in `pos_voids_raw` or `receipt_voids` prior to tender. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.price` − `pos_discounts_raw.amount`) filtered by status `ZREL`. Store 7 reports 1111.72.
- **Total Void Count** = COUNT(`receipt_voids.void_id`) within the operating window; Store 7 registers report 0 voids.
- **Store Tender Gross** = SUM(`pos_s07_tenders.tender_amount`); totals $21,889.08 across 1788 records.
- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); equals $11.10 across 1855 tickets.

## Status Code Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Register Z-report closed and released transaction. | Yes |
| `VOID` | Ticket or item cancellation in `receipt_voids` (345 network rows). | No |
| `REFUND` | Post-tender reversal in `refunds` (40 network rows, $264.00). | No |

## Reporting Caveats

- Store 7 flash net sales of 1111.72 with 0 voids reflects register transactions prior to GL reconciliation across 44 `pos_s07_z_reports`.
- Peer store comparisons in the flash batch range from 997.65 (store 8) to 1815.30 (store 2); all 8 stores reported 0 voids.
- `pos_s07_ticket_items` contains 4665 records totaling $21,173.55 ($4.54 average), which includes modifier add-ons before discount net calculations.
- Operational window for Store 7 Z-reports spans 2026-08-01 through 2026-08-22 in timezone `America/Los_Angeles`.