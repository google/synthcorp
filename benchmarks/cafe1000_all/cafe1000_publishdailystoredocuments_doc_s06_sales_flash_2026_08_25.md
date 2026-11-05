# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue derived from POS Z-reports (`zrel_net_sales`), excluding tax, item voids, and post-tender refunds. |
| Void Count | Total transaction/item cancellations prior to payment finalization (`void_count`), sourced from `receipt_voids`. |
| Sales Flash | Daily automated preliminary store aggregation table (`view_daily_sales_flash_summary_*`) tracking stores 1 through 8. |
| Store s06 | Operational store entity `store_id = 6`, corresponding to register table `pos_s06_tickets`. |

## Metric Formulas and Thresholds

- **Store ZREL Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store 6 posts 1117.64 in the flash.
- **Store Void Count** = SUM(`void_count`) from register void logs; all 8 reporting stores post 0.
- **Combined Flash Net Revenue** = SUM(`zrel_net_sales`) across `store_id` IN (1, 2, 3, 4, 5, 6, 7, 8), totaling $10,080.61.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register Z-report net sales line item in flash extracts | Yes |
| `VOID` | Pre-tender cancellation recorded in `receipt_voids` (372 total rows) | No |
| `REFUND` | Post-tender reversal stored in `refunds` (48 total rows) | No |

## Reporting Caveats

- Store 6 flash reports $1,117.64 net sales and 0 voids, representing a single reporting day; its full operational window in `pos_s06_tickets` contains 2,012 records across 48 Z-reports (`pos_s06_z_reports`).
- Daily flash views (`view_daily_sales_flash_summary_*`) publish exactly 8 store rows (`store_id` 1 through 8) despite `stores` containing 26 total locations.
- Cash drawer over/short entries from `register_reconciliations` (450 rows) are reconciled separately and do not adjust ZREL flash values.