# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net recognized sales from register tape Z-reports, excluding tax and voids. |
| Daily Sales Flash | Daily preliminary revenue feed aggregated per store in `view_daily_sales_flash_summary_*`. |
| Void Count | Count of voided transactions or items logged in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Day-close balance matching drawer counts to POS totals in `register_reconciliations`. |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*`. Store 3 records 1058.28 (store 1: 1726.55, store 2: 1798.90, store 4: 1153.87, store 5: 1234.55, store 6: 1088.97, store 7: 1400.35, store 8: 998.13).
- **Void Count** = COUNT(`void_id`) from `receipt_voids` (330 rows total across all stores) or `pos_voids_raw` (297 rows); reports 0 across all 8 flash stores.
- **Store Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets` ($18,841.89 across 1,704 tickets = $11.06 average ticket).
- **Tendered Revenue** = SUM(`amount`) from `pos_s03_tenders` ($19,975.84 across 1,640 transactions).

## 3. Status Encodings

| Stored Value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released register net sales line | Yes |
| `VOID` | Cancelled line or ticket prior to tender closure | No |
| `REFUND` | Settled transaction reversed via `refunds` (40 rows, $264.00) | No |

## 4. Reporting Caveats

- Store s03 daily flash reflects 1058.28 in `zrel_net_sales` and 0 in `void_count`; do not overwrite with raw ticket totals before reconciliation.
- `pos_s03_z_reports` contains 42 Z-reports covering the operating window 2026-08-01 through 2026-08-21.
- Flash tables `view_daily_sales_flash_summary_*` track 8 stores; total network footprint in `stores` is 26 stores (including 12 franchise units).
- Raw ticket items for s03 (`pos_s03_ticket_items`) total 4,304 lines and $19,377.70, reflecting gross prices prior to discount and tender reconciliations.