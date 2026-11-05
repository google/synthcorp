# Franchisee f04 Weekly Pack Reference — Week Ending 2026-08-28

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Franchisee summary record set stored in `fr_f04_weekly_pack` (4 rows). |
| Royalty Base | Net reportable sales derived from `fr_f04_daily_sales` (27 rows, $1,570.00). |
| Daily Sales Report | Operational register entries in `franchise_daily_sales_reports` (324 rows total). |
| Daily Inventory | Unit tracking entries recorded in `fr_f04_daily_inventory` (162 rows). |

## 2. Metric Formulas & Thresholds

- **Franchisee f04 Net Sales** = SUM(`gross_amount`) from `fr_f04_daily_sales`: $1,570.00 across 27 days (average $58.15 per day).
- **Network Daily Sales Total** = SUM(`gross_amount`) from `franchise_daily_sales_reports`: $18,732.00 across 324 rows (average $57.81).
- **Franchise Royalty Accrual** = SUM(`gross_amount`) from `franchise_royalty_summary`: $248,880.00 across 48 rows (average $5,185.00); baseline `royalty_statements` holds 12 rows at $0.00.
- **Card Settlement Volume** = SUM(`gross_amount`) from `card_settlements`: $5,631.20 across 224 records (average $25.14).

## 3. Status Encodings

| Stored value | Meaning | Counts toward royalty |
| --- | --- | --- |
| `ACTIVE_L2` | Active franchise operating contract in `franchise_agreements` (12 agreements). | Yes |
| `ZREL` | Zero-rated promotional or released transaction lines. | No |
| `PENDING_SETTLE` | Unbatched merchant settlement line awaiting deposit clearing. | No |

## 4. Reporting Caveats

- `fr_f04_daily_sales` covers 2026-08-01 through 2026-08-27; the operational period ends 2026-08-28 17:00:00, prior to the scheduled 18:00:00 weekly pack close.
- Core table `franchise_weekly_packs` has 0 rows; weekly packs are published into partitioned table `fr_f04_weekly_pack` (4 rows).
- Current period `royalty_statements` contains 12 records with $0.00 gross revenue; prior July adjustments (`tmp_royalty_recalc_july`) also total 12 records at $0.00.
- Inventory on hand in `fr_f04_daily_inventory` contains 162 records, paired with 27 shifts in `fr_f04_daily_labor` spanning 2026-08-01 to 2026-08-27.