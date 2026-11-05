# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue realized at terminal close, excluding tax and voided lines. |
| Void Count | Total aborted transactions prior to tender finalization (`pos_voids_raw`). |
| Z-Report | POS end-of-day register closing report generated per terminal (`pos_z_reports`). |
| Flash Summary | Daily provisional register snapshot before nightly general ledger reconciliation. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) WHERE `status_code = 'ZREL'`; Store 8 flash target is 1021.18 (network total across stores 1–8 is 8631.31).
- **Void Count** = COUNT(`void_id`) WHERE `is_void = 1`; flash threshold is 0 across all 8 reporting stores.
- **Register Discrepancy** = ABS(SUM(`tender_amount`) - SUM(`net_amount` + `tax_amount`)) read from `register_reconciliations`; values > $0.00 require audit review.

## Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Realized settled transaction | Yes |
| `VOID` | Cancelled pre-settlement ticket | No |
| `REFUND` | Settled ticket refunded to customer | No |

## Reporting Caveats

- Flash summary rows across all 8 reporting units reflect exactly `void_count = 0` (Store 1: 1336.04, Store 2: 1472.42, Store 3: 861.34, Store 4: 854.52, Store 5: 1115.07, Store 6: 905.41, Store 7: 1065.33, Store 8: 1021.18).
- Store 8 ticket history in `pos_s08_tickets` contains 1,159 cumulative tickets and 26 Z-reports spanning 2026-08-01 through 2026-08-13.
- `pos_z_reports` contains 219 system-wide records totaling $100,757.14 gross tender, against which daily store flash amounts reconcile.
- Flash tables `view_daily_sales_flash_summary_2026_08_01` through `view_daily_sales_flash_summary_2026_08_14` populate exactly 8 store rows per reporting cycle.