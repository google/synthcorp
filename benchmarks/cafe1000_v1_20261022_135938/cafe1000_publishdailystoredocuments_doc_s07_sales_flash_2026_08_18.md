# Store s07 Daily Sales Flash Reference

Store s07 (store_id: 7) daily flash metrics record $825.50 ZREL net sales and 0 voids, within an 8-store network flash totaling $9,087.56 across `view_daily_sales_flash_summary_2026_08_18`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | POS Z-report released net sales extracted per register session after daily drawer closeout. |
| Daily Sales Flash | Rapid intraday snapshot derived from store POS extracts into `view_daily_sales_flash_summary_*`. |
| Ticket Void | Line or ticket cancellation recorded in `receipt_voids` (270 total) or `pos_voids_raw` (238 total). |
| Register Reconciliation | Daily register settlement recorded in `register_reconciliations` (324 total records). |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`pos_z_reports.net_sales`) for closed sessions; Store 7 flash threshold is $825.50 (network range: $825.50 to $1,707.57).
- **Flash Void Count** = COUNT(`receipt_voids.receipt_id`) associated with the flash business date; Store 7 reports 0.
- **Tender-to-Ticket Ratio** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.amount`); Store 7 aggregates $16,134.02 across 1,380 tenders against $15,159.32 across 1,430 tickets (average ticket $10.60).
- **Line Item Yield** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); Store 7 aggregates $15,590.40 across 3,457 line items ($4.51 average).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Z-Report released sales finalized at register session end. | Yes |
| `VOID` | Transaction voided prior to settlement in `receipt_voids`. | No |
| `RECON` | Balanced drawer count in `register_reconciliations`. | No |

## 4. Reporting Caveats

- Store 7 has the lowest daily flash sales ($825.50) of all 8 stores, while Store 2 is highest ($1,707.57); void counts are 0 across all 8 reporting locations.
- `pos_s07_z_reports` contains 34 session records covering 2026-08-01 through 2026-08-17 (averaging two register sessions per day for its POS configuration).
- Register reconciliations (`register_reconciliations`, 324 rows) extend through 2026-08-18, whereas POS raw batches (`pos_s07_tickets`) finalize through 2026-08-17.
- Modifiers from `pos_modifiers_raw` ($17,155.15) and discounts from `pos_discounts_raw` ($4,124.37) apply before ZREL net calculation.