# Store s08 Daily Sales Flash & ZREL Reconciliations

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled daily net sales revenue released from register sessions. |
| Flash Summary | Daily store aggregation from `view_daily_sales_flash_summary_2026_08_01`. |
| Void Count | Total voided transactions logged during POS operating sessions. |
| Register Reconciliation | Daily end-of-session ledger entry balancing counted cash against receipts. |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) per `store_id`; Store 8 posted $772.03, and network total across stores 1–8 is $7,238.93 on 2026-08-01.
- **Total Void Count** = COUNT(`receipt_voids.id`) mapped to store sessions; flash summary displays 0 for stores 1 through 8.
- **Gross Receipt Volume** = SUM(`receipts.total_amount`), reading $7,389.32 across 793 receipt records with an average ticket of $9.32.
- **Card Settlement Total** = SUM(`card_settlements.amount`), totaling $161.71 across 8 settlement batches.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register sales release status | Yes |
| `VOID` | Cancelled transaction in `receipt_voids` | No |

## 4. Reporting Caveats

- The flash summary covers only 8 operating stores (`store_id` 1–8) out of 20 total records in `stores`.
- Reported `void_count` is 0 across all 8 stores in the flash view, though 16 rows exist in `receipt_voids`.
- Gross `receipts` revenue ($7,389.32 across 793 rows) exceeds flash ZREL net sales ($7,238.93) by $150.39 due to tax and unclosed drawer variances.
- Register operations reflect 18 rows in `register_sessions` and `register_reconciliations`, which collapse into 8 store summary rows.