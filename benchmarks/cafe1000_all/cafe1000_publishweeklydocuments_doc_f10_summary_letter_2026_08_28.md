# Franchisee f10 Weekly Pack Summary — Week Ending 2026-08-28

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee summary compiled in `fr_f10_weekly_pack` (4 historical packs through 2026-08-28). |
| Daily Sales Report | POS batch summary in `fr_f10_daily_sales` (27 records totaling $1,522.00, averaging $56.37). |
| Royalty Base | Net reportable sales assessed under terms in `franchise_agreements` (signed 2026-01-15). |
| Inventory on Hand | Daily SKU counts tracked in `fr_f10_daily_inventory` across 162 log entries. |

## 2. Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`gross_amount`) from `fr_f10_daily_sales`; cumulative period volume is $1,522.00 across 27 operating dates.
- **Royalty Assessment** = Calculated against `franchise_royalty_summary` ($248,880.00 total across 48 network records; mean statement $5,185.00).
- **Receipt Transaction Count** = COUNT(`sales_record_id`) in `fr_f10_daily_sales`; exactly 27 daily batches between 2026-08-01 and 2026-08-27.
- **Inventory Balance Threshold** = Stock records in `fr_f10_daily_inventory` (162 rows); variances benchmarked via `view_weekly_inventory_variance_2026_08_28` (32 rows).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ACTIVE` | Executed franchise agreement in `franchise_agreements` (12 records dated 2026-01-15). | Yes |
| `FILED` | Submitted daily sales in `fr_f10_daily_sales` (27 rows from 2026-08-01 to 2026-08-27). | Yes |
| `UNPAID` | Open statement balance in `royalty_statements` (12 records, $0.00 settled). | No |
| `COMPLIANT` | Validated submission in `view_weekly_franchise_compliance_2026_08_28` (324 network rows). | Yes |

## 4. Reporting Caveats

- Daily sales data in `fr_f10_daily_sales` closes on 2026-08-27; the simulation cutoff at 2026-08-28 17:00:00 contains 0 closed register batches for 2026-08-28.
- Network `royalty_statements` contains 12 records with $0.00 gross revenue pending month-end processing.
- `fr_f10_weekly_pack` contains exactly 4 records covering the four August 2026 weekly pack cycles.
- Inventory snapshots in `fr_f10_daily_inventory` total 162 rows (6 tracked items daily across 27 days); zero-movement SKUs require explicit count entries.