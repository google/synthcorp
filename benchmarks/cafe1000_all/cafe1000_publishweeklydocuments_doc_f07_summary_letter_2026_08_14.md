# Franchisee Weekly Pack Reference: Franchisee f07 (Week Ending 2026-08-14)

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Settlement artifact stored in `fr_f07_weekly_pack` (2 historical rows generated). |
| Royalty Base | Qualifying revenue from `franchise_daily_sales_reports` feeding `franchise_royalty_summary`. |
| Daily Sales Report | POS reconciliation row in `fr_f07_daily_sales` (13 rows, 2026-08-01 to 2026-08-13). |
| Inventory Position | Ingredient on-hand snapshot in `fr_f07_daily_inventory` (78 logged rows). |

## Metric Formulas and Thresholds

- **Weekly Net Sales**: SUM(`gross_amount`) in `fr_f07_daily_sales`. For `f07`, current reporting spans 13 rows totaling $726.00 (mean $55.85/day).
- **Franchise Daily Average Ticket**: `gross_revenue` ÷ `records` from `franchise_daily_sales_reports` ($9,068.00 total across 156 records = $58.13 network average).
- **Royalty Assessment Base**: Derived from `franchise_royalty_summary` ($125,040.00 across 24 records, mean $5,210.00 per statement).
- **Inventory Variance Alert**: Triggered via `view_weekly_inventory_variance_2026_08_14` when stock count deviates from `agg_inventory_store_day` (16 discrepancy rows logged).

## Encodings and Agreement Scope

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `f07` | Entity key for Franchisee 07 across agreement records | Yes |
| `2026-01-15` | Effective commencement date in `franchise_agreements` (12 agreements total) | Yes |
| `America/Los_Angeles` | Store operating timezone for register cutoffs | Yes |

## Reporting Caveats

- `fr_f07_daily_sales` covers 2026-08-01 through 2026-08-13; business date 2026-08-14 remains open prior to the 18:00:00 pack cutoff.
- Labor hours are isolated in `fr_f07_daily_labor` (13 rows) and do not post directly into net sales deductions.
- `view_weekly_franchise_compliance_2026_08_14` evaluates all 12 franchisees across 156 rows; filter strictly by franchisee ID to prevent cross-operator settlement bleed.
- Settlement card batches (`cardproc_batches`: 112 batches, $113,708.83) must not be joined to weekly pack sales without store-level filtering.