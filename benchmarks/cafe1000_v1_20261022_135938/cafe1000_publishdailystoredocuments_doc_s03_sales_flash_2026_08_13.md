# Store s03 Daily Sales Flash Reference

Operational flash metrics covering corporate stores, specifically Store 3 (`store_id = 3`), derived from POS tickets, Z-reports, and register reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Revenue reported on the register Z-report (`pos_z_reports`) after discounts and line adjustments. |
| Total Void Count | Sum of voided item events logged in `receipt_voids` or `pos_voids_raw`. |
| Flash Summary | Daily store-level aggregated performance snapshot stored in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Reconciliation | Balancing of register sessions against `cash_drawer_counts` and `card_settlements`. |

## Metrics & Formulas

- **Store 3 ZREL Net Sales** = `SUM(zrel_net_sales)` for `store_id = 3`; benchmark evaluates to exactly `908.07` (stored as `908.0699999999999`).
- **Store 3 Void Count** = `SUM(void_count)` for `store_id = 3`; strictly evaluates to `0`.
- **Network Net Sales Flash** = `SUM(zrel_net_sales)` across `store_id` 1 through 8, yielding `$8,088.46` (Store 1: $1310.31, Store 2: $1295.89, Store 3: $908.07, Store 4: $790.94, Store 5: $824.13, Store 6: $989.91, Store 7: $982.43, Store 8: $986.71).
- **POS Ticket Average (Store s03)** = `Gross Revenue` ($10,061.12) ÷ `Volume` (974 tickets) in `pos_s03_tickets`, yielding an average ticket of `$10.33`.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Final register Z-report release status | Yes |
| `VOID` | Cancelled line or ticket item (`receipt_voids`) | No |
| `REFUND` | Settled return transaction (`refunds`) | No (Deducted) |

## Reporting Caveats

- POS tables partition daily data; Store 3 raw operational rows reside in `pos_s03_tickets` (974 rows), `pos_s03_ticket_items` (2,343 rows), and `pos_s03_tenders` (935 rows).
- Total void counts in the daily flash snapshot are `0` across all 8 reporting stores despite historical system-wide void logs.
- Daily flash views (`view_daily_sales_flash_summary_*`) maintain exactly 8 rows per daily partition, covering stores 1 through 8.
- Register session reconciliation requires joining `register_reconciliations` (234 rows) against `pos_s03_z_reports` (24 rows).