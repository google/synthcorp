# Store s02 Daily Sales Flash Reference

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue released from POS batches after excluding sales tax and voids. |
| Daily Sales Flash | Same-day preliminary performance snapshot covering store locations 1 through 8. |
| Register Void | Line or ticket transaction annulled before tender finalization; tracked in `receipt_voids`. |
| Z-Report | Final end-of-day register balancing batch stored in `pos_s02_z_reports`. |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) across active stores; Store s02 (store_id = 2) posted $1,815.30 against network total $10,709.43.
- **Void Count** = COUNT(`receipt_void_id`) from `receipt_voids` / `pos_voids_raw`; threshold is 0 for flash approval, Store s02 recorded 0.
- **Average Ticket (Store s02)** = SUM(`gross_amount`) ÷ COUNT(`pos_s02_tickets`); baseline is $11.17 across 2,803 tickets.
- **Tender Variance** = ABS(SUM(`pos_s02_tenders`) − SUM(`pos_s02_tickets`)); Store s02 variance baseline is $1,935.72 ($33,235.52 tender vs $31,299.80 ticket gross).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released net sales from completed POS sessions. | Yes |
| `VOID` | Voided register receipt entry (`receipt_voids`). | No |
| `REFUND` | Settled return transaction (`refunds`, 40 records, $264.00). | No |

## 4. Reporting Caveats

- Store s02 top-ranked daily flash net sales at $1,815.30 with 0 voids, while Store 8 posted the lowest flash sales at $997.65.
- Historical Z-reports in `pos_s02_z_reports` cover 66 batches between 2026-08-01 and 2026-08-22; flash intraday records bypass unclosed Z-batches.
- Tender row count (2,706 in `pos_s02_tenders`) differs from ticket count (2,803 in `pos_s02_tickets`) due to split payments and multi-tender lines.
- Network-wide flash aggregate for stores 1–8 reflects exactly 0 voids across all 8 reporting units.