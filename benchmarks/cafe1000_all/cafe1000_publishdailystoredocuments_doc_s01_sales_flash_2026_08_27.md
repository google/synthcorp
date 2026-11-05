# Store s01 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from register tickets stamped with release code `ZREL`, excluding tax. |
| Void Count | Tally of invalidated order lines or tickets recorded in `receipt_voids` prior to payment capture. |
| Sales Flash | Daily provisional sales view (`view_daily_sales_flash_summary_*`) published before overnight GL posting. |
| Z-Report | POS end-of-shift register settlement record stored in `pos_s01_z_reports` (78 rows for Store 1). |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`gross_amount` − `discount_amount`) from `receipts` where `status_code = 'ZREL'`; Store 1 flash evaluates to $1,501.42.
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids`; flash evaluates to 0 for Store 1.
- **Store Flash Net Sales Total** = SUM(`zrel_net_sales`) across stores 1 through 8; evaluates to $10,276.75 (Store 1: $1,501.42, Store 2: $1,950.34, Store 3: $1,272.29, Store 4: $1,083.50, Store 5: $1,071.85, Store 6: $1,037.41, Store 7: $1,282.91, Store 8: $1,077.03).
- **Cash Drawer Discrepancy** = `closing_cash` − `opening_cash` − `cash_tendered` from `cash_drawer_counts` (486 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released revenue transaction | Yes |
| `VOID` | Cancelled item or ticket logged in `receipt_voids` | No |
| `REFUND` | Post-tender customer refund in `refunds` (48 rows, $352.00) | No |

## 4. Reporting Caveats

- Daily flash records for all 8 tracked stores report exactly 0 voids, despite 400 system-wide rows in `receipt_voids` and 362 in `pos_voids_raw`.
- Store s01 historical tickets (`pos_s01_tickets`, 3,360 rows, $39,171.43 gross) accumulate into `fct_receipts`; do not aggregate flash summary across dates without deduplicating daily snapshot views.
- Offline POS transactions in `pos_sync_errors` (11 rows) are excluded from the flash until synced.
- Reconciliation between POS tenders (`pos_s01_tenders`, 3,265 rows, $41,730.39) and `register_reconciliations` (486 rows) completes during night batch processing.