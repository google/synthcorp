# Store s06 Daily Sales Flash Reference

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue derived from reconciled daily POS register close (Z-report). |
| Daily Sales Flash | Preliminary intra-day or end-of-day store revenue extract prior to ledger posting. |
| Void Count | Sum of transaction void events recorded prior to payment authorization. |
| Register Session | Individual POS station shift window tracked in `register_reconciliations` (252 total rows). |

## 2. Metric Formulas and Thresholds

- **Store Flash Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store 6 evaluates to exactly $905.41.
- **Flash Void Count** = SUM(`void_count`) per store; Store 6 flash count is 0.
- **Network Flash Total** = Combined `zrel_net_sales` across stores 1 through 8 equals $8,629.31 (store 1: $1,336.04, store 2: $1,472.42, store 3: $861.34, store 4: $854.52, store 5: $1,115.07, store 6: $905.41, store 7: $1,065.33, store 8: $1,021.18).
- **Z-Report Tolerance** = Discrepancy between cumulative `pos_s06_tickets` gross revenue ($11,235.44 across 1,067 records) and `pos_s06_z_reports` (26 rows); tolerance threshold is 0.00.

## 3. Status Encodings

| Stored Value | Meaning | Counts in Flash Sales |
| --- | --- | --- |
| `ZREL` | Finalized register reconciliation sales total | Yes |
| `VOID` | Cancelled order line or ticket before tender capture | No |
| `REFUND` | Settled transaction reversed via `refunds` table | No |

## 4. Reporting Caveats

- Store 6 flash net sales ($905.41) reflects 0 voids; do not backfill from enterprise-level `pos_voids_raw` (183 rows) or `receipt_voids` (210 rows).
- POS tender collections (`pos_s06_tenders`: 1,032 records totaling $11,912.73) include tax and tips; never use raw tenders for `zrel_net_sales`.
- Table `pos_s06_z_reports` covers 26 records between 2026-08-01 and 2026-08-13; flash snapshots must isolate individual calendar dates.
- Do not mix franchise report sales (`franchise_daily_sales_reports`: 156 rows, $9,068.00 total) into company store flash pipelines.