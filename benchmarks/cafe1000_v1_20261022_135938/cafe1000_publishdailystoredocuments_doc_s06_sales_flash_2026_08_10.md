# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from settled register transactions after voids and discounts. |
| Void Count | Total count of voided transaction records logged in register reconciliation feeds. |
| Daily Sales Flash | Daily preliminary revenue feed spanning corporate stores 1 through 8 (`view_daily_sales_flash_summary_*`). |

## Bespoke Metrics

- **ZREL Net Sales** = SUM(`net_amount`) from POS tickets where status is `ZREL`. Store s06 reports 1,043.62 for the flash date.
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids` or `pos_voids_raw`. Store s06 reports 0 voids for the flash date.
- **Flash Net Sales Threshold** = Expected daily store band between 800.00 and 1,500.00; Store s06 is within range at 1,043.62.

## Status Code Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Settled and released POS revenue | Yes |
| `VOID` | Cancelled or voided ticket / line | No |

## Reporting Caveats

- Flash reporting covers corporate locations only; Store s06 reports 1,043.62 net sales and 0 voids among the 8 reporting stores (Store 1: 1,453.52, Store 2: 1,418.65, Store 3: 873.50, Store 4: 947.49, Store 5: 955.50, Store 6: 1,043.62, Store 7: 1,222.26, Store 8: 901.21; each with 0 voids).
- POS operational timestamps follow `America/Los_Angeles` timezone.
- `pos_s06_tickets` contains 728 total tickets ($7,022.96 gross amount) across 18 Z-reports in `pos_s06_z_reports` spanning 2026-08-01 to 2026-08-09.
- Franchise locations (`fr_f01` through `fr_f12`) do not report to the corporate daily sales flash; they report separately via franchise daily sales.