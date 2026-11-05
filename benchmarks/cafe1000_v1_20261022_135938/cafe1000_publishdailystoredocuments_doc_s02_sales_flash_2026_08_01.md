# Store s02 Daily Sales Flash Reference

Operational state as of 2026-08-01 15:30:00 across 20 store locations.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled net revenue reported in `view_daily_sales_flash_summary_2026_08_01`, excluding sales tax and voids. |
| Void Count | Sum of invalidated transactions captured in flash reporting for the operating cycle. |
| Flash Reconciliation | Session audit matching `register_reconciliations` (18 rows) and `cash_drawer_counts` against register totals. |
| Daily Sales Flash | Fast-close reporting layer sourced from `daily_sales_summary` (8 active store rows). |

## 2. Metric Formulas and Thresholds

- **Store ZREL Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`. Store 2 evaluates to $1,030.94 (network total across 8 stores is $7,238.93).
- **Store Flash Void Count** = SUM(`void_count`) from `view_daily_sales_flash_summary_2026_08_01`. Evaluates to 0 for store 2 (all 8 reporting stores show 0).
- **Average Receipt Ticket** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.id`). Network baseline is $9.32 across 793 receipts ($7,389.32 gross revenue).
- **Register Payment Capture** = SUM(`receipt_payments.amount`) across 761 payment transactions, totaling $7,854.30.

## 3. Status Code and Category Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Reconciled release status for realized POS sales transactions. | Yes |
| `receipt_voids` | Cancelled line or order records (16 total rows in database). | No |
| `America/Los_Angeles` | POS timezone setting across all 20 configured `stores`. | N/A |

## 4. Reporting Caveats

- Store 2 flash shows 0 voids in `view_daily_sales_flash_summary_2026_08_01` despite 16 raw rows existing in `receipt_voids`.
- Exactly 8 of 20 total stores have reported into `daily_sales_summary` for date 2026-08-01.
- Total payments ($7,854.30 across 761 records) exceed total receipt amounts ($7,389.32 across 793 records) due to tips and card authorizations.
- Card processor settlements show 8 batches totaling $161.71 across 64 transactions for the reporting window.