# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from completed, settled POS tickets excluding voided transactions. |
| Void Count | Count of voided transactions logged in `receipt_voids` or `pos_voids_raw`. |
| Sales Flash | Daily store summary materialized in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Z-Report | POS end-of-day register balancing record stored in `pos_z_reports` and store tables. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`gross_amount` - `discount_amount`) for settled lines; Store s06 reports 929.11 (lowest among the 8 flash stores: s01 at 2150.81, s02 at 1897.86, s03 at 1160.67, s04 at 1182.83, s05 at 1299.07, s07 at 1175.75, s08 at 1316.82).
- **Void Count** = COUNT(`void_id`) from `receipt_voids`; flash records 0 across all 8 stores in the daily flash snapshot.
- **POS Tender Balancing** = SUM(`pos_s06_tenders.amount`) ($18,861.10) minus SUM(`pos_s06_tickets.gross_amount`) ($17,736.92); difference represents tax and non-ticket payment variance across 38 Z-reports.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released revenue transaction settled via register | Yes |
| `VOID` | Aborted ticket or voided receipt line | No |
| `REFUND` | Post-tender reversal (40 records total, $264.00) | No |

## Reporting Caveats

- `view_daily_sales_flash_summary_*` tables track exactly 8 store locations per reporting date from 2026-08-01 through 2026-08-20.
- POS extract `pos_s06_tickets` contains 1,625 records ($17,736.92 gross), 4,038 ticket items ($18,268.20), and 1,570 tender records ($18,861.10).
- Enterprise void logs record 302 receipts in `receipt_voids` and 268 raw voids in `pos_voids_raw`.
- Store s06 operating history spans 38 Z-reports in `pos_s06_z_reports` from 2026-08-01 to 2026-08-19.