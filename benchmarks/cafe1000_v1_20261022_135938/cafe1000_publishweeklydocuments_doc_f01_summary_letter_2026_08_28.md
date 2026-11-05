# Franchisee f01 Weekly Pack & Settlement Reference

## Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Four compiled weekly settlement rows in `fr_f01_weekly_pack`. |
| Daily Sales Report | Store performance records in `fr_f01_daily_sales` (27 rows, $1,590.00 gross). |
| Inventory On Hand | Daily ingredient counts tracked across 162 rows in `fr_f01_daily_inventory`. |
| Royalty Base | Net reportable sales recorded in `franchise_daily_sales_reports`. |

## Bespoke Metrics

- **Franchisee Net Sales** = SUM(`gross_sales`) - SUM(`discount_amount`) in `fr_f01_daily_sales`; cumulative total across 27 records is $1,590.00 (mean $58.89).
- **Network Royalty Base** = SUM(`sales_amount`) in `franchise_daily_sales_reports`; 324 records total $18,732.00 across 12 franchisees (mean $57.81).
- **POS Ticket Volume** = COUNT(`receipt_id`) in `receipts`; 22,399 network records totaling $263,248.00 (average ticket $11.75).
- **Inventory Stock Count** = Tracked via `fr_f01_daily_inventory` (162 rows) and audited against `view_weekly_inventory_variance_2026_08_28` (32 rows).

## Status Encodings

| Stored value | Meaning | Counts in settlement |
| --- | --- | --- |
| `ZREL` | Release status; monitored via `view_member_zrel_count_2026_08_28` (1 row). | Yes |
| `ACTIVE` | Valid agreement executed on 2026-01-15 across 12 franchisees in `dim_franchisee`. | Yes |
| `HOLD` | Audit freeze flag; currently 0 rows in `franchise_audits`. | No |

## Reporting Caveats

- `fr_f01_daily_sales` covers 27 daily cycles from 2026-08-01 through 2026-08-27; the 2026-08-28 cycle concludes at 18:00:00 (simulation state is 17:00:00).
- Enterprise table `franchise_weekly_packs` has 0 rows; queries must target dedicated table `fr_f01_weekly_pack` (4 rows).
- Contractual statements in `royalty_statements` contain 12 records totaling $0.00 pending monthly close execution.
- Network-level franchise audit reporting relies on `view_weekly_franchise_compliance_2026_08_28` (324 rows).