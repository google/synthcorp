# Store s01 Daily Sales Flash Reference

Operational reporting guidelines for Store 1 (`store_id = 1`) daily revenue flash metrics, POS settlement, and register reconciliation.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register daily net sales released via POS Z-report summary. |
| Void Count | Total canceled or voided transaction lines during daily trading. |
| Daily Sales Flash | 8-store daily summary table (`view_daily_sales_flash_summary_*`). |
| Register Reconciliation | Day-end register balancing record in `register_reconciliations`. |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s01_ticket_items.amount`) minus item-level discounts; Store 1 daily flash records $1,342.35 (fleet total across 8 stores: $8,911.82).
- **Daily Void Count** = COUNT(`receipt_voids.void_id`) matching store and date; Store 1 flash records 0 voids against an alert threshold of > 0.
- **Tender Balancing Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.amount`); Store 1 total tender amount is $21,849.27 across 1,877 records against $20,449.93 ticket gross.

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | POS Z-report released net sales total | Yes |
| `COMP` | Complimentary promotional transaction line | No |
| `VOID` | Cancelled line recorded in `pos_voids_raw` | No |
| `REFUND` | Settled return recorded in `refunds` (32 total rows) | Deducted |

## 4. Reporting Caveats

- Store 1 flash net sales of $1,342.35 leads the 8-store daily cohort (Store 2: $1,256.91; Store 3: $913.71; Store 4: $1,046.34; Store 5: $1,073.57; Store 6: $997.60; Store 7: $1,119.40; Store 8: $1,061.94).
- `pos_s01_z_reports` contains 45 reports covering 2026-08-01 through 2026-08-15; flash views extend through 2026-08-16.
- Raw staging logs 213 void records in `pos_voids_raw`, while core processing logs 240 in `receipt_voids`.
- Drawer settlements across all locations total 288 rows in `cash_drawer_counts` and 288 in `register_reconciliations`.