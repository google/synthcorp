# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Released POS net sales extracted from finalized register Z-reports. |
| Daily Sales Flash | Preliminary intra-day and end-of-day revenue audit before final GL journal posting. |
| Void | POS ticket or transaction annulled prior to tender finalization. |
| Register Session | Operational terminal shift tracked from open to reconciliation. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports` (or `view_daily_sales_flash_summary_*`) where terminal status is closed; Store 5 records $824.13.
- **Void Count** = COUNT(`receipt_id`) from `receipt_voids` (or `pos_voids_raw`) matching the store business date; Store 5 records 0 voids.
- **Flash Gross Revenue** = SUM(`total_amount`) from `pos_s05_tickets` across 1,000 transactions totaling $10,243.56 (average ticket $10.24).
- **Tender Settlement Variance** = SUM(`tender_amount`) from `pos_s05_tenders` ($10,850.41 across 967 tenders) minus SUM(`report_net`) from `pos_s05_z_reports`.

## Status Code Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released register reconciliation batch | Yes |
| `VOID` | Annulled order line or ticket prior to tender | No |

## Reporting Caveats

- Store 5 (`store_id` = 5) daily flash reflects $824.13 in `zrel_net_sales` with 0 voids, ranking 7th of the 8 tracked stores.
- Cumulative flash network total across stores 1–8 is $8,088.39, with 0 recorded voids across all 8 locations.
- `pos_s05_z_reports` contains 24 historical reconciliation runs spanning 2026-08-01 through 2026-08-12; queries filtering for 2026-08-13 flash must read the daily view snapshot.
- POS ticket item sums ($10,530.15 across 2,370 rows) exceed ticket gross totals ($10,243.56) due to pre-tax line item discount adjustments.