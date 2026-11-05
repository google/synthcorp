# Franchisee f08 Weekly Pack Summary & Settlement Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Summary packet partition stored in `fr_f08_weekly_pack` (4 rows). |
| Daily Sales Report | Day-level store transmission recorded in `fr_f08_daily_sales` (27 rows, 2026-08-01 to 2026-08-27). |
| Daily Inventory Position | Unit tracking logged across 162 rows in `fr_f08_daily_inventory`. |
| Settlement Base | Card clearing amount across `card_settlements` and fee base in `franchise_royalty_summary`. |

## 2. Bespoke Metrics & Formulas

- **Weekly Net Sales**: SUM(`gross_amount` - `discount_amount`) from `fr_f08_daily_sales`; gross total is $1,582.00 over 27 reporting days (mean $58.59/day).
- **Network Daily Benchmark**: Average sales across all 324 rows in `franchise_daily_sales_reports` totaling $18,732.00 (network mean $57.81/day).
- **Royalty Base**: SUM(`net_sales`) tracked in `franchise_royalty_summary` (48 rows totaling $248,880.00, mean $5,185.00) based on agreements active since 2026-01-15.
- **Card Settlement Amount**: SUM(`settlement_amount`) from `card_settlements` (224 batches totaling $5,631.20, mean $25.14).

## 3. Status Encodings

| Stored value | Meaning | Royalty Base Counts |
| --- | --- | --- |
| `ACTIVE` | Operational franchise agreement (`franchise_agreements`, 12 accounts). | Yes |
| `FILED` | Daily transmission logged in `fr_f08_daily_sales` (27 daily records). | Yes |
| `SETTLED` | Processed processor clearing in `card_settlements` (224 records). | Yes |
| `VOID` | Cancelled counter transaction (`receipt_voids`, 414 rows network-wide). | No |

## 4. Reporting Caveats

- Table `franchise_weekly_packs` contains 0 rows; weekly packs are maintained exclusively within franchisee table `fr_f08_weekly_pack` (4 rows).
- The reporting window for `fr_f08_daily_sales` ends on 2026-08-27; week ending 2026-08-28 18:00:00 contains 0 filed sales records for the final day.
- Table `royalty_statements` holds 12 records totaling $0.00; updated figures reside in `tmp_royalty_recalc_july` (12 rows).
- Inventory on hand must be aggregated from `fr_f08_daily_inventory` (162 rows), as `franchise_daily_sales_reports` contains no stock level columns.