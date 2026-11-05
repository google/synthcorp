# Store s08 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Operational summary view across stores 1 to 8 (`view_daily_sales_flash_summary_2026_08_20`). |
| ZREL Net Sales | Net sales extracted from daily register Z-reports (`pos_z_reports`, `pos_s08_z_reports`). |
| Void Count | Sum of invalidated transactions logged via `receipt_voids` or `pos_voids_raw`. |
| Register Reconciliation | Session-level cash and tender audit recorded in `register_reconciliations`. |

## 2. Metrics

- **ZREL Net Sales** = SUM(`zrel_net_sales`) by `store_id`. Store 8 posted $1,316.82; 8-store network total is $11,112.92 (Store 1: $2,150.81, Store 2: $1,897.86, Store 3: $1,160.67, Store 4: $1,182.83, Store 5: $1,299.07, Store 6: $929.11, Store 7: $1,175.75, Store 8: $1,316.82).
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids`. Stored flash value is 0 across all 8 reporting stores.
- **Store 8 Average Ticket** = Gross revenue ÷ ticket count from `pos_s08_tickets` ($18,288.42 ÷ 1,719 tickets = $10.64).

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Net revenue reported on register Z-close summary | Yes |
| `VOID` | Cancelled receipt line or voided transaction | No |
| `CLOSED` | Register session closed and balanced in `register_sessions` | Yes |
| `RECON` | Balanced reconciliation entry in `register_reconciliations` | Yes |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 38 historical rows covering 2026-08-01 through 2026-08-19; 2026-08-20 flash figures query `view_daily_sales_flash_summary_2026_08_20`.
- Store 8 ticket volume in `pos_s08_tickets` is 1,719 ($18,288.42), while tender settlements in `pos_s08_tenders` total 1,662 rows ($19,496.24) including tip and tax lines.
- Across the enterprise, table `receipt_voids` contains 302 rows and `pos_voids_raw` contains 268 rows, but daily flash snapshots for stores 1–8 reflect 0 voids.
- Total system register reconciliations stand at 360 rows spanning 2026-08-01 to 2026-08-20.