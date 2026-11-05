# Store s01 Daily Sales Flash Reference

Operational flash metrics and register reconciliation rules for Store s01 and network stores 1 through 8.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released net sales value posted to daily flash reporting. |
| Daily Sales Flash | Daily summary view (`view_daily_sales_flash_summary_*`) tracking revenue across stores 1–8. |
| Void Count | Sum of pre-settlement voided line items or tickets (`receipt_voids`, `pos_voids_raw`). |
| Register Reconciliation | Daily settlement matching `cash_drawer_counts` against `pos_z_reports`. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`. Store 1 posts 1514.03.
- **Void Count** = SUM(`void_count`) per `store_id`; Store 1 reports 0 voids in the daily flash.
- **Network Flash Total** = SUM(`zrel_net_sales`) across stores 1 through 8, totaling 9263.44.
- **Reconciliation Variance** = SUM(`card_settlements`) + SUM(`cash_drawer_counts`) − SUM(`pos_z_reports`).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Final released revenue ticket | Yes |
| `VOID` | Voided transaction item (`receipt_voids`) | No |
| `REFUND` | Settled return transaction (`refunds`) | No |

## 4. Reporting Caveats

- Store 1 flash posts `zrel_net_sales` = 1514.03 and `void_count` = 0; network stores 1–8 all report `void_count` = 0 in this flash snapshot.
- Daily flash views (`view_daily_sales_flash_summary_YYYY_MM_DD`) contain exactly 8 rows per operational day.
- Table `pos_s01_tickets` logs 2,989 transactions ($33,944.89 gross) across 69 `pos_s01_z_reports` spanning 2026-08-01 through 2026-08-23.
- Global void records total 358 in `receipt_voids` and 321 in `pos_voids_raw`, which must be excluded from ZREL revenue totals.