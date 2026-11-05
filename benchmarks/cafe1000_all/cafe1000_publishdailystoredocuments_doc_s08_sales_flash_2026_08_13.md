# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Daily released net sales revenue (`zrel_net_sales`) post Z-report settlement. |
| Void Count | Sum of transaction or line-item cancellations (`void_count`) in the flash window. |
| Z-Report | POS terminal closing record (`pos_z_reports`, `pos_s08_z_reports`) verifying drawer balance. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) per store. Store 8 reports $986.71; network flash peers are Store 1 ($1,310.31), Store 2 ($1,295.89), Store 3 ($908.07), Store 4 ($790.94), Store 5 ($824.13), Store 6 ($989.91), and Store 7 ($982.43).
- **Daily Void Total** = SUM(`void_count`) from flash summary views; currently 0 across all stores 1 through 8.
- **Store 8 Average Ticket** = `pos_s08_tickets` gross amount ($10,708.88) ÷ volume (1,060 tickets) = $10.10.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register sales cleared by end-of-day Z-report | Yes |
| `VOID` | Cancelled transaction line recorded in `receipt_voids` | No |
| `REFUND` | Customer reversal logged in `refunds` (24 rows, $104.00 gross) | No |

## Reporting Caveats

- Flash reporting covers corporate stores 1 through 8 (`store_id` 1–8); the remaining 12 locations in `stores` are franchise units tracked via `franchise_daily_sales_reports`.
- Store 8 POS logs 1,060 tickets ($10,708.88) and 1,025 tenders ($11,443.02) across 24 `pos_s08_z_reports` rows.
- Flash `void_count` is 0 across stores 1–8 despite 195 historical entries in `receipt_voids` and 169 in `pos_voids_raw`.
- POS export reconciliation runs across 201 total `pos_z_reports` and 234 `register_reconciliations` entries.